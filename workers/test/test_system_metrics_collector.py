import math
import os
import tempfile
import threading
import time
from unittest.mock import patch

import pytest

from workers.system_metrics_collector import (
    _build_registry,
    _env_int,
    _push,
    _push_loop,
    _push_window_maxima,
    _read_proc_net_unix,
    _sample,
)

PROC_HEADER = "Num       RefCount Protocol Flags    Type St Inode Path\n"

PROC_WITH_PENDING = PROC_HEADER + (
    "0000000092d0f433: 00000002 00000000 00010000 0001 01 1158022 /tmp/gunicorn_registry.sock\n"
    "00000000cd32b376: 00000002 00000000 00000000 0001 02      0 /tmp/gunicorn_registry.sock\n"
    "00000000a224bb9e: 00000002 00000000 00000000 0001 02      0 /tmp/gunicorn_registry.sock\n"
    "00000000f7fdc027: 00000002 00000000 00000000 0001 02      0 /tmp/gunicorn_registry.sock\n"
    "0000000056665bdb: 00000002 00000000 00000000 0001 03 1167596 /tmp/gunicorn_registry.sock\n"
    "00000000c06b969c: 00000002 00000000 00010000 0001 01 1139957 /tmp/gunicorn_web.sock\n"
    "00000000cd32b376: 00000002 00000000 00000000 0001 02      0 /tmp/gunicorn_web.sock\n"
)

PROC_EMPTY = PROC_HEADER + (
    "0000000092d0f433: 00000002 00000000 00010000 0001 01 1158022 /tmp/gunicorn_registry.sock\n"
    "00000000c06b969c: 00000002 00000000 00010000 0001 01 1139957 /tmp/gunicorn_web.sock\n"
    "0000000066df8c2b: 00000002 00000000 00010000 0001 01 1137220 /tmp/gunicorn_secscan.sock\n"
)

PROC_NO_GUNICORN = PROC_HEADER + (
    "00000000a1b2c3d4: 00000002 00000000 00010000 0001 01 999999 /tmp/other.sock\n"
)


def _write_tmp_proc(content):
    f = tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False)
    f.write(content)
    f.close()
    return f.name


def _value(registry, name, labels):
    return registry.get_sample_value(name, labels)


class TestReadProcNetUnix:
    def test_counts_pending_connections(self):
        path = _write_tmp_proc(PROC_WITH_PENDING)
        try:
            result = _read_proc_net_unix(path)
            assert result["/tmp/gunicorn_registry.sock"]["pending"] == 3
            assert result["/tmp/gunicorn_web.sock"]["pending"] == 1
        finally:
            os.unlink(path)

    def test_counts_active_connections(self):
        path = _write_tmp_proc(PROC_WITH_PENDING)
        try:
            result = _read_proc_net_unix(path)
            assert result["/tmp/gunicorn_registry.sock"]["active"] == 1
            assert result["/tmp/gunicorn_web.sock"]["active"] == 0
        finally:
            os.unlink(path)

    def test_no_pending_connections(self):
        path = _write_tmp_proc(PROC_EMPTY)
        try:
            result = _read_proc_net_unix(path)
            assert result.get("/tmp/gunicorn_registry.sock", {}).get("pending", 0) == 0
            assert result.get("/tmp/gunicorn_web.sock", {}).get("pending", 0) == 0
        finally:
            os.unlink(path)

    def test_no_gunicorn_sockets(self):
        path = _write_tmp_proc(PROC_NO_GUNICORN)
        try:
            result = _read_proc_net_unix(path)
            assert "/tmp/gunicorn_registry.sock" not in result
        finally:
            os.unlink(path)

    def test_unreadable_file_raises(self):
        with pytest.raises(OSError):
            _read_proc_net_unix("/nonexistent/proc/net/unix")

    def test_header_only_returns_empty(self):
        path = _write_tmp_proc(PROC_HEADER)
        try:
            result = _read_proc_net_unix(path)
            assert result == {}
        finally:
            os.unlink(path)


class TestBuildRegistry:
    def test_creates_all_metrics(self):
        registry, metrics, hostname = _build_registry()
        expected = [
            "queue_depth",
            "queue_depth_max",
            "queue_depth_hist",
            "active_connections",
            "socket_present",
            "collector_errors",
            "last_sample_timestamp",
            "maxima",
            "maxima_lock",
        ]
        for name in expected:
            assert name in metrics

    def test_maxima_start_at_zero(self):
        _, metrics, _ = _build_registry()
        with metrics["maxima_lock"]:
            assert all(value == 0 for value in metrics["maxima"].values())

    def test_hostname_is_set(self):
        _, _, hostname = _build_registry()
        assert hostname and len(hostname) > 0


class TestEnvInt:
    def test_returns_default_when_unset(self, monkeypatch):
        monkeypatch.delenv("SOME_INTERVAL", raising=False)
        assert _env_int("SOME_INTERVAL", 5) == 5

    def test_returns_default_when_empty(self, monkeypatch):
        monkeypatch.setenv("SOME_INTERVAL", "")
        assert _env_int("SOME_INTERVAL", 5) == 5

    def test_parses_valid_value(self, monkeypatch):
        monkeypatch.setenv("SOME_INTERVAL", "7")
        assert _env_int("SOME_INTERVAL", 5) == 7

    def test_clamps_to_minimum_of_one(self, monkeypatch):
        monkeypatch.setenv("SOME_INTERVAL", "0")
        assert _env_int("SOME_INTERVAL", 5) == 1

    def test_falls_back_on_malformed_value(self, monkeypatch):
        monkeypatch.setenv("SOME_INTERVAL", "5s")
        assert _env_int("SOME_INTERVAL", 5) == 5


class TestSample:
    @patch("workers.system_metrics_collector._read_proc_net_unix")
    @patch("workers.system_metrics_collector.os.path.exists")
    def test_sets_queue_depth(self, mock_exists, mock_read):
        mock_exists.return_value = True
        mock_read.return_value = {
            "/tmp/gunicorn_registry.sock": {"pending": 5, "active": 2},
            "/tmp/gunicorn_web.sock": {"pending": 0, "active": 1},
        }
        registry, metrics, hostname = _build_registry()

        _sample(metrics, hostname)

        assert (
            _value(
                registry, "gunicorn_socket_queue_depth", {"host": hostname, "socket": "registry"}
            )
            == 5.0
        )
        assert (
            _value(registry, "gunicorn_socket_queue_depth", {"host": hostname, "socket": "web"})
            == 0.0
        )

    @patch("workers.system_metrics_collector._read_proc_net_unix")
    @patch("workers.system_metrics_collector.os.path.exists")
    def test_records_histogram_observation(self, mock_exists, mock_read):
        mock_exists.return_value = True
        mock_read.return_value = {
            "/tmp/gunicorn_registry.sock": {"pending": 75, "active": 0},
        }
        registry, metrics, hostname = _build_registry()

        _sample(metrics, hostname)
        _sample(metrics, hostname)

        labels = {"host": hostname, "socket": "registry"}
        assert (
            _value(registry, "gunicorn_socket_queue_depth_samples_sum", labels) == 150.0
        )  # 75 + 75
        assert _value(registry, "gunicorn_socket_queue_depth_samples_count", labels) == 2.0

    @patch("workers.system_metrics_collector._read_proc_net_unix")
    @patch("workers.system_metrics_collector.os.path.exists")
    def test_sets_active_connections(self, mock_exists, mock_read):
        mock_exists.return_value = True
        mock_read.return_value = {
            "/tmp/gunicorn_registry.sock": {"pending": 0, "active": 10},
        }
        registry, metrics, hostname = _build_registry()

        _sample(metrics, hostname)

        assert (
            _value(
                registry,
                "gunicorn_socket_active_connections",
                {"host": hostname, "socket": "registry"},
            )
            == 10.0
        )

    @patch("workers.system_metrics_collector._read_proc_net_unix")
    @patch("workers.system_metrics_collector.os.path.exists")
    def test_socket_not_present(self, mock_exists, mock_read):
        mock_exists.return_value = False
        mock_read.return_value = {}
        registry, metrics, hostname = _build_registry()

        _sample(metrics, hostname)

        labels = {"host": hostname, "socket": "registry"}
        assert _value(registry, "gunicorn_socket_present", labels) == 0.0
        assert _value(registry, "gunicorn_socket_queue_depth", labels) == 0.0

    @patch("workers.system_metrics_collector._read_proc_net_unix")
    @patch("workers.system_metrics_collector.os.path.exists")
    def test_updates_timestamp(self, mock_exists, mock_read):
        mock_exists.return_value = True
        mock_read.return_value = {}
        registry, metrics, hostname = _build_registry()

        before = time.time()
        _sample(metrics, hostname)
        after = time.time()

        ts = _value(
            registry, "system_metrics_collector_last_sample_timestamp_seconds", {"host": hostname}
        )
        assert before <= ts <= after

    @patch("workers.system_metrics_collector._read_proc_net_unix")
    @patch("workers.system_metrics_collector.os.path.exists")
    def test_tracks_window_maxima(self, mock_exists, mock_read):
        mock_exists.return_value = True
        mock_read.side_effect = [
            {"/tmp/gunicorn_registry.sock": {"pending": 5, "active": 0}},
            {"/tmp/gunicorn_registry.sock": {"pending": 75, "active": 0}},
            {"/tmp/gunicorn_registry.sock": {"pending": 20, "active": 0}},
        ]
        _, metrics, hostname = _build_registry()

        _sample(metrics, hostname)
        _sample(metrics, hostname)
        _sample(metrics, hostname)

        with metrics["maxima_lock"]:
            assert metrics["maxima"]["registry"] == 75

    @patch("workers.system_metrics_collector._read_proc_net_unix")
    def test_procfs_failure_increments_errors_and_marks_gauges_nan(self, mock_read):
        mock_read.side_effect = OSError("permission denied")
        registry, metrics, hostname = _build_registry()

        _sample(metrics, hostname)

        assert _value(registry, "system_metrics_collector_errors_total", {"host": hostname}) == 1.0
        # The timestamp gauge is never set, so it has no sample at all.
        assert (
            _value(
                registry,
                "system_metrics_collector_last_sample_timestamp_seconds",
                {"host": hostname},
            )
            is None
        )
        # Current-value gauges are NaN rather than stale values.
        for socket_name in ("registry", "web", "secscan"):
            labels = {"host": hostname, "socket": socket_name}
            for metric in (
                "gunicorn_socket_queue_depth",
                "gunicorn_socket_active_connections",
                "gunicorn_socket_present",
            ):
                assert math.isnan(_value(registry, metric, labels))


class TestPush:
    @patch("workers.system_metrics_collector.push_to_gateway")
    def test_successful_push(self, mock_push):
        registry, metrics, hostname = _build_registry()

        assert _push(registry, metrics, hostname) is True

        mock_push.assert_called_once()

    @patch("workers.system_metrics_collector.push_to_gateway")
    def test_push_uses_configured_timeout(self, mock_push):
        registry, metrics, hostname = _build_registry()

        _push(registry, metrics, hostname)

        assert mock_push.call_args.kwargs["timeout"] > 0

    @patch("workers.system_metrics_collector.push_to_gateway")
    def test_pushgateway_failure_increments_errors(self, mock_push):
        mock_push.side_effect = Exception("connection refused")
        registry, metrics, hostname = _build_registry()

        assert _push(registry, metrics, hostname) is False

        assert _value(registry, "system_metrics_collector_errors_total", {"host": hostname}) == 1.0


class TestPushWindowMaxima:
    @patch("workers.system_metrics_collector.push_to_gateway")
    @patch("workers.system_metrics_collector.os.path.exists")
    @patch("workers.system_metrics_collector._read_proc_net_unix")
    def test_publishes_max_and_resets_window(self, mock_read, mock_exists, mock_push):
        mock_exists.return_value = True
        mock_read.return_value = {"/tmp/gunicorn_registry.sock": {"pending": 75, "active": 0}}
        registry, metrics, hostname = _build_registry()

        _sample(metrics, hostname)
        _push_window_maxima(registry, metrics, hostname)

        labels = {"host": hostname, "socket": "registry"}
        assert _value(registry, "gunicorn_socket_queue_depth_max", labels) == 75.0
        with metrics["maxima_lock"]:
            assert metrics["maxima"]["registry"] == 0

    @patch("workers.system_metrics_collector.push_to_gateway")
    @patch("workers.system_metrics_collector.os.path.exists")
    @patch("workers.system_metrics_collector._read_proc_net_unix")
    def test_merges_maxima_back_on_failed_push(self, mock_read, mock_exists, mock_push):
        mock_exists.return_value = True
        mock_read.return_value = {"/tmp/gunicorn_registry.sock": {"pending": 75, "active": 0}}
        mock_push.side_effect = Exception("connection refused")
        registry, metrics, hostname = _build_registry()

        _sample(metrics, hostname)
        _push_window_maxima(registry, metrics, hostname)

        with metrics["maxima_lock"]:
            assert metrics["maxima"]["registry"] == 75


class TestPushLoop:
    @patch("workers.system_metrics_collector._push_window_maxima")
    def test_pushes_until_stopped(self, mock_push_maxima):
        registry, metrics, hostname = _build_registry()

        stop_event = threading.Event()
        stop_event.set()  # already stopped: loop body must never run
        _push_loop(registry, metrics, hostname, stop_event)

        mock_push_maxima.assert_not_called()
