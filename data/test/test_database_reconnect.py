import os
import subprocess
import sys
import textwrap
import time

import pytest
from peewee import OperationalError

from data.database import _db_from_url

DB_URI = os.environ.get("TEST_DATABASE_URI", "")

pytestmark = pytest.mark.skipif(
    not DB_URI.startswith("postgresql"),
    reason="Requires PostgreSQL database",
)


def _backend_pid(db):
    return db.execute_sql("SELECT pg_backend_pid()").fetchone()[0]


def _terminate_backend(pid):
    """
    Terminates the given backend from a separate connection and waits until it's gone, so the test
    never races the server's shutdown of that backend.
    """
    admin = _db_from_url(DB_URI, {}, allow_pooling=False, allow_retry=False)
    admin.connect()
    try:
        admin.execute_sql("SELECT pg_terminate_backend(%s)", (pid,))
        deadline = time.monotonic() + 5
        while admin.execute_sql("SELECT 1 FROM pg_stat_activity WHERE pid = %s", (pid,)).fetchone():
            assert time.monotonic() < deadline, f"backend {pid} did not terminate"
            time.sleep(0.05)
    finally:
        admin.close()


def test_pooled_checkout_discards_terminated_connection(monkeypatch):
    """
    Verifies that peewee's pool detects a pooled connection whose backend was terminated,
    discards it and hands out a fresh one without a long wait.
    """
    monkeypatch.setenv("DB_CONNECTION_POOLING", "true")
    # retry disabled so recovery can only come from the pool's own liveness check.
    db = _db_from_url(DB_URI, {}, allow_retry=False)
    try:
        db.connect()
        old_pid = _backend_pid(db)
        # return the connection to the pool
        db.close()

        # terminate the backend
        _terminate_backend(old_pid)

        start = time.monotonic()
        # initialize a new connection
        db.connect()
        new_pid = _backend_pid(db)
        elapsed = time.monotonic() - start

        db.close()

        # verify that old pid does not match the new one
        assert new_pid != old_pid

        # terminated backend closes the socked, the probe should fail almost
        # immediately; time taken should not be even close to tcp_user_timeout
        assert elapsed < 5
    finally:
        db.close_all()


def test_retry_reconnects_after_backend_terminate():
    """
    Verifies that RetryOperationalError still catches psycopg's error for a
    dead connection, reconnects and executes the query properly.
    """
    db = _db_from_url(DB_URI, {}, allow_pooling=False)
    db.connect()
    old_pid = _backend_pid(db)

    _terminate_backend(old_pid)

    try:
        # fails on a dead connection but then retries
        new_pid = _backend_pid(db)
        assert new_pid != old_pid
    finally:
        db.close()


def test_without_retry_terminated_connection_raises():
    """
    If the retry wrapper is disabled, trying to reconnect should fail.
    This shows that the real test passes because of RetryOperationalError, not by accident.
    """
    db = _db_from_url(DB_URI, {}, allow_pooling=False, allow_retry=False)
    db.connect()
    old_pid = _backend_pid(db)

    _terminate_backend(old_pid)

    try:
        with pytest.raises(OperationalError):
            _backend_pid(db)
    finally:
        if not db.is_closed():
            db.close()


_GEVENT_YIELD_SCRIPT = textwrap.dedent("""
    from gevent import monkey

    monkey.patch_all()

    import os
    import gevent
    from data.database import _db_from_url
    import logging

    logger = logging.getLogger(__name__)

    db = _db_from_url(os.environ["TEST_DATABASE_URI"], {}, allow_pooling=False)
    db.connect()

    ticks = 0

    def ticker():
        global ticks
        while True:
            logger.debug("Sleeping")
            gevent.sleep(0.05)
            ticks += 1

    t = gevent.spawn(ticker)
    gevent.sleep(0)     # let the ticker start
    db.execute_sql("SELECT pg_sleep(2)")
    t.kill()
    db.close()
    print(ticks)
    """)


def test_database_wait_yields_to_other_greenlets():
    """
    Verifies that under gevent monkey-patching, a slow query lets other greenlets run.
    This is the key point of moving to psycopg 3: database waits must not block the whole
    gevent worker. Runs in a subprocess because monkey-patching must happen before anything
    else is imported.
    """
    result = subprocess.run(
        [sys.executable, "-c", _GEVENT_YIELD_SCRIPT],
        env=os.environ.copy(),
        capture_output=True,
        text=True,
        timeout=60,
    )

    assert result.returncode == 0, result.stderr

    # a 2 second sleep at 50 ms per tick allows around 40 ticks if the wait yields,
    # or around 0 if it blocks.
    ticks = int(result.stdout.strip().splitlines()[-1])
    print(f"Number of ticks: {ticks}")
    assert ticks >= 20, f"database wait blocked the event loop ({ticks} ticks)"
