from test.fixtures import *

from auth.auth_context_type import ValidatedAuthContext
from auth.credential_consts import OAUTH_TOKEN_USERNAME
from auth.signedgrant import validate_signed_grant
from auth.validateresult import AuthKind
from data import model
from data.model import api_token
from endpoints.test.shared import gen_basic_auth, toggle_feature


def _mint_v1_grant(client, authorization, repository="public/publicrepo"):
    response = client.get(
        f"/v1/repositories/{repository}/images",
        headers={
            "Authorization": authorization,
            "X-Docker-Token": "true",
        },
    )
    assert response.status_code == 200

    signed_grant = response.headers["X-Docker-Token"]
    result = validate_signed_grant("token " + signed_grant)
    assert result.kind == AuthKind.signed_grant
    assert result.auth_valid
    return signed_grant, result.context.signed_data


def _create_oauth_credential(scope):
    user = model.user.get_user("devtable")
    application = model.oauth.list_applications_for_org(model.user.get_user_or_org("buynlarge"))[0]
    _, token_code = model.oauth.create_user_access_token(user, application.client_id, scope)
    return gen_basic_auth(OAUTH_TOKEN_USERNAME, token_code)


def test_scoped_oauth_grant_does_not_include_user_context(app):
    authorization = _create_oauth_credential("user:read")

    with app.test_client() as client:
        signed_grant, signed_data = _mint_v1_grant(client, authorization)

        assert signed_data["user_context"] is None

        private_tags = client.get(
            "/v1/repositories/devtable/simple/tags",
            headers={"Authorization": "token " + signed_grant},
        )
        assert private_tags.status_code == 403

        password_update = client.put(
            "/v1/users/devtable/",
            headers={"Authorization": "token " + signed_grant},
            json={"password": "QUAY_FIXTURE_ONLY-new-password"},
        )
        assert password_update.status_code == 403


def test_scoped_oauth_grant_is_limited_to_its_repository(app):
    authorization = _create_oauth_credential("repo:read")

    with app.test_client() as client:
        signed_grant, signed_data = _mint_v1_grant(
            client, authorization, repository="devtable/simple"
        )
        grant_authorization = {"Authorization": "token " + signed_grant}

        assert signed_data["user_context"] is None
        assert client.get(
            "/v1/repositories/devtable/simple/tags", headers=grant_authorization
        ).status_code == 200
        assert client.get(
            "/v1/repositories/devtable/history/tags", headers=grant_authorization
        ).status_code == 403


def test_scoped_robot_grant_does_not_include_user_context(app):
    creator = model.user.get_user("devtable")
    robot, _ = model.user.create_robot("scoped-v1", creator)
    model.permission.set_user_repo_permission(robot.username, "devtable", "simple", "read")
    _, token = api_token.create_token_under_limit(
        robot, creator, "repo:read", 3600, "V1 test token"
    )

    with app.test_client() as client:
        signed_grant, signed_data = _mint_v1_grant(
            client,
            gen_basic_auth(robot.username, token),
            repository="devtable/simple",
        )

        assert signed_data["user_context"] is None
        assert client.get(
            "/v1/repositories/devtable/simple/tags",
            headers={"Authorization": "token " + signed_grant},
        ).status_code == 200


def test_unscoped_grant_uses_user_uuid(app):
    user = model.user.get_user("devtable")

    with app.test_client() as client:
        _, signed_data = _mint_v1_grant(client, gen_basic_auth("devtable", "password"))

    assert signed_data["user_context"] == user.uuid
    assert ValidatedAuthContext(signed_data=signed_data).authed_user == user


def test_unscoped_grant_can_update_its_own_password(app):
    original_uuid = model.user.get_user("devtable").uuid

    with app.test_client() as client:
        signed_grant, _ = _mint_v1_grant(client, gen_basic_auth("devtable", "password"))
        response = client.put(
            "/v1/users/devtable/",
            headers={"Authorization": "token " + signed_grant},
            json={"password": "QUAY_FIXTURE_ONLY-new-password"},
        )

    assert response.status_code == 200
    assert model.user.get_user("devtable").uuid != original_uuid


def test_legacy_username_user_context_does_not_resolve(app):
    context = ValidatedAuthContext(
        signed_data={
            "grants": [],
            "user_context": "devtable",
        }
    )

    assert context.authed_user is None


def test_scoped_oauth_cannot_update_password_directly(app):
    authorization = _create_oauth_credential("user:admin")

    with app.test_client() as client:
        response = client.put(
            "/v1/users/devtable/",
            headers={"Authorization": authorization},
            json={"password": "QUAY_FIXTURE_ONLY-new-password"},
        )

    assert response.status_code == 403


def test_restricted_v1_push_blocks_password_update(app):
    with toggle_feature("RESTRICTED_V1_PUSH", True), app.test_client() as client:
        response = client.put(
            "/v1/users/devtable/",
            headers={"Authorization": gen_basic_auth("devtable", "password")},
            json={"password": "QUAY_FIXTURE_ONLY-new-password"},
        )

    assert response.status_code == 405
