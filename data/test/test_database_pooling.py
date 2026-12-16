import os
import threading
import time
from unittest.mock import MagicMock, patch

import pytest
from peewee import OperationalError
from playhouse.pool import MaxConnectionsExceeded, PooledSqliteDatabase

from data.database import ObservablePooledDatabase


# Create a concrete test database class combining the mixin with SQLite
class _TestPooledDB(ObservablePooledDatabase, PooledSqliteDatabase):
    """Test database class for unit testing pool pre-ping functionality."""

    pass


class TestObservablePooledDatabase:
    """Tests for connection pool pre-ping functionality."""

    def test_connect_does_not_probe_connection(self):
        """
        Peewee is responsible for the connection liveness so we just need to verify here
        that our override does not run its own query.
        """
        # Create a concrete instance with in-memory SQLite
        db = _TestPooledDB(":memory:")

        # Mock the parent _connect to return a mock connection
        mock_conn = MagicMock()

        # Mock parent's _connect to return our mock connection
        with patch.object(PooledSqliteDatabase, "_connect", return_value=mock_conn):
            # Call _connect to initialize the connection
            result = db._connect()

            # Verify the same connection is returned (not closed)
            assert result == mock_conn
            mock_conn.close.assert_not_called()
            mock_conn.cursor.assert_not_called()


class TestPoolWait:
    @staticmethod
    def _hold_connection(db):
        """
        Takes the only connection in the pool from another thread and keeps it until
        the returned event is set.
        """
        taken, released = threading.Event(), threading.Event()

        def hold():
            db.connect()
            taken.set()
            released.wait(10)
            db.close()

        holder = threading.Thread(target=hold, daemon=True)
        holder.start()
        assert taken.wait(5)
        return holder, released

    def test_connect_waits_for_returned_connection(self, tmp_path):
        """
        Verifies that a full pool makes the caller wait, and that the caller gets
        the connection once it is returned.
        """
        path = os.path.join(tmp_path, "pool.db")

        db = _TestPooledDB(path, max_connections=1, timeout=5, check_same_thread=False)
        holder, released = self._hold_connection(db)
        timer = threading.Timer(0.3, released.set)
        timer.start()

        start = time.monotonic()
        try:
            db.connect()
            waited = time.monotonic() - start
            assert 0.2 <= waited < 4
            assert db.execute_sql("SELECT 1").fetchone() == (1,)
        finally:
            released.set()
            holder.join()
            db.close_all()

    def test_connect_raises_after_wait_timeout(self, tmp_path):
        """
        Verifies that the wait is bounded if no connection is ever returned.
        """
        path = os.path.join(tmp_path, "pool.db")

        db = _TestPooledDB(path, max_connections=1, timeout=0.3)

        holder, released = self._hold_connection(db)

        start = time.monotonic()
        try:
            with pytest.raises(MaxConnectionsExceeded):
                db.connect()
            assert time.monotonic() - start >= 0.2
        finally:
            released.set()
            holder.join(5)
            db.close_all()
