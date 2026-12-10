from test.fixtures import *  # isort: skip
from types import SimpleNamespace

import pytest
from mock import patch

# Import app before data.users: data.users -> externaloidc -> app -> data.users is circular
# when data.users is imported first (e.g. running this file on its own).
from app import usermanager  # noqa: F401
from data import database, model
from data.users import DatabaseUsers, UserAuthentication, get_users_handler
from endpoints.oauth.login import _conduct_oauth_login
from oauth.loginmanager import OAuthLoginManager
from oauth.oidc import OIDCLoginService
from oauth.services.github import GithubOAuthService
from test.analytics import analytics
from test.test_ldap import mock_ldap


@pytest.fixture(params=[None, "username", "email"])
def login_service(request, app):
    config = {"GITHUB": {}}
    if request is not None:
        config["GITHUB"]["LOGIN_BINDING_FIELD"] = request.param

    return GithubOAuthService(config, "GITHUB")


@pytest.fixture()
def oidc_login_service(app):
    config = {
        "REGISTRY_TITLE_SHORT": "quay-test",
        "TESTING": True,
        "OIDC_LOGIN_CONFIG": {
            "CLIENT_ID": "foo",
            "CLIENT_SECRET": "bar",
            "SERVICE_NAME": "Test Service",
            "OIDC_SERVER": "http://server-hostname/realms/server-realm/",
            "DEBUGGING": True,
        },
    }

    return OIDCLoginService(config, "OIDC_LOGIN_CONFIG")


@pytest.fixture(params=["Database", "LDAP", "OIDC"])
def auth_system(request, oidc_login_service):
    return _get_users_handler(request.param, oidc_login_service)


def _get_users_handler(auth_type, oidc_login_service):
    config = {}
    oauth_login = OAuthLoginManager(config)
    if auth_type == "LDAP":
        config["AUTHENTICATION_TYPE"] = auth_type
        config["LDAP_BASE_DN"] = ["dc=quay", "dc=io"]
        config["LDAP_ADMIN_DN"] = "uid=testy,ou=employees,dc=quay,dc=io"
        config["LDAP_ADMIN_PASSWD"] = "password"
        config["LDAP_USER_RDN"] = ["ou=employees"]

    if auth_type == "OIDC":
        config["AUTHENTICATION_TYPE"] = auth_type
        config["CLIENT_ID"] = "foo"
        config["CLIENT_SECRET"] = "bar"
        config["OIDC_SERVER"] = "http://server-hostname/realms/server-realm/"
        config["SERVICE_NAME"] = "Test Service"
        config["LOGIN_SCOPES"] = ["openid", "roles"]
        config["PREFERRED_GROUP_CLAIM_NAME"] = "groups"

        oauth_login.services.append(oidc_login_service)

    return get_users_handler(config, None, None, oauth_login)


def test_existing_account(app, auth_system, login_service):
    login_service_lid = "someexternaluser"

    # Create an existing bound federated user.
    created_user = model.user.create_federated_user(
        "someuser", "example@example.com", login_service.service_id(), login_service_lid, False
    )
    existing_user_count = database.User.select().count()

    with mock_ldap():
        result = _conduct_oauth_login(
            app.config,
            analytics,
            auth_system,
            login_service,
            login_service_lid,
            login_service_lid,
            "example@example.com",
        )

        assert result.user_obj == created_user

        # Ensure that no addtional users were created.
        current_user_count = database.User.select().count()
        assert current_user_count == existing_user_count


def test_new_account_via_database(app, login_service):
    existing_user_count = database.User.select().count()
    login_service_lid = "someexternaluser"
    internal_auth = DatabaseUsers()

    # Conduct login. Since the external user doesn't (yet) bind to a user in the database,
    # a new user should be created and bound to the external service.
    result = _conduct_oauth_login(
        app.config,
        analytics,
        internal_auth,
        login_service,
        login_service_lid,
        login_service_lid,
        "example@example.com",
    )
    assert result.user_obj is not None

    current_user_count = database.User.select().count()
    assert current_user_count == existing_user_count + 1

    # Find the user and ensure it is bound.
    new_user = model.user.get_user(login_service_lid)
    federated_login = model.user.lookup_federated_login(new_user, login_service.service_id())
    assert federated_login is not None

    # Ensure that a notification was created.
    assert list(
        model.notification.list_notifications(result.user_obj, kind_name="password_required")
    )


@pytest.mark.parametrize(
    "open_creation, invite_only, has_invite, expect_success",
    [
        # Open creation -> Success!
        (True, False, False, True),
        # Open creation + invite only + no invite -> Failure!
        (True, True, False, False),
        # Open creation + invite only + invite -> Success!
        (True, True, True, True),
        # Close creation -> Failure!
        (False, False, False, False),
    ],
)
def test_flagged_user_creation(
    app, open_creation, invite_only, has_invite, expect_success, login_service
):
    login_service_lid = "someexternaluser"
    email = "some@example.com"

    if has_invite:
        inviter = model.user.get_user("devtable")
        team = model.team.get_organization_team("buynlarge", "owners")
        model.team.add_or_invite_to_team(inviter, team, email=email)

    internal_auth = DatabaseUsers()

    with patch("features.USER_CREATION", open_creation):
        with patch("features.INVITE_ONLY_USER_CREATION", invite_only):
            # Conduct login.
            result = _conduct_oauth_login(
                app.config,
                analytics,
                internal_auth,
                login_service,
                login_service_lid,
                login_service_lid,
                email,
            )
            assert (result.user_obj is not None) == expect_success
            assert (result.error_message is None) == expect_success


@pytest.mark.parametrize(
    "binding_field, lid, lusername, lemail, expected_error",
    [
        # No binding field + newly seen user -> New unlinked user
        (None, "someid", "someunknownuser", "someemail@example.com", None),
        # sub binding field + unknown sub -> Error.
        ("sub", "someid", "someuser", "foo@bar.com", "sub someid not found in backing auth system"),
        # username binding field + unknown username -> Error.
        (
            "username",
            "someid",
            "someunknownuser",
            "foo@bar.com",
            "username someunknownuser not found in backing auth system",
        ),
        # email binding field + unknown email address -> Error.
        (
            "email",
            "someid",
            "someuser",
            "someemail@example.com",
            "email someemail@example.com not found in backing auth system",
        ),
        # No binding field + newly seen user -> New unlinked user.
        (None, "someid", "someuser", "foo@bar.com", None),
        # username binding field + valid username -> fully bound user.
        ("username", "someid", "someuser", "foo@bar.com", None),
        # sub binding field + valid sub -> fully bound user.
        ("sub", "someuser", "someusername", "foo@bar.com", None),
        # email binding field + valid email -> fully bound user.
        ("email", "someid", "someuser", "foo@bar.com", None),
        # username binding field + valid username + invalid email -> fully bound user.
        ("username", "someid", "someuser", "another@email.com", None),
        # email binding field + valid email + invalid username -> fully bound user.
        ("email", "someid", "someotherusername", "foo@bar.com", None),
    ],
)
def test_new_account_via_ldap(binding_field, lid, lusername, lemail, expected_error, app):
    existing_user_count = database.User.select().count()

    config = {"GITHUB": {}}
    if binding_field is not None:
        config["GITHUB"]["LOGIN_BINDING_FIELD"] = binding_field

    external_auth = GithubOAuthService(config, "GITHUB")
    internal_auth = _get_users_handler("LDAP", None)

    with mock_ldap():
        # Conduct OAuth login.
        result = _conduct_oauth_login(
            app.config, analytics, internal_auth, external_auth, lid, lusername, lemail
        )
        assert result.error_message == expected_error

        current_user_count = database.User.select().count()
        if expected_error is None:
            # Ensure that the new user was created and that it is bound to both the
            # external login service and to LDAP (if a binding_field was given).
            assert current_user_count == existing_user_count + 1
            assert result.user_obj is not None

            # Check the service bindings.
            external_login = model.user.lookup_federated_login(
                result.user_obj, external_auth.service_id()
            )
            assert external_login is not None

            internal_login = model.user.lookup_federated_login(
                result.user_obj, internal_auth.federated_service
            )
            if binding_field is not None:
                assert internal_login is not None
            else:
                assert internal_login is None

            # Ensure that no notification was created.
            assert not list(
                model.notification.list_notifications(
                    result.user_obj, kind_name="password_required"
                )
            )
        else:
            # Ensure that no addtional users were created.
            assert current_user_count == existing_user_count


def test_existing_account_in_ldap(app):
    config = {"GITHUB": {"LOGIN_BINDING_FIELD": "username"}}

    external_auth = GithubOAuthService(config, "GITHUB")
    internal_auth = _get_users_handler("LDAP", None)

    # Add an existing federated user bound to the LDAP account associated with `someuser`.
    bound_user = model.user.create_federated_user(
        "someuser", "foo@bar.com", internal_auth.federated_service, "someuser", False
    )

    existing_user_count = database.User.select().count()

    with mock_ldap():
        # Conduct OAuth login with the same lid and bound field. This should find the existing LDAP
        # user (via the `username` binding), and then bind Github to it as well.
        result = _conduct_oauth_login(
            app.config,
            analytics,
            internal_auth,
            external_auth,
            bound_user.username,
            bound_user.username,
            bound_user.email,
        )
        assert result.error_message is None

        # Ensure that the same user was returned, and that it is now bound to the Github account
        # as well.
        assert result.user_obj.id == bound_user.id

        # Ensure that no additional users were created.
        current_user_count = database.User.select().count()
        assert current_user_count == existing_user_count

        # Check the service bindings.
        external_login = model.user.lookup_federated_login(
            result.user_obj, external_auth.service_id()
        )
        assert external_login is not None

        internal_login = model.user.lookup_federated_login(
            result.user_obj, internal_auth.federated_service
        )
        assert internal_login is not None


@pytest.mark.parametrize(
    "binding_field, lid, lusername, lemail, additional_login_info, expected_error",
    [
        # No binding field + newly seen user -> New unlinked user
        (None, "someid", "someunknownuser", "someemail@example.com", None, None),
        # No binding field + newly seen user with additional login info -> New unlinked user
        (
            None,
            "someid",
            "someunknownuser",
            "someemail@example.com",
            {"group": "information", "is": "here"},
            None,
        ),
        # sub binding field + unknown sub -> Error.
        (
            "sub",
            "someid",
            "someuser",
            "foo@bar.com",
            None,
            "sub someid not found in backing auth system",
        ),
        # username binding field + unknown username -> Error.
        (
            "username",
            "someid",
            "someunknownuser",
            "foo@bar.com",
            None,
            "username someunknownuser not found in backing auth system",
        ),
        # email binding field + unknown email address -> Error.
        (
            "email",
            "someid",
            "someuser",
            "someemail@example.com",
            None,
            "email someemail@example.com not found in backing auth system",
        ),
        # No binding field + newly seen user -> New unlinked user.
        (None, "someid", "someuser", "foo@bar.com", None, None),
        # username binding field + valid username -> fully bound user.
        (
            "username",
            "someid",
            "someuser",
            "foo@bar.com",
            None,
            "username someuser not found in backing auth system",
        ),
        # sub binding field + valid sub -> fully bound user.
        (
            "sub",
            "someuser",
            "someusername",
            "foo@bar.com",
            None,
            "sub someuser not found in backing auth system",
        ),
        # email binding field + valid email -> fully bound user.
        (
            "email",
            "someid",
            "someuser",
            "foo@bar.com",
            None,
            "email foo@bar.com not found in backing auth system",
        ),
    ],
)
def test_new_account_via_oidc(
    binding_field,
    lid,
    lusername,
    lemail,
    additional_login_info,
    expected_error,
    app,
    oidc_login_service,
):
    existing_user_count = database.User.select().count()

    config = {"GITHUB": {}}
    if binding_field is not None:
        config["GITHUB"]["LOGIN_BINDING_FIELD"] = binding_field

    external_auth = GithubOAuthService(config, "GITHUB")
    internal_auth = _get_users_handler("OIDC", oidc_login_service)

    result = _conduct_oauth_login(
        app.config,
        analytics,
        internal_auth,
        external_auth,
        lid,
        lusername,
        lemail,
        additional_login_info,
    )
    assert result.error_message == expected_error

    current_user_count = database.User.select().count()
    if expected_error is None:
        assert current_user_count == existing_user_count + 1
        assert result.user_obj is not None

        # Check the service bindings.
        external_login = model.user.lookup_federated_login(
            result.user_obj, external_auth.service_id()
        )
        assert external_login is not None

        internal_login = model.user.lookup_federated_login(
            result.user_obj, internal_auth.federated_service
        )
        if binding_field is not None:
            assert internal_login is not None
        else:
            assert internal_login is None
    else:
        # Ensure that no additional users were created.
        assert current_user_count == existing_user_count


def test_existing_account_in_oidc(app, oidc_login_service):
    # Add an existing federated user bound to the OIDC account associated with `someuser`.
    bound_user = model.user.create_federated_user(
        "someuser", "foo@bar.com", oidc_login_service.service_id(), "someuser", False
    )
    existing_user_count = database.User.select().count()

    # Conduct OAuth login with the same lid and bound field.
    result = _conduct_oauth_login(
        app.config,
        analytics,
        UserAuthentication,
        oidc_login_service,
        "someuser",
        bound_user.username,
        bound_user.email,
    )
    assert result.error_message is None

    # Ensure that the same user was returned, and that it is now bound to the Github account
    # as well.
    assert result.user_obj.id == bound_user.id

    # Ensure that no additional users were created.
    current_user_count = database.User.select().count()
    assert current_user_count == existing_user_count

    # Check the service bindings.
    external_login = model.user.lookup_federated_login(
        result.user_obj, oidc_login_service.service_id()
    )
    assert external_login is not None


def _auth(state, auth_type, services):
    ua = UserAuthentication()
    ua.state = state
    ua.app = SimpleNamespace(config={"AUTHENTICATION_TYPE": auth_type})
    ua.oauth_login = SimpleNamespace(services=services)
    return ua


def _team_sync_oidc_service(key="TEST_LOGIN_CONFIG", **overrides):
    config = {
        "CLIENT_ID": "foo",
        "CLIENT_SECRET": "bar",
        "SERVICE_NAME": "test service",
        "OIDC_SERVER": "http://fakeoidc",
        "PREFERRED_GROUP_CLAIM_NAME": "groups",
        "DEBUGGING": True,
    }

    config.update(overrides)
    return OIDCLoginService({key: config}, key)


def _oidc_synced_team(teamname, group_name):
    org = model.organization.get_organization("buynlarge")
    synced_team = model.team.create_team(teamname, org, "member")
    model.team.set_team_syncing(synced_team, "oidc", {"group_name": group_name})
    return synced_team


def _team_member_names(team):
    return [m.username for m in model.organization.get_organization_team_members(team.id)]


def _oidc_login(
    app, auth_system, login_service, lid, username, groups, auth_type="Database", team_syncing=True
):
    # app fixture doesn't have FEATURE_TEAM_SYNCING so we need to turn it on explicitly
    config = dict(app.config, FEATURE_TEAM_SYNCING=team_syncing, AUTHENTICATION_TYPE=auth_type)
    with patch("features.TEAM_SYNCING", team_syncing):
        return _conduct_oauth_login(
            config,
            analytics,
            auth_system,
            login_service,
            lid,
            username,
            f"{username}@example.com",
            additional_login_info={} if groups is None else {"groups": groups},
        )


def test_oidc_login_syncs_teams_under_database_auth(app):
    """
    Regression test: OIDC login with group claim under AUTHENTICATION_TYPE: Database
    used to crash with a TypeError (DatabaseUsers has no sync_user_groups). This should no
    longer happen, teams should be properly synced to their bound OIDC groups and login should
    succeed.
    """
    oidc = _team_sync_oidc_service()
    auth_system = _auth(DatabaseUsers(), "Database", [oidc])

    # get org info and create team sync
    quay_devs = _oidc_synced_team("quay_devs", "oidcsynced")
    assert quay_devs is not None

    # call login, must not raise an exception
    result = _oidc_login(
        app, auth_system, oidc, "oidc-sub-1", "oidcuser", ["oidcsynced"], "Database", True
    )

    assert result.error_message is None
    assert result.user_obj.username in _team_member_names(quay_devs)


def test_oidc_login_removes_user_from_team_when_group_missing(app):
    """
    Verifies that the user is removed from a synced team if the user object is missing the OIDC
    group identifier.
    """
    oidc = _team_sync_oidc_service()
    auth_system = _auth(DatabaseUsers(), "Database", [oidc])
    synced_team = _oidc_synced_team("oidcsynced", "quay-devs")

    # create a federated user in the database and add it to the team
    user = model.user.create_federated_user(
        "oidcuser", "oidcuser@example.com", oidc.service_id(), "oidc-sub-1", False
    )
    model.team.add_user_to_team(user, synced_team)
    assert "oidcuser" in _team_member_names(synced_team)

    # conduct login
    result = _oidc_login(
        app,
        auth_system,
        oidc,
        "oidc-sub-1",
        "oidcuser",
        ["some-other-group"],
    )

    assert result.error_message is None
    assert result.user_obj.id == user.id
    assert "oidcuser" not in _team_member_names(synced_team)


def test_oidc_login_does_not_remove_user_from_team_when_group_claim_is_missing(app):
    """
    Verifies that users are not removed from teams if the group claim is not present in the
    token.
    """
    oidc = _team_sync_oidc_service()
    auth_system = _auth(DatabaseUsers(), "Database", [oidc])
    synced_team = _oidc_synced_team("oidcsynced", "quay-devs")

    # create a federated user in the database and add it to the team
    user = model.user.create_federated_user(
        "oidcuser", "oidcuser@example.com", oidc.service_id(), "oidc-sub-1", False
    )
    model.team.add_user_to_team(user, synced_team)
    assert "oidcuser" in _team_member_names(synced_team)

    # conduct login
    result = _oidc_login(
        app,
        auth_system,
        oidc,
        "oidc-sub-1",
        "oidcuser",
        None,
    )

    assert result.error_message is None
    assert result.user_obj.id == user.id
    assert "oidcuser" in _team_member_names(synced_team)


def test_oidc_login_via_other_provider_does_not_change_team(app):
    """
    Verifies that if a user is logged via another provider, team membership remains the same.

    add in subsequent PR: enable OIDC team syncing against any OIDC provider (would probably require
    a database schema change because we would need to verify the team source, which we don't do today)
    """
    # set up two separate OIDC providers
    team_sync_oidc = _team_sync_oidc_service()
    other_oidc = _team_sync_oidc_service(
        key="DIFFERENT_PROVIDER_LOGIN_CONFIG",
        SERVICE_NAME="Other IDP",
    )
    auth_system = _auth(DatabaseUsers(), "Database", [team_sync_oidc, other_oidc])
    synced_team = _oidc_synced_team("oidcsynced", "quay-devs")

    # create federated user and add it to the team
    user = model.user.create_federated_user(
        "oidcuser", "oidcuser@example.com", other_oidc.service_id(), "other-sub-1", False
    )
    model.team.add_user_to_team(user, synced_team)

    # conduct login
    result = _oidc_login(
        app,
        auth_system,
        other_oidc,
        "other-sub-1",
        "oidcuser",
        [],
    )

    assert result.error_message is None
    assert "oidcuser" in _team_member_names(synced_team)


def test_oidc_login_with_team_syncing_disabled_is_noop(app):
    """
    Verifies that if team syncing is turned off, no syncing is attempted even if groups claim is present.
    """
    oidc = _team_sync_oidc_service()
    auth_system = _auth(DatabaseUsers(), "Database", [oidc])
    synced_team = _oidc_synced_team("oidcsynced", "quay-devs")

    result = _oidc_login(
        app,
        auth_system,
        oidc,
        "oidc-sub-1",
        "oidcuser",
        ["quay-devs"],
        team_syncing=False,
    )

    assert result.error_message is None
    assert "oidcuser" not in _team_member_names(synced_team)


def test_oidc_login_under_ldap_auth_does_not_sync_oidc_group(app):
    """
    Verifies that OIDC syncing does not work if auth provider is LDAP.

    add in subsequent PR: enable OIDC team syncing with LDAP as well (would probably require
    a database schema change because we would need to verify the team source, which we don't do today)
    """
    oidc = _team_sync_oidc_service()
    synced_team = _oidc_synced_team("oidcsynced", "quay-devs")

    with mock_ldap() as ldap:
        auth_system = _auth(ldap, "LDAP", [oidc])
        result = _oidc_login(
            app, auth_system, oidc, "oidc-sub-1", "oidcuser", ["quay-devs"], auth_type="LDAP"
        )

    assert result.error_message is None
    assert "oidcuser" not in _team_member_names(synced_team)


def test_oidc_login_uder_database_auth_does_not_sync_superusers(app):
    """
    Verifies that super user syncing does not work when auth system is set to
    DATABASE.
    """
    oidc = _team_sync_oidc_service(SUPERUSER_GROUP="quay-admins")
    auth_system = _auth(DatabaseUsers(), "Database", [oidc])

    result = _oidc_login(app, auth_system, oidc, "oidc-sub-1", "oidcuser", ["quay-admins"])

    assert result.error_message is None
    assert not usermanager.is_superuser("oidcuser")
