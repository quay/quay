import logging
import os
import shutil
from unittest.mock import MagicMock

import pytest
from peewee import OperationalError
from playhouse.pool import MaxConnectionsExceeded

from data.database import User, configure, db_disallow_replica_use, read_only_config
from data.readreplica import (
    AutomaticFailoverWrapper,
    ReadOnlyModeException,
    _failover_warning_state,
)
from test.fixtures import *
from test.testconfig import FakeTransaction


@pytest.mark.skipif(bool(os.environ.get("TEST_DATABASE_URI")), reason="Testing requires SQLite")
def test_readreplica(init_db_path, tmpdir_factory):
    primary_file = str(tmpdir_factory.mktemp("data").join("primary.db"))
    replica_file = str(tmpdir_factory.mktemp("data").join("replica.db"))

    # Copy the initialized database to two different locations.
    shutil.copy2(init_db_path, primary_file)
    shutil.copy2(init_db_path, replica_file)

    db_config = {
        "DB_URI": "sqlite:///{0}".format(primary_file),
        "DB_READ_REPLICAS": [
            {"DB_URI": "sqlite:///{0}".format(replica_file)},
        ],
        "DB_CONNECTION_ARGS": {
            "threadlocals": True,
            "autorollback": True,
        },
        "DB_TRANSACTION_FACTORY": lambda x: FakeTransaction(),
        "FOR_TESTING": True,
        "DATABASE_SECRET_KEY": "QUAY_FIXTURE_ONLY-anothercrazykey!",
    }

    # Initialize the DB with the primary and the replica.
    configure(db_config)
    assert not read_only_config.obj.is_readonly
    assert read_only_config.obj.read_replicas

    # Ensure we can read the data.
    devtable_user = User.get(username="devtable")
    assert devtable_user.username == "devtable"

    # Configure with a bad primary. Reading should still work since we're hitting the replica.
    db_config["DB_URI"] = "sqlite:///does/not/exist"
    configure(db_config)

    assert not read_only_config.obj.is_readonly
    assert read_only_config.obj.read_replicas

    devtable_user = User.get(username="devtable", can_use_read_replica=True)
    assert devtable_user.username == "devtable"

    # Force us to hit the master and ensure it doesn't work.
    with db_disallow_replica_use():
        with pytest.raises(OperationalError):
            User.get(username="devtable")

    # Explicitly disallow replica use and ensure it doesn't work.
    with pytest.raises(OperationalError):
        User.get(username="devtable", can_use_read_replica=False)

    # Default to hitting the master and ensure it doesn't work.
    with pytest.raises(OperationalError):
        User.get(username="devtable")

    # Test read replica again.
    devtable_user = User.get(username="devtable", can_use_read_replica=True)
    assert devtable_user.username == "devtable"

    # Try to change some data. This should fail because the primary is broken.
    with pytest.raises(OperationalError):
        devtable_user.email = "newlychanged"
        devtable_user.save()

    # Fix the primary and try again.
    db_config["DB_URI"] = "sqlite:///{0}".format(primary_file)
    configure(db_config)

    assert not read_only_config.obj.is_readonly
    assert read_only_config.obj.read_replicas

    devtable_user.email = "newlychanged"
    devtable_user.save()

    # Mark the system as readonly.
    db_config["DB_URI"] = "sqlite:///{0}".format(primary_file)
    db_config["REGISTRY_STATE"] = "readonly"
    configure(db_config)

    assert read_only_config.obj.is_readonly
    assert read_only_config.obj.read_replicas

    # Ensure all write operations raise a readonly mode exception.
    with pytest.raises(ReadOnlyModeException):
        devtable_user.email = "newlychanged2"
        devtable_user.save()

    with pytest.raises(ReadOnlyModeException):
        User.create(username="foo")

    with pytest.raises(ReadOnlyModeException):
        User.delete().where(User.username == "foo").execute()

    with pytest.raises(ReadOnlyModeException):
        User.update(username="bar").where(User.username == "foo").execute()

    # Reset the config on the DB, so we don't mess up other tests.
    configure(
        {
            "DB_URI": "sqlite:///{0}".format(primary_file),
            "DB_CONNECTION_ARGS": {
                "threadlocals": True,
                "autorollback": True,
            },
            "DB_TRANSACTION_FACTORY": lambda x: FakeTransaction(),
            "DATABASE_SECRET_KEY": "QUAY_FIXTURE_ONLY-anothercrazykey!",
        }
    )


class _Diag:
    message_primary = "cancelling statement due to statement timeout"


class _FakePGError(Exception):
    sqlstate = "57014"
    diag = _Diag()


class TestAutomaticFailoverWrapperLogging:
    @pytest.fixture(autouse=True)
    def _reset_failover_throttle(self):
        _failover_warning_state.clear()
        yield
        _failover_warning_state.clear()

    @staticmethod
    def _warnings(caplog):
        return [r for r in caplog.records if r.levelno == logging.WARNING]

    def _wrapper(self, replica_error=None):
        replica = MagicMock()
        replica.connect_params = {"host": "replica.test", "port": 5001}
        if replica_error is not None:
            replica.execute_sql.side_effect = replica_error
        primary = MagicMock()
        return AutomaticFailoverWrapper(replica, primary), replica, primary

    def test_replica_use_is_logged_at_debug(self, caplog):
        wrapper, replica, primary = self._wrapper()

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            wrapper.execute_sql("SELECT 1", ())

        assert "Using read replica replica.test:5001" in caplog.text
        replica.execute_sql.assert_called_once_with("SELECT 1", ())
        primary.execute_sql.assert_not_called()

    def test_replica_failure_logs_warning_and_falls_back_to_primary(self, caplog):
        wrapper, replica, primary = self._wrapper(OperationalError("replica down"))

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            wrapper.execute_sql("SELECT 1", None)

        warnings = [r for r in caplog.records if r.levelno == logging.WARNING]
        assert len(warnings) == 1
        assert "replica.test:5001" in warnings[0].getMessage()
        assert "retrying query on the primary" in warnings[0].getMessage()
        primary.execute_sql.assert_called_once_with("SELECT 1", None)

    def test_query_parameters_are_never_logged(self, caplog):
        wrapper, _, _ = self._wrapper()

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            wrapper.execute_sql("SELECT * FROM user WHERE email = %s", ("secret@example.com",))

        assert "secret@example.com" not in caplog.text

    def test_logged_sql_is_truncated(self, caplog):
        wrapper, _, _ = self._wrapper()

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            wrapper.execute_sql("SELECT " + "x" * 500, ())

        assert "x" * 200 not in caplog.text

    def test_failure_logs_class_sqlstate_and_reason(self, caplog):
        """
        Verifies that the log captures all components of the failure: the SQL query,
        the state of the connection and the exact reason why the connection was rejected,
        without leaking any other information.
        """
        err = OperationalError(_FakePGError("x"))
        wrapper, _, _ = self._wrapper(err)

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            wrapper.execute_sql("SELECT 1", None)

        msg = [r for r in caplog.records if r.levelno == logging.WARNING][0].getMessage()
        assert "_FakePGError" in msg and "57014" in msg and "statement timeout" in msg

    def test_never_logs_values_from_exception_content(self, caplog):
        """
        Verifies that we never log details from the raised exception.
        """
        leaky = _FakePGError(
            "canceling...\nCONTEXT: unnamed portal with parameters: $1 = 'secret@example.com'"
        )
        wrapper, _, _ = self._wrapper(OperationalError(leaky))

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            wrapper.execute_sql("SELECT * FROM user WHERE email = $1", ("secret@example.com",))

        assert "secret@example.com" not in caplog.text
        assert all(r.exc_info is None for r in caplog.records)

    def test_repeated_failures_within_interval_warn_once(self, caplog):
        """
        Verifies that only the first failure within an interval is logged.
        """
        wrapper, _, primary = self._wrapper(OperationalError("replica down"))

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            for _ in range(5):
                wrapper.execute_sql("SELECT 1", None)

        assert len(self._warnings(caplog)) == 1
        suppressed = [
            r
            for r in caplog.records
            if r.levelno == logging.DEBUG and "failed, retrying query" in r.getMessage()
        ]

        assert len(suppressed) == 4
        # every query still fell back to primary, suppressed or not
        assert primary.execute_sql.call_count == 5

    def test_next_warning_reports_suppressed_count(self, caplog):
        """
        Verifies that the next warning contains the number of suppressed errors.
        """
        wrapper, _, primary = self._wrapper(OperationalError("replica down"))

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            # 1 warning + 2 suppressed calls
            for _ in range(3):
                wrapper.execute_sql("SELECT 1", None)

            # pretend the interval has passed since last warning
            _failover_warning_state["replica.test:5001"][0] -= 61

            # exceute another SQL call
            wrapper.execute_sql("SELECT 1", None)

        warnings = self._warnings(caplog)
        assert len(warnings) == 2
        assert "0 similar failures suppressed" in warnings[0].getMessage()
        assert "2 similar failures suppressed" in warnings[1].getMessage()

    def test_throttle_is_per_replica(self, caplog):
        """
        Asserts that throttling is done per defined replica, if there is more than one.
        """
        first, _, _ = self._wrapper(OperationalError("replica down"))
        second, second_replica, _ = self._wrapper(OperationalError("replica down"))
        second_replica.connect_params = {"host": "other.test", "port": 5002}

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            first.execute_sql("SELECT 1", None)
            second.execute_sql("SELECT 1", None)
            first.execute_sql("SELECT 1", None)  # <--- should be suppressed

        # verify that first replica is suppressed
        messages = [r.getMessage() for r in self._warnings(caplog)]
        assert len(messages) == 2
        assert any("replica.test:5001" in m for m in messages)
        assert any("other.test:5002" in m for m in messages)

    def test_full_replica_pool_falls_back_to_primary(self, caplog):
        """
        Verifies that a query that encounters a full replica pool falls back immediately
        to the primary database.
        """
        wrapper, _, primary = self._wrapper(MaxConnectionsExceeded("pool is full"))

        with caplog.at_level(logging.DEBUG, logger="data.readreplica"):
            result = wrapper.execute_sql("SELECT 1", None)

        assert result is primary.execute_sql.return_value
        primary.execute_sql.assert_called_once_with("SELECT 1", None)
        assert "MaxConnectionsExceeded" in self._warnings(caplog)[0].getMessage()
