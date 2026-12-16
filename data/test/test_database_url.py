from contextlib import nullcontext

import pytest

from data.database import (
    DEFAULT_DB_POOL_WAIT_TIMEOUT,
    DEFAULT_DB_REPLICA_POOL_WAIT_TIMEOUT,
    _db_from_url,
)


@pytest.mark.parametrize(
    "scheme, expected_context",
    [
        ("postgresql+psycopg2", pytest.raises(ValueError, match="Unsupported database scheme")),
        ("postgresql", nullcontext()),
        ("oracle", pytest.raises(ValueError, match="Unsupported database scheme")),
        ("mysql+pymysql", nullcontext()),
    ],
)
def test_validate_db_schemes(scheme, expected_context):
    """
    Verifies that on unknown or unsupported db schemas we see the ValueError properly
    raised.
    """
    with expected_context:
        _db_from_url(f"{scheme}://user:pass@localhost/db", {})


@pytest.mark.parametrize("is_read_replica", [True, False])
def test_driver_autocommit_option_is_dropped(is_read_replica):
    """
    Verifies that the driver properly drops _driver_autocommit before calling the read replica
    given that Peewee sets it automatically on all connections now.
    """
    db = _db_from_url(
        "postgresql://user:pass@localhost/db",
        {"_driver_autocommit": True},
        is_read_replica=is_read_replica,
    )

    assert "_driver_autocommit" not in db.connect_params


def test_postgresql_tcp_liveness_defaults_are_in():
    """
    Verifies that the driver successfully applies default values for keepalive probes.
    """
    db = _db_from_url("postgresql://user:pass@localhost/db", {})
    assert db.connect_params["tcp_user_timeout"] == 10000
    assert db.connect_params["keepalives_idle"] == 30
    assert db.connect_params["keepalives_interval"] == 10
    assert db.connect_params["keepalives_count"] == 3
    assert db.connect_params["prepare_threshold"] is None


@pytest.mark.parametrize(
    ("param_name", "value", "expected"),
    [
        ("tcp_user_timeout", {"tcp_user_timeout": 5000}, 5000),
        ("keepalives_idle", {"keepalives_idle": 10}, 10),
        ("keepalives_interval", {"keepalives_interval": 20}, 20),
        ("keepalives_count", {"keepalives_count": 5}, 5),
        ("prepare_threshold", {"prepare_threshold": 50}, 50),
    ],
)
def test_probes_can_be_overridden(param_name, value, expected):
    """
    Verifies that provided overrides to any of the parameters are successfully applied.
    """
    db = _db_from_url("postgresql://user:pass@localhost/db", value)
    assert db.connect_params[param_name] == expected


def test_verify_partial_probe_override_is_applied_properly():
    """
    Verifies that the function accepts any kind of overrides and applies them properly.
    For instance, override only 3 of the provided parameters, keeping the rest on default values.
    """
    DB_CONNECTION_ARGS = {
        "tcp_user_timeout": 5000,
        "keepalives_count": 5,
        "prepare_threshold": 5,
    }

    db = _db_from_url("postgresql://user:pass@localhost/db", DB_CONNECTION_ARGS)

    assert db.connect_params["tcp_user_timeout"] == 5000
    assert db.connect_params["keepalives_idle"] == 30
    assert db.connect_params["keepalives_interval"] == 10
    assert db.connect_params["keepalives_count"] == 5
    assert db.connect_params["prepare_threshold"] == 5


def test_mysql_gets_no_tcp_liveness_defaults():
    """
    Makes sure that the defaults applied are only set for PostgreSQL backends, MySQL backends
    do not get additional parameters.
    """
    db = _db_from_url("mysql+pymysql://user:pass@localhost/db", {})
    assert "tcp_user_timeout" not in db.connect_params


@pytest.mark.parametrize(
    ("configured", "is_read_replica", "expected"),
    [
        ({}, False, DEFAULT_DB_POOL_WAIT_TIMEOUT),
        ({"timeout": 3}, False, 3),
        ({}, True, DEFAULT_DB_REPLICA_POOL_WAIT_TIMEOUT),
        ({"timeout": 3}, True, DEFAULT_DB_REPLICA_POOL_WAIT_TIMEOUT),
    ],
)
def test_pool_wait_timeout(monkeypatch, configured, is_read_replica, expected):
    """
    Verifies that the primary waits for a free connection, while replicas never wait,
    even if a timeout is configured so that queries fall back to the primary.
    """
    monkeypatch.setenv("DB_CONNECTION_POOLING", "true")
    db = _db_from_url(
        "postgresql://user:pass@localhost/db", dict(configured), is_read_replica=is_read_replica
    )
    assert db._wait_timeout == expected
