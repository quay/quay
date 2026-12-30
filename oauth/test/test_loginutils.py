from unittest.mock import MagicMock

from data import model
from oauth.login_utils import _conduct_oauth_login
from test.fixtures import *


def _login(auth_system, lid):
    login_service = MagicMock()
    login_service.service_id.return_value = "oidc"
    login_service.service_name.return_value = "OIDC"
    login_service.login_binding_field.return_value = "username"
    return _conduct_oauth_login(
        {},
        MagicMock(),
        auth_system,
        login_service,
        lid,
        "someuser",
        "some@example.com",
    )


def test_linked_oidc_user_logs_in_without_ldap(app):
    """
    An already created user linked with both OIDC and LDAP tree should be able to
    log into Quay UI even when LDAP is down.
    """
    user = model.user.get_user("devtable")
    model.user.attach_federated_login(
        user,
        "oidc",
        "devtable-sub",
    )
    auth_system = MagicMock(federated_service="ldap")
    auth_system.team_sync_backend = None

    result = _login(auth_system, "devtable-sub")

    assert result.user_obj == user
    auth_system.link_user.assert_not_called()


def test_unlinked_oidc_user_gets_clear_error_when_ldap_is_unavailable(app):
    """
    An OIDC user not linked to a specific user in LDAP must not be able to log into
    Quay UI via the OIDC provider and must get a clear message why.
    """
    auth_system = MagicMock(federated_service="ldap")
    auth_system.link_user.return_value = (None, "LDAP server is unavailable")

    result = _login(auth_system, "unknown-sub")

    assert result.user_obj is None
    assert "LDAP is unavailable" in result.error_message
