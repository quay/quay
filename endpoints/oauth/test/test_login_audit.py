import pytest
from flask import session
from mock import patch

from app import app as application
from data import model
from data.database import LogEntry3
from data.logs_model.table_logs_model import TableLogsModel
from endpoints.oauth.login import _perform_login
from test.fixtures import *


@pytest.mark.parametrize("audit_enabled", [True, False])
@pytest.mark.parametrize("has_prompts", [True, False])
def test_federated_login_audit(app, audit_enabled, has_prompts):
    user = model.user.get_user("devtable")
    events = []

    def record_audit(*args, **kwargs):
        assert session["_user_id"] == user.uuid
        events.append("audit")

    def check_prompts(user_obj):
        assert user_obj == user
        events.append("prompts")
        return has_prompts

    with patch.dict(
        application.config,
        {"ACTION_LOG_AUDIT_LOGINS": audit_enabled, "FEATURE_EXTENDED_ACTION_LOGGING": False},
    ):
        with app.test_request_context(
            headers={"User-Agent": "quay-test-agent"}, environ_base={"REMOTE_ADDR": "127.0.0.1"}
        ):
            with patch("auth.log.logs_model.log_action", side_effect=record_audit) as audit:
                with patch("endpoints.oauth.login.model.user.has_user_prompts", check_prompts):
                    response = _perform_login(user, "Test OIDC")

    assert response.status_code == 302
    assert response.location.endswith("/updateuser" if has_prompts else "/")
    assert events == (["audit", "prompts"] if audit_enabled else ["prompts"])
    if audit_enabled:
        audit.assert_called_once_with(
            "login_success",
            "devtable",
            repository=None,
            performer=user,
            ip="127.0.0.1",
            metadata={"type": "quayauth", "useragent": "quay-test-agent"},
        )
    else:
        audit.assert_not_called()


def test_federated_login_audit_persists_performer(app):
    user = model.user.get_user("devtable")
    kind = model.log.get_log_entry_kinds()["login_success"]
    LogEntry3.delete().where(LogEntry3.kind == kind).execute()

    with patch.dict(application.config, {"ACTION_LOG_AUDIT_LOGINS": True}):
        with app.test_request_context():
            with patch("auth.log.logs_model.log_action", side_effect=TableLogsModel().log_action):
                with patch("endpoints.oauth.login.model.user.has_user_prompts", return_value=False):
                    response = _perform_login(user, "Test OIDC")

    assert response.status_code == 302
    entries = list(LogEntry3.select().where(LogEntry3.kind == kind))
    assert len(entries) == 1
    assert entries[0].account == user.id
    assert entries[0].performer == user.id


def test_federated_login_extended_audit(app):
    user = model.user.get_user("devtable")
    with patch.dict(
        application.config,
        {"ACTION_LOG_AUDIT_LOGINS": True, "FEATURE_EXTENDED_ACTION_LOGGING": True},
    ):
        with app.test_request_context(
            "/oauth/callback?code=QUAY_FIXTURE_ONLY-code&state=QUAY_FIXTURE_ONLY-state"
        ):
            with patch("auth.log.logs_model.log_action") as audit:
                with patch("endpoints.oauth.login.model.user.has_user_prompts", return_value=False):
                    _perform_login(user, "Test OIDC")

    audit.assert_called_once()
    assert audit.call_args.kwargs["performer"] == user
    assert audit.call_args.kwargs["performer_kind"] == "user"
    assert "QUAY_FIXTURE_ONLY" not in audit.call_args.kwargs["request_url"]


def test_federated_login_failed_session_is_not_audited(app):
    user = model.user.get_user("devtable")
    with patch.dict(application.config, {"ACTION_LOG_AUDIT_LOGINS": True}):
        with app.test_request_context():
            with patch("endpoints.oauth.login.common_login", return_value=(False, None)):
                with patch("auth.log.logs_model.log_action") as audit:
                    with patch("endpoints.oauth.login._render_ologin_error") as render_error:
                        response = _perform_login(user, "Test OIDC")

    assert response == render_error.return_value
    render_error.assert_called_once_with("Test OIDC", "Could not login. Account may be disabled")
    audit.assert_not_called()
