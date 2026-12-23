import json
import ssl
from contextlib import contextmanager
from unittest.mock import MagicMock, patch
from urllib.parse import parse_qs, urlsplit

import pytest

from data.logs_model.logs_producer import LogSendException
from data.logs_model.logs_producer.splunk_logs_producer import SplunkLogsProducer
from data.logs_model.splunk_logs_model import SplunkLogsModel
from data.model import config

LOGIN = b"<response><sessionKey>QUAY_FIXTURE_ONLY-session</sessionKey></response>"
ENTRY = b"""<entry xmlns="http://www.w3.org/2005/Atom">
<title>test-index</title><link rel="alternate" href="/services/data/indexes/test-index"/>
<content type="text/xml"><dict xmlns="http://dev.splunk.com/ns/rest"/></content></entry>"""
FEED = b'<feed xmlns="http://www.w3.org/2005/Atom">' + ENTRY + b"</feed>"


@contextmanager
def mocked_connections(connection_class, responses):
    """Exercise the SDK handler and client with mocked HTTP connections only."""
    connections = []
    pending = iter(responses)

    def connect(host, port, **kwargs):
        status, body = next(pending)
        connection = MagicMock()
        response = connection.getresponse.return_value
        response.status = status
        response.reason = "OK" if status == 200 else "Not Found"
        response.getheader.return_value = "close"
        response.getheaders.return_value = []
        response.read.return_value = body
        if isinstance(body, Exception):
            connection.getresponse.side_effect = body
        connections.append((host, port, kwargs, connection))
        return connection

    with patch("splunklib.binding.client." + connection_class, side_effect=connect):
        yield connections


def producer_config(**kwargs):
    return {
        "host": "splunk.example",
        "port": 8089,
        "bearer_token": None,
        "index_prefix": "test-index",
        **kwargs,
    }


@pytest.mark.parametrize("create_index", [False, True])
@pytest.mark.parametrize("scheme", ["http", "https"])
@pytest.mark.parametrize("verify_ssl", [False, True])
@pytest.mark.parametrize("ca_path", [None, "/test/ca.pem"])
def test_timeout_starts_after_index_setup(create_index, scheme, verify_ssl, ca_path):
    responses = [(200, LOGIN)]
    responses += [(404, b"missing"), (200, b""), (200, FEED)] if create_index else [(200, FEED)]
    responses.append((200, b""))
    connection_class = "HTTPSConnection" if scheme == "https" else "HTTPConnection"

    with (
        patch("ssl.SSLContext.load_verify_locations") as load_ca,
        mocked_connections(connection_class, responses) as calls,
    ):
        producer = SplunkLogsProducer(
            **producer_config(url_scheme=scheme, verify_ssl=verify_ssl, ssl_ca_path=ca_path)
        )
        startup_count = 4 if create_index else 2
        assert len(calls) == startup_count
        producer.send({"kind": "login_success"})

    if ca_path:
        load_ca.assert_called_once_with(cafile=ca_path)
    else:
        load_ca.assert_not_called()
    assert len(calls) == startup_count + 1
    for host, port, kwargs, connection in calls:
        assert (host, port) == ("splunk.example", 8089)
        if scheme == "http":
            assert "context" not in kwargs
        else:
            context = kwargs["context"]
            assert context.verify_mode == (ssl.CERT_REQUIRED if verify_ssl else ssl.CERT_NONE)
            assert context.check_hostname is verify_ssl
    if scheme == "https" and verify_ssl:
        assert all(call[2]["context"] is calls[0][2]["context"] for call in calls)
    for _, _, kwargs, connection in calls[:-1]:
        assert "timeout" not in kwargs
        connection.sock.settimeout.assert_not_called()
    assert calls[-1][2]["timeout"] == 10
    calls[-1][3].sock.settimeout.assert_called_once_with(10)
    methods_and_paths = [call[3].request.call_args.args[:2] for call in calls]
    assert methods_and_paths[0][0] == "POST"
    assert urlsplit(methods_and_paths[0][1]).path == "/services/auth/login"
    assert methods_and_paths[1][0] == "GET"
    assert urlsplit(methods_and_paths[1][1]).path.endswith("/data/indexes/test-index")
    if create_index:
        assert methods_and_paths[2][0] == "POST"
        assert urlsplit(methods_and_paths[2][1]).path.endswith("/data/indexes/")
        assert methods_and_paths[3][0] == "GET"
        assert urlsplit(methods_and_paths[3][1]).path.endswith("/data/indexes/test-index")
    method, path = methods_and_paths[-1]
    assert method == "POST"
    assert urlsplit(path).path == "/services/receivers/simple"
    assert parse_qs(urlsplit(path).query) == {
        "index": ["test-index"],
        "host": ["quay"],
        "sourcetype": ["access_combined"],
    }
    _, _, body, headers = calls[-1][3].request.call_args.args
    assert json.loads(body) == {"kind": "login_success"}
    assert headers["Authorization"] == "Splunk QUAY_FIXTURE_ONLY-session"


def test_timeout_is_scoped_to_each_producer():
    responses = [(200, LOGIN), (200, FEED)] * 2 + [(200, b""), (200, b"")]
    with mocked_connections("HTTPSConnection", responses) as calls:
        first = SplunkLogsProducer(**producer_config())
        second = SplunkLogsProducer(**producer_config())
        first.send({"kind": "first"})
        second.send({"kind": "second"})

    assert [call[2].get("timeout") for call in calls] == [None, None, None, None, 10, 10]
    assert calls[0][2]["context"] is calls[4][2]["context"]
    assert calls[2][2]["context"] is calls[5][2]["context"]
    assert calls[0][2]["context"] is not calls[2][2]["context"]


@pytest.mark.parametrize(
    "allow_without_logging,allow_pulls,kind,raises",
    [
        (False, False, "login_success", True),
        (False, True, "login_success", False),
        (True, False, "login_success", False),
        (False, True, "pull_repo", False),
        (False, True, "push_repo", True),
    ],
)
def test_timeout_preserves_strict_logging_policy(allow_without_logging, allow_pulls, kind, raises):
    responses = [(200, LOGIN), (200, FEED), (200, TimeoutError("fixture timeout"))]
    with (
        patch.object(
            config,
            "app_config",
            {
                "ALLOW_WITHOUT_STRICT_LOGGING": allow_without_logging,
                "ALLOW_PULLS_WITHOUT_STRICT_LOGGING": allow_pulls,
            },
        ),
        mocked_connections("HTTPSConnection", responses) as calls,
    ):
        model = SplunkLogsModel(producer="splunk", splunk_config=producer_config())
        if raises:
            with pytest.raises(LogSendException, match="fixture timeout"):
                model.log_action(kind)
        else:
            model.log_action(kind)

    assert len(calls) == 3  # The SDK default is zero retries.
    assert calls[-1][2]["timeout"] == 10
    calls[-1][3].sock.settimeout.assert_called_once_with(10)
    calls[-1][3].close.assert_called_once()
