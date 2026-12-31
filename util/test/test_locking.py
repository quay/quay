import functools
import json
import logging
import os
import subprocess
import sys
import textwrap
import time

import fakeredis
import pytest
import redis
import redis_lock
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from opentelemetry.trace import StatusCode
from redis import RedisError

from util import locking
from util.locking import GlobalLock, LockAcquireTimeout


@pytest.fixture
def fake_lock_server(monkeypatch):
    server = fakeredis.FakeServer()
    conn = fakeredis.FakeStrictRedis(server=server)
    monkeypatch.setattr(GlobalLock, "lock_factory", functools.partial(redis_lock.Lock, conn))
    return server


def _hold_lock(server, name, holder_id="other-host:999:deadbeef", expire=30):
    conn = fakeredis.FakeStrictRedis(server=server)
    lock = redis_lock.Lock(conn, name, expire=expire, id=holder_id)
    assert lock.acquire()
    return lock


def test_acquire_bounded_wait_returns_promptly(fake_lock_server):
    _hold_lock(fake_lock_server, "BLOB_DELETE_sha256:aaa")

    lock = GlobalLock("BLOB_DELETE_sha256:aaa", lock_ttl=30, blocking_timeout=1)
    start = time.time()
    acquired = lock.acquire()
    elapsed = time.time() - start

    assert acquired is False
    assert 1 <= elapsed < 2, f"bounded acquire did not honour its 1s deadline: {elapsed}s"


def test_acquire_without_blocking_timeout_passes_no_timeout_through(fake_lock_server, monkeypatch):
    """blocking_timeout=None (the default) must not change behavior for existing callers: it
    makes the same blocking redis_lock.Lock.acquire() call, with no timeout, as before the fix."""
    seen = {}
    original_acquire = redis_lock.Lock.acquire

    def spy_acquire(self, *args, **kwargs):
        seen["timeout"] = kwargs.get("timeout", args[1] if len(args) > 1 else None)
        return original_acquire(self, *args, **kwargs)

    monkeypatch.setattr(redis_lock.Lock, "acquire", spy_acquire)

    lock = GlobalLock("BLOB_DELETE_sha256:ddd", lock_ttl=30)
    assert lock.acquire() is True
    lock.release()

    assert seen["timeout"] is None


def test_acquire_timeout_logs_lock_name_and_holder(fake_lock_server, caplog):
    _hold_lock(fake_lock_server, "BLOB_DELETE_sha256:bbb", holder_id="registry-9:4242:c0ffee42")

    lock = GlobalLock("BLOB_DELETE_sha256:bbb", lock_ttl=30, blocking_timeout=1)
    with caplog.at_level(logging.WARNING):
        acquired = lock.acquire()

    assert acquired is False
    messages = [record.getMessage() for record in caplog.records]
    assert any(
        "BLOB_DELETE_sha256:bbb" in m and "registry-9:4242:c0ffee42" in m for m in messages
    ), messages


def test_acquire_timeout_logs_exactly_one_warning(fake_lock_server, caplog):
    """The bounded poll retries acquire(blocking=False) ~20 times over a 1s deadline; redis_lock
    logs a WARNING on every failed non-blocking attempt, which must not reach the logs."""
    _hold_lock(fake_lock_server, "BLOB_DELETE_sha256:fff")

    lock = GlobalLock("BLOB_DELETE_sha256:fff", lock_ttl=30, blocking_timeout=1)
    with caplog.at_level(logging.WARNING):
        acquired = lock.acquire()

    assert acquired is False
    warnings = [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING]
    assert len(warnings) == 1, warnings


def test_acquire_succeeds_when_lock_is_free(fake_lock_server):
    lock = GlobalLock("BLOB_DELETE_sha256:ccc", lock_ttl=30, blocking_timeout=1)
    assert lock.acquire() is True
    lock.release()


# Production shape: gevent-patched workers sharing a one-connection lock pool (hosted Quay).
# Run in a subprocess so monkey-patching cannot leak into the rest of the test session.
_GEVENT_SCENARIOS = textwrap.dedent("""
    from gevent import monkey

    monkey.patch_all()

    import functools
    import json
    import time

    import fakeredis
    import gevent
    import redis
    import redis_lock

    from util.locking import GlobalLock

    DEADLINE = 1

    server = fakeredis.FakeServer()
    pool = redis.BlockingConnectionPool(
        connection_class=fakeredis.FakeConnection, server=server, max_connections=1
    )
    conn = redis.Redis(connection_pool=pool)
    GlobalLock.lock_factory = functools.partial(redis_lock.Lock, conn)

    # fakeredis runs no Lua without lupa, so issue redis_lock's release/extend script commands
    # one by one. They still go through the shared lock pool, which is what is under test.
    def unlock(client, keys, args):
        if client.get(keys[0]) != args[0].encode():
            return 1
        client.delete(keys[1])
        client.lpush(keys[1], 1)
        client.pexpire(keys[1], args[1])
        client.delete(keys[0])
        return 0

    def extend(client, keys, args):
        if client.get(keys[0]) != args[0].encode():
            return 1
        client.expire(keys[0], args[1])
        return 0

    redis_lock.Lock.register_scripts(conn)
    redis_lock.Lock.unlock_script = staticmethod(unlock)
    redis_lock.Lock.extend_script = staticmethod(extend)

    def timed(fn):
        start = time.monotonic()
        result = fn()
        return result, time.monotonic() - start

    def bounded_waiter(name):
        return timed(GlobalLock(name, lock_ttl=30, blocking_timeout=DEADLINE).acquire)

    def holder_with_waiter():
        holder = GlobalLock("holder", lock_ttl=30)
        assert holder.acquire()
        waiter = gevent.spawn(bounded_waiter, "holder")
        gevent.sleep(0.2)
        _, extend_took = timed(holder._lock.extend)
        _, release_took = timed(holder._lock.release)
        acquired, waited = waiter.get()
        return {
            "extend": extend_took,
            "release": release_took,
            "waiter_acquired": acquired,
            "waiter_elapsed": waited,
        }

    def queued_waiters():
        assert GlobalLock("queued", lock_ttl=30).acquire()
        waiters = [gevent.spawn(bounded_waiter, "queued") for _ in range(3)]
        return [waiter.get() for waiter in waiters]

    def wake_and_steal():
        # Another process keeps releasing and immediately re-taking the lock.
        other = fakeredis.FakeStrictRedis(server=server)
        thief = redis_lock.Lock(other, "stolen", expire=30, id="thief")
        assert thief.acquire()

        def steal():
            nonlocal thief
            for _ in range(5):
                gevent.sleep(0.15)
                thief.release()
                thief = redis_lock.Lock(other, "stolen", expire=30, id="thief")
                assert thief.acquire(blocking=False)

        stealer = gevent.spawn(steal)
        result = bounded_waiter("stolen")
        stealer.join()
        return result

    print(
        json.dumps(
            {
                "deadline": DEADLINE,
                "holder_with_waiter": holder_with_waiter(),
                "queued_waiters": queued_waiters(),
                "wake_and_steal": wake_and_steal(),
            }
        )
    )
    """)


@pytest.fixture(scope="module")
def gevent_scenarios():
    repo_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    proc = subprocess.run(
        [sys.executable, "-c", _GEVENT_SCENARIOS],
        cwd=repo_root,
        env=dict(os.environ, PYTHONPATH=repo_root),
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout.strip().splitlines()[-1])


def test_bounded_waiter_does_not_delay_holder_on_shared_connection(gevent_scenarios):
    result = gevent_scenarios["holder_with_waiter"]

    assert result["extend"] < 0.5, result
    assert result["release"] < 0.5, result
    assert result["waiter_acquired"] is True, result
    assert result["waiter_elapsed"] < gevent_scenarios["deadline"], result


def test_bounded_waiters_on_shared_connection_each_honour_deadline(gevent_scenarios):
    deadline = gevent_scenarios["deadline"]

    for acquired, elapsed in gevent_scenarios["queued_waiters"]:
        assert acquired is False
        assert deadline <= elapsed < deadline + 0.5, gevent_scenarios["queued_waiters"]


def test_bounded_waiter_deadline_is_total_across_lost_wakeups(gevent_scenarios):
    deadline = gevent_scenarios["deadline"]
    acquired, elapsed = gevent_scenarios["wake_and_steal"]

    assert acquired is False
    assert deadline <= elapsed < deadline + 0.5, elapsed


# ---------------------------------------------------------------------------
# Tests for the lock-role feature introduced to distinguish GC workers from
# registry workers in BLOB_DELETE lock holder IDs.
# ---------------------------------------------------------------------------


def test_holder_id_includes_process_role(monkeypatch, fake_lock_server):
    # When _process_lock_role is set on the class (done by GlobalLock.configure at
    # worker startup), every new GlobalLock instance must embed the role as the
    # first colon-delimited segment of _holder_id so that other waiters can inspect
    # who holds the lock without a separate Redis round-trip.
    monkeypatch.setattr(GlobalLock, "_process_lock_role", "repositorygcworker")
    lock = GlobalLock("any-lock", lock_ttl=30)

    assert lock._holder_id.startswith("repositorygcworker:"), lock._holder_id
    # Full format: role:hostname:pid:uuid — exactly 4 segments.
    assert len(lock._holder_id.split(":")) == 4, lock._holder_id


def test_holder_id_has_no_role_prefix_when_role_is_unset(monkeypatch, fake_lock_server):
    # Without a configured role the format is ":hostname:pid:uuid" — the first
    # colon-segment is empty.  _holder_is_gc_worker splits on ":" and checks
    # segment 0 against _GC_LOCK_ROLES; an empty string is not a member, so the
    # guard correctly does NOT fire for unrecognised holders.
    monkeypatch.setattr(GlobalLock, "_process_lock_role", None)
    lock = GlobalLock("any-lock", lock_ttl=30)

    assert lock._holder_id.startswith(
        ":"
    ), f"expected empty role segment (leading colon), got: {lock._holder_id!r}"


def test_configure_sets_process_lock_role_and_second_call_without_role_preserves_it(
    monkeypatch, fake_lock_server
):
    # Worker startup calls GlobalLock.configure twice in practice: once from
    # app.py (no role) and once from the worker's own startup code (with role).
    # The second configure must set the role; a subsequent configure without a
    # role argument (e.g. from a shared library) must not clear it.
    monkeypatch.setattr(GlobalLock, "_process_lock_role", None)

    # First call: worker sets its specific role.
    GlobalLock.configure({}, lock_role="namespacegcworker")
    assert GlobalLock._process_lock_role == "namespacegcworker"

    # Second call: no lock_role supplied (e.g. app.py path or shared init code).
    GlobalLock.configure({})
    assert (
        GlobalLock._process_lock_role == "namespacegcworker"
    ), "configure() without lock_role must not overwrite a previously set role"


def test_lock_acquire_timeout_exception_carries_holder_id(fake_lock_server):
    # When _acquire_before_deadline exhausts the blocking_timeout, the resulting
    # LockAcquireTimeout exception must expose the holder's ID in its .holder
    # attribute.  This is what with_blob_lock_or_fallback reads to decide whether
    # to 503 (GC role) or proceed (registry role / response-mixing artifact).
    holder_id = "repositorygcworker:gc-host:115:deadbeef"
    _hold_lock(fake_lock_server, "BLOB_DELETE_sha256:zzz", holder_id=holder_id)

    with pytest.raises(LockAcquireTimeout) as exc_info:
        with GlobalLock("BLOB_DELETE_sha256:zzz", lock_ttl=30, blocking_timeout=0.2):
            pass

    assert (
        exc_info.value.holder == holder_id
    ), f"Expected holder={holder_id!r}, got {exc_info.value.holder!r}"


def test_lock_acquire_timeout_holder_is_none_when_lock_released_before_check(
    fake_lock_server, monkeypatch
):
    # "currently held by None" appears in logs when the lock key expires or is
    # released between the _acquire_before_deadline timeout and the subsequent
    # _current_holder() GET call.  We keep the lock held throughout (so the
    # acquire genuinely times out) but mock _current_holder to return None,
    # simulating that race.  The exception must carry holder=None so that
    # downstream code treats it as a non-GC holder and proceeds safely.
    _hold_lock(fake_lock_server, "BLOB_DELETE_sha256:yyy", holder_id="repositorygcworker:h:99:aabb")
    monkeypatch.setattr(GlobalLock, "_current_holder", lambda self: None)

    with pytest.raises(LockAcquireTimeout) as exc_info:
        with GlobalLock("BLOB_DELETE_sha256:yyy", lock_ttl=30, blocking_timeout=0.2):
            pass

    assert exc_info.value.holder is None


@pytest.fixture
def acquire_spans(monkeypatch):
    exporter = InMemorySpanExporter()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    monkeypatch.setattr(locking, "_tracer", provider.get_tracer(__name__))
    return exporter


def test_acquire_span_records_acquired_lock(fake_lock_server, acquire_spans):
    lock = GlobalLock("BLOB_DELETE_sha256:s01", lock_ttl=30, blocking_timeout=1)
    assert lock.acquire() is True
    lock.release()

    (span,) = acquire_spans.get_finished_spans()
    assert span.name == "GlobalLock.acquire"
    assert dict(span.attributes) == {
        "lock.name": "BLOB_DELETE_sha256:s01",
        "lock.ttl": 30,
        "lock.blocking_timeout": 1,
        "lock.outcome": "acquired",
        "lock.holder": lock._holder_id,
    }


def test_acquire_span_records_timeout_and_holder(fake_lock_server, acquire_spans):
    _hold_lock(fake_lock_server, "BLOB_DELETE_sha256:s02", holder_id="registry-9:4242:c0ffee42")

    lock = GlobalLock("BLOB_DELETE_sha256:s02", lock_ttl=30, blocking_timeout=0.2)
    assert lock.acquire() is False

    (span,) = acquire_spans.get_finished_spans()
    assert span.attributes["lock.outcome"] == "timed_out"
    assert span.attributes["lock.holder"] == "registry-9:4242:c0ffee42"
    assert span.attributes["lock.blocking_timeout"] == 0.2
    assert (span.end_time - span.start_time) / 1e9 >= 0.2


def test_acquire_span_records_redis_error(monkeypatch, acquire_spans):
    def unavailable(*args, **kwargs):
        raise RedisError("connection refused")

    monkeypatch.setattr(GlobalLock, "lock_factory", unavailable)

    lock = GlobalLock("BLOB_DELETE_sha256:s03", lock_ttl=30, blocking_timeout=1)
    assert lock.acquire() is False

    (span,) = acquire_spans.get_finished_spans()
    assert span.attributes["lock.outcome"] == "error"
    assert "lock.holder" not in span.attributes
    assert span.status.status_code == StatusCode.ERROR


def _lock_pool(monkeypatch, config):
    monkeypatch.setattr(GlobalLock, "lock_factory", None)
    GlobalLock.configure(config)
    return GlobalLock.lock_factory.args[0].connection_pool


@pytest.mark.parametrize(
    ("hostname", "max_connections"),
    [
        ("quay.io", 1),
        ("stage.quay.io", 1),
        ("registry.example.com", 10),
        ("myquay.io", 10),
        (None, 10),
    ],
)
def test_lock_pool_size_depends_on_hostname(monkeypatch, hostname, max_connections):
    config = {"USER_EVENTS_REDIS": {"host": "localhost"}, "SERVER_HOSTNAME": hostname}

    assert _lock_pool(monkeypatch, config).max_connections == max_connections


def test_lock_pool_opens_no_connection_before_first_use(monkeypatch):
    """
    Verifies that no connections towards Redis are opened before workers are started.

    configure() runs in the gunicorn master (preload; a socket opened there would be inherited
    by and shared between all forked workers.
    """
    pool = _lock_pool(monkeypatch, {"USER_EVENTS_REDIS": {"host": "localhost"}})

    assert pool._connections == []


def test_lock_pool_keeps_redis_connection_options(monkeypatch):
    """
    Verifies that connection options are inherited from the config.
    """
    redis_config = {
        "host": "redis.example.com",
        "port": 6390,
        "password": "pw",
        "ssl": True,
    }
    pool = _lock_pool(monkeypatch, {"USER_EVENTS_REDIS": redis_config})

    assert pool.connection_class is redis.SSLConnection
    assert pool.connection_kwargs["host"] == "redis.example.com"
    assert pool.connection_kwargs["port"] == 6390
    assert pool.connection_kwargs["password"] == "pw"
    assert pool.connection_kwargs["socket_timeout"] == 5
