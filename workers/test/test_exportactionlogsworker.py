import json
import logging
import os
from datetime import datetime, timedelta
from unittest.mock import patch

import boto3
import pytest
from httmock import HTTMock, urlmatch
from moto import mock_aws

from app import app as realapp
from app import storage as test_storage
from data import database, model
from data.logs_model import logs_model
from storage import DistributedStorage, LocalStorage, S3Storage, StorageContext
from test.fixtures import *
from workers.exportactionlogsworker import (
    POLL_PERIOD_SECONDS,
    ExportActionLogsWorker,
    ExportResult,
)

_TEST_CONTENT = os.urandom(1024)
_TEST_BUCKET = "somebucket"
_TEST_USER = "someuser"
_TEST_PASSWORD = "somepassword"
_TEST_PATH = "some/path"
_TEST_CONTEXT = StorageContext("nyc", None, None, None)


@pytest.fixture(params=["test", "local", "mock_aws"])
def storage_engine(request, tmpdir):
    if request.param == "test":
        yield test_storage
    elif request.param == "local":
        yield DistributedStorage({"foo": LocalStorage(_TEST_CONTEXT, str(tmpdir))}, ["foo"])
    else:
        with mock_aws():
            # Create a test bucket and put some test content.
            boto3.client("s3").create_bucket(Bucket=_TEST_BUCKET)
            engine = DistributedStorage(
                {
                    "foo": S3Storage(
                        _TEST_CONTEXT, _TEST_PATH, _TEST_BUCKET, _TEST_USER, _TEST_PASSWORD
                    )
                },
                ["foo"],
            )
            yield engine


@patch("workers.exportactionlogsworker.validate_external_registry_url")
def test_export_logs_failure(mock_ssrf, initialized_db):
    # Make all uploads fail.
    test_storage.put_content("local_us", "except_upload", b"true")

    repo = model.repository.get_repository("devtable", "simple")
    user = model.user.get_user("devtable")

    worker = ExportActionLogsWorker(None)
    called = [{}]

    @urlmatch(netloc=r"testcallback")
    def handle_request(url, request):
        called[0] = json.loads(request.body)
        return {"status_code": 200, "content": "{}"}

    def format_date(datetime):
        return datetime.strftime("%m/%d/%Y")

    now = datetime.now()
    with HTTMock(handle_request):
        with pytest.raises(IOError):
            worker._process_queue_item(
                {
                    "export_id": "someid",
                    "repository_id": repo.id,
                    "namespace_id": repo.namespace_user.id,
                    "namespace_name": "devtable",
                    "repository_name": "simple",
                    "start_time": format_date(now + timedelta(days=-10)),
                    "end_time": format_date(now + timedelta(days=10)),
                    "callback_url": "https://testcallback/",
                    "callback_email": None,
                },
                test_storage,
            )

    test_storage.remove("local_us", "except_upload")

    assert called[0]
    assert called[0]["export_id"] == "someid"
    assert called[0]["status"] == "failed"


@pytest.mark.parametrize(
    "has_logs",
    [
        True,
        False,
    ],
)
@patch("workers.exportactionlogsworker.validate_external_registry_url")
def test_export_logs(mock_ssrf, initialized_db, storage_engine, has_logs):
    # Delete all existing logs.
    database.LogEntry3.delete().execute()

    repo = model.repository.get_repository("devtable", "simple")
    user = model.user.get_user("devtable")

    now = datetime.now()
    if has_logs:
        # Add new logs over a multi-day period.
        for index in range(-10, 10):
            logs_model.log_action(
                "push_repo",
                "devtable",
                user,
                "0.0.0.0",
                {"index": index},
                repo,
                timestamp=now + timedelta(days=index),
            )

    worker = ExportActionLogsWorker(None)
    called = [{}]

    @urlmatch(netloc=r"testcallback")
    def handle_request(url, request):
        called[0] = json.loads(request.body)
        return {"status_code": 200, "content": "{}"}

    def format_date(datetime):
        return datetime.strftime("%m/%d/%Y")

    with patch.dict(
        realapp.config,
        {"PREFERRED_URL_SCHEME": "https", "LOG_EXPORT_URL_SCHEME_REQUIRES_HTTPS": True},
    ):
        with HTTMock(handle_request):
            worker._process_queue_item(
                {
                    "export_id": "someid",
                    "repository_id": repo.id,
                    "namespace_id": repo.namespace_user.id,
                    "namespace_name": "devtable",
                    "repository_name": "simple",
                    "start_time": format_date(now + timedelta(days=-10)),
                    "end_time": format_date(now + timedelta(days=10)),
                    "callback_url": "https://testcallback/",
                    "callback_email": None,
                },
                storage_engine,
            )

    assert called[0]
    assert called[0]["export_id"] == "someid"
    assert called[0]["status"] == "success"

    url = called[0]["exported_data_url"]

    # Not direct download url from storage
    if url != storage_engine.get_direct_download_url(
        storage_engine.preferred_locations, "exportedactionlogs"
    ):
        if url.find("https://localhost:5000/exportedlogs/") == 0:
            storage_id, _ = url[len("https://localhost:5000/exportedlogs/") :].split("?")
        else:
            assert (
                url.find(
                    "https://somebucket.s3.amazonaws.com/" + _TEST_PATH + "/exportedactionlogs/"
                )
                == 0
            )
            storage_id, _ = url[
                len("https://somebucket.s3.amazonaws.com/" + _TEST_PATH + "/exportedactionlogs/") :
            ].split("?")

        created = storage_engine.get_content(
            storage_engine.preferred_locations, "exportedactionlogs/" + storage_id
        )
        logging.debug("PAYLOAD: %s", created)
        created_json = json.loads(created)

        if has_logs:
            found = set()
            for log in created_json["logs"]:
                if log.get("terminator"):
                    continue

                found.add(log["metadata"]["index"])

            for index in range(-10, 10):
                assert index in found
        else:
            assert created_json["logs"] == [{"terminator": True}]


def _make_job_details(callback_url, callback_email=None):
    """Helper to build a minimal job_details dict for _report_results tests."""
    return {
        "export_id": "test-export-id",
        "start_time": "01/01/2026",
        "end_time": "01/31/2026",
        "namespace_name": "devtable",
        "repository_name": "simple",
        "callback_url": callback_url,
        "callback_email": callback_email,
    }


class TestExportLogsWorkerSSRFProtection:
    """Tests for SSRF protection in the export action logs worker."""

    def test_blocked_callback_skips_post(self, initialized_db):
        """Worker skips POST when callback URL points to a blocked address."""
        worker = ExportActionLogsWorker(None)
        called = [False]

        @urlmatch(netloc=r"169.254.169.254")
        def handle_request(url, request):
            called[0] = True
            return {"status_code": 200, "content": "{}"}

        job_details = _make_job_details("https://169.254.169.254/latest/meta-data")

        with HTTMock(handle_request):
            worker._report_results(
                job_details, ExportResult.SUCCESSFUL_EXPORT, "http://example.com/export"
            )

        assert not called[0]

    def test_blocked_callback_still_sends_email(self, initialized_db):
        """Worker skips POST but still sends email when callback URL is blocked."""
        worker = ExportActionLogsWorker(None)
        job_details = _make_job_details(
            "https://169.254.169.254/latest/meta-data",
            callback_email="test@example.com",
        )

        with patch("workers.exportactionlogsworker.send_logs_exported_email") as mock_email:
            worker._report_results(
                job_details, ExportResult.SUCCESSFUL_EXPORT, "http://example.com/export"
            )
            mock_email.assert_called_once()
