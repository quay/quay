"""
System metrics collector — samples Unix socket queue depth and active
connections by reading ``/proc/net/unix`` and pushes them to the Prometheus
Pushgateway configured by ``PROMETHEUS_PUSHGATEWAY_URL`` (the pod-local
Pushgateway by default).

Runs as a standalone supervisord process, independent of Gunicorn workers
and gevent scheduling.  Failure of this collector never affects pod
readiness or request serving.  Enable it by setting
``FEATURE_SYSTEM_METRICS_COLLECTOR: true`` in config.yaml.

Queue depth is measured by counting pending (not-yet-accepted) connections
in ``/proc/net/unix``.  These appear as entries with state ``02`` (connected)
and inode ``0``.  Active connections (accepted by gunicorn) appear as
state ``03`` entries.

Sampling happens every SAMPLE_INTERVAL_SECONDS (default 5s).  Metrics are
pushed to the Pushgateway every PUSH_INTERVAL_SECONDS (default 30s) from a
separate thread with its own timeout, so a slow or hung Pushgateway cannot
stall sampling.  A Prometheus histogram records queue depth distribution
across samples, and the ``gunicorn_socket_queue_depth_max`` gauge reports
the maximum depth observed since the last successful push, so saturation
spikes that fall between pushes are not lost.  Alert on the histogram or
the max gauge; the instantaneous ``gunicorn_socket_queue_depth`` gauge
only reflects the last sample at push time.
"""

import logging
import os
import socket
import threading
import time

from prometheus_client import (
    CollectorRegistry,
    Counter,
    Gauge,
    Histogram,
    push_to_gateway,
)

logger = logging.getLogger(__name__)

PUSH_JOB = "system_metrics_collector"


def _env_int(name, default):
    """Read an integer environment variable, falling back on bad input."""
    raw = os.getenv(name)
    if not raw:
        return default
    try:
        return max(1, int(raw))
    except ValueError:
        logger.warning("Ignoring invalid %s=%r; using default of %d", name, raw, default)
        return default


# Honors the PROMETHEUS_PUSHGATEWAY_URL config.yaml key, which
# conf/init/supervisord_conf_create.py renders into the supervisord
# environment. Falls back to the pod-local Pushgateway.
PUSHGATEWAY_URL = os.getenv("SYSTEM_METRICS_PUSHGATEWAY_URL") or "http://localhost:9091"
SAMPLE_INTERVAL_SECONDS = _env_int("SYSTEM_METRICS_SAMPLE_INTERVAL", 5)
PUSH_INTERVAL_SECONDS = _env_int("SYSTEM_METRICS_PUSH_INTERVAL", 30)
PUSH_TIMEOUT_SECONDS = _env_int("SYSTEM_METRICS_PUSH_TIMEOUT", 10)
PROC_NET_UNIX = "/proc/net/unix"
QUEUE_DEPTH_BUCKETS = (0, 10, 50, 100, 250, 500, 1000, 1500, 2000, 2048)

# On a persistent /proc/net/unix read failure, log at WARNING only on the
# first failure and every FAILURE_LOG_INTERVAL-th consecutive failure, so a
# broken pod does not spam the logs every sample interval.
FAILURE_LOG_INTERVAL = 100

SOCKET_CONFIGS = [
    {"path": "/tmp/gunicorn_registry.sock", "name": "registry"},
    {"path": "/tmp/gunicorn_web.sock", "name": "web"},
    {"path": "/tmp/gunicorn_secscan.sock", "name": "secscan"},
]

_consecutive_read_failures = 0


def _build_registry():
    registry = CollectorRegistry()
    hostname = socket.gethostname()

    metrics = {
        "queue_depth": Gauge(
            "gunicorn_socket_queue_depth",
            "Connections currently waiting for Gunicorn to accept (last sample)",
            labelnames=["host", "socket"],
            registry=registry,
        ),
        "queue_depth_max": Gauge(
            "gunicorn_socket_queue_depth_max",
            "Maximum queue depth observed since the last successful push",
            labelnames=["host", "socket"],
            registry=registry,
        ),
        "queue_depth_hist": Histogram(
            "gunicorn_socket_queue_depth_samples",
            "Distribution of queue depth observations across sample intervals",
            labelnames=["host", "socket"],
            buckets=QUEUE_DEPTH_BUCKETS,
            registry=registry,
        ),
        "active_connections": Gauge(
            "gunicorn_socket_active_connections",
            "Connections accepted by Gunicorn and currently being served",
            labelnames=["host", "socket"],
            registry=registry,
        ),
        "socket_present": Gauge(
            "gunicorn_socket_present",
            "1 if the socket file exists, 0 otherwise",
            labelnames=["host", "socket"],
            registry=registry,
        ),
        "collector_errors": Counter(
            "system_metrics_collector_errors_total",
            "Errors encountered by the collector",
            labelnames=["host"],
            registry=registry,
        ),
        "last_sample_timestamp": Gauge(
            "system_metrics_collector_last_sample_timestamp_seconds",
            "Unix timestamp of the last successful sample",
            labelnames=["host"],
            registry=registry,
        ),
    }
    # Window maxima for queue_depth_max, guarded by maxima_lock because the
    # sampling and push threads both touch them.
    metrics["maxima"] = {cfg["name"]: 0 for cfg in SOCKET_CONFIGS}
    metrics["maxima_lock"] = threading.Lock()
    return registry, metrics, hostname


def _read_proc_net_unix(proc_path=PROC_NET_UNIX):
    """Read /proc/net/unix and return per-socket pending and active counts.

    Returns a dict of ``{socket_path: {"pending": int, "active": int}}``.

    Pending connections (state ``02``, inode ``0``) are in the listen queue
    waiting for gunicorn to ``accept()``.  Active connections (state ``03``)
    have been accepted and are being served.

    Each line in ``/proc/net/unix`` has the following format::

        Num       RefCount Protocol Flags    Type St Inode Path
        92d0f433: 00000002 00000000 00010000 0001 01 1158022 /tmp/gunicorn_registry.sock
        cd32b376: 00000002 00000000 00000000 0001 02       0 /tmp/gunicorn_registry.sock
        56665bdb: 00000002 00000000 00000000 0001 03 1167596 /tmp/gunicorn_registry.sock

    Fields: Num(0) RefCount(1) Protocol(2) Flags(3) Type(4) St(5) Inode(6) Path(7)

    Raises OSError if the file cannot be read; the caller decides how to
    handle it.
    """
    stats = {}
    with open(proc_path) as f:
        f.readline()  # skip header
        for line in f:
            fields = line.split()
            # Lines without a path (e.g. abstract or unnamed sockets)
            # have fewer than 8 fields — skip them.
            if len(fields) < 8:
                continue
            state = fields[5]
            inode = fields[6]
            path = fields[7]
            if path not in stats:
                stats[path] = {"pending": 0, "active": 0}
            if state == "02" and inode == "0":
                stats[path]["pending"] += 1
            elif state == "03":
                stats[path]["active"] += 1
    return stats


def _sample(metrics, hostname):
    """Take one sample, update gauges, and record a histogram observation.

    On a failed read, the per-socket gauges are set to NaN so a stale
    value is never pushed as current; consumers can detect the failure via
    the frozen ``last_sample_timestamp`` and the rising error counter.
    """
    global _consecutive_read_failures

    try:
        socket_stats = _read_proc_net_unix()
    except OSError as exc:
        _consecutive_read_failures += 1
        if (
            _consecutive_read_failures == 1
            or _consecutive_read_failures % FAILURE_LOG_INTERVAL == 0
        ):
            logger.warning(
                "Failed to read %s (consecutive failure #%d): %s",
                PROC_NET_UNIX,
                _consecutive_read_failures,
                exc,
            )
        else:
            logger.debug(
                "Failed to read %s (consecutive failure #%d)",
                PROC_NET_UNIX,
                _consecutive_read_failures,
            )
        metrics["collector_errors"].labels(host=hostname).inc()
        for sock_cfg in SOCKET_CONFIGS:
            labels = {"host": hostname, "socket": sock_cfg["name"]}
            metrics["queue_depth"].labels(**labels).set(float("nan"))
            metrics["active_connections"].labels(**labels).set(float("nan"))
            metrics["socket_present"].labels(**labels).set(float("nan"))
        return

    _consecutive_read_failures = 0

    for sock_cfg in SOCKET_CONFIGS:
        sock_name = sock_cfg["name"]
        sock_path = sock_cfg["path"]
        labels = {"host": hostname, "socket": sock_name}

        present = os.path.exists(sock_path)
        metrics["socket_present"].labels(**labels).set(int(present))

        pending = socket_stats.get(sock_path, {}).get("pending", 0)
        active = socket_stats.get(sock_path, {}).get("active", 0)

        metrics["queue_depth"].labels(**labels).set(pending)
        metrics["queue_depth_hist"].labels(**labels).observe(pending)
        metrics["active_connections"].labels(**labels).set(active)

        with metrics["maxima_lock"]:
            if pending > metrics["maxima"][sock_name]:
                metrics["maxima"][sock_name] = pending

    metrics["last_sample_timestamp"].labels(host=hostname).set(time.time())


def _push(registry, metrics, hostname):
    """Push metrics to the Pushgateway. Returns True when the push succeeded."""
    try:
        push_to_gateway(
            PUSHGATEWAY_URL,
            job=PUSH_JOB,
            registry=registry,
            grouping_key={"host": hostname},
            timeout=PUSH_TIMEOUT_SECONDS,
        )
        logger.debug("Pushed socket metrics to pushgateway")
        return True
    except Exception:
        logger.warning("Failed to push to pushgateway", exc_info=True)
        metrics["collector_errors"].labels(host=hostname).inc()
        return False


def _push_window_maxima(registry, metrics, hostname):
    """Publish the window-maximum queue depths, then push to the Pushgateway.

    The maxima are snapshotted and reset before the push so a new window
    starts immediately. If the push fails, the snapshot is merged back so
    spikes observed during the failed push are not lost.
    """
    with metrics["maxima_lock"]:
        snapshot = dict(metrics["maxima"])
        for sock_name in metrics["maxima"]:
            metrics["maxima"][sock_name] = 0

    for sock_name, value in snapshot.items():
        metrics["queue_depth_max"].labels(host=hostname, socket=sock_name).set(value)

    if not _push(registry, metrics, hostname):
        with metrics["maxima_lock"]:
            for sock_name, value in snapshot.items():
                metrics["maxima"][sock_name] = max(metrics["maxima"][sock_name], value)


def _push_loop(registry, metrics, hostname, stop_event):
    """Periodically push metrics until stop_event is set."""
    while not stop_event.wait(PUSH_INTERVAL_SECONDS):
        _push_window_maxima(registry, metrics, hostname)


def main():
    logging.basicConfig(
        level=logging.DEBUG if os.getenv("DEBUGLOG", "false").lower() == "true" else logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    logger.info(
        "Starting system metrics collector "
        "(sample_interval=%ds, push_interval=%ds, pushgateway=%s)",
        SAMPLE_INTERVAL_SECONDS,
        PUSH_INTERVAL_SECONDS,
        PUSHGATEWAY_URL,
    )

    registry, metrics, hostname = _build_registry()

    # Pushing runs on its own thread so a hung Pushgateway cannot stall
    # sampling; PUSH_TIMEOUT_SECONDS bounds each push attempt.
    stop_event = threading.Event()
    push_thread = threading.Thread(
        target=_push_loop, args=(registry, metrics, hostname, stop_event), daemon=True
    )
    push_thread.start()

    try:
        while True:
            _sample(metrics, hostname)
            time.sleep(SAMPLE_INTERVAL_SECONDS)
    finally:
        stop_event.set()


if __name__ == "__main__":
    main()
