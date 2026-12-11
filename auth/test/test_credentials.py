# -*- coding: utf-8 -*-

from unittest.mock import patch

import auth.credentials
from app import instance_keys
from auth.credential_consts import (
    ACCESS_TOKEN_USERNAME,
    APP_SPECIFIC_TOKEN_USERNAME,
    OAUTH_TOKEN_USERNAME,
)
from auth.credentials import CredentialKind, validate_credentials
from auth.validateresult import AuthKind, ValidateResult
from data import model
from data.database import RobotAccountToken
from data.model import api_token
from data.model import config as model_config
from data.model.user import generate_federated_robot_jwt_token
from test.fixtures import *
from util.security.registry_jwt import build_context_and_subject, generate_bearer_token


def test_valid_user(app):
    result, kind = validate_credentials("devtable", "password")
    assert kind == CredentialKind.user
    assert result == ValidateResult(AuthKind.credentials, user=model.user.get_user("devtable"))


def test_valid_robot(app):
    robot, password = model.user.create_robot("somerobot", model.user.get_user("devtable"))
    result, kind = validate_credentials(robot.username, password)
    assert kind == CredentialKind.robot
    assert result == ValidateResult(AuthKind.credentials, robot=robot)


def test_valid_robot_for_disabled_user(app):
    user = model.user.get_user("devtable")

    robot, password = model.user.create_robot("somerobot", user)

    user.enabled = False
    user.save()

    result, kind = validate_credentials(robot.username, password)
    assert kind == CredentialKind.robot

    err = "Robot %s owner %s is disabled" % (robot.username, user.username)
    assert result == ValidateResult(AuthKind.credentials, error_message=err)


def test_valid_robot_with_invalid_password(app):
    robot, _ = model.user.create_robot("somerobot", model.user.get_user("devtable"))
    result, kind = validate_credentials(robot.username, "wrongpassword")
    assert kind == CredentialKind.robot

    err = "Could not find robot with username: %s and supplied password." % robot.username
    assert result == ValidateResult(AuthKind.credentials, error_message=err)


def test_valid_robot_with_invalid_token(app):
    robot, password = model.user.create_robot("somerobot", model.user.get_user("devtable"))
    token = RobotAccountToken.get(robot_account=robot)
    token.delete_instance()

    result, kind = validate_credentials(robot.username, password)
    assert kind == CredentialKind.robot

    err = "Could not find robot with username: %s and supplied password." % robot.username
    assert result == ValidateResult(AuthKind.credentials, error_message=err)


def test_valid_token(app):
    access_token = model.token.create_delegate_token("devtable", "simple", "sometoken")
    result, kind = validate_credentials(ACCESS_TOKEN_USERNAME, access_token.get_code())
    assert kind == CredentialKind.token
    assert result == ValidateResult(AuthKind.credentials, token=access_token)


def test_oauthtoken_sso_jwt_uses_sso_validation(app, monkeypatch):
    token = "header.payload.signature"
    expected = ValidateResult(AuthKind.ssojwt)
    monkeypatch.setattr(auth.credentials, "is_jwt", lambda value: True)
    monkeypatch.setattr(auth.credentials, "validate_robot_api_jwt", lambda value: None)
    monkeypatch.setattr(auth.credentials, "validate_oauth_token", lambda value: expected)

    result, kind = validate_credentials(OAUTH_TOKEN_USERNAME, token)

    assert kind == CredentialKind.oauth_token
    assert result is expected


def test_valid_oauth(app):
    user = model.user.get_user("devtable")
    app = model.oauth.list_applications_for_org(model.user.get_user_or_org("buynlarge"))[0]
    oauth_token, code = model.oauth.create_user_access_token(user, app.client_id, "repo:read")
    result, kind = validate_credentials(OAUTH_TOKEN_USERNAME, code)
    assert kind == CredentialKind.oauth_token
    assert result == ValidateResult(AuthKind.oauth, oauthtoken=oauth_token)


def test_robot_api_token_authenticates_as_basic_robot_credential(app):
    creator = model.user.get_user("devtable")
    robot, _ = model.user.create_robot("api-token", creator)
    _, secret = api_token.create_token_under_limit(robot, creator, "repo:read", 3600, "CI token")

    result, kind = validate_credentials(robot.username, secret)

    assert kind == CredentialKind.robot
    assert result.context.robot == robot
    assert result.context.api_scopes == "repo:read"


def test_robot_api_token_cannot_be_presented_as_another_robot(app):
    creator = model.user.get_user("devtable")
    allowed_robot, _ = model.user.create_robot("policy-token", creator)
    other_robot, _ = model.user.create_robot("other-policy-token", creator)
    _, secret = api_token.create_token_under_limit(
        allowed_robot, creator, "repo:read", 3600, "Policy token"
    )

    with patch.dict(
        model_config.app_config,
        {"ROBOTS_DISALLOW": True, "ROBOTS_WHITELIST": [allowed_robot.username]},
    ):
        result, kind = validate_credentials(other_robot.username, secret)

    assert kind == CredentialKind.robot
    assert not result.auth_valid
    assert result.error_message == "API token subject does not match the supplied username"


def test_invalid_password(app):
    result, kind = validate_credentials("devtable", "somepassword")
    assert kind == CredentialKind.user
    assert result == ValidateResult(
        AuthKind.credentials, error_message="Invalid Username or Password"
    )


def test_valid_app_specific_token(app):
    user = model.user.get_user("devtable")
    app_specific_token = model.appspecifictoken.create_token(user, "some token")
    full_token = model.appspecifictoken.get_full_token_string(app_specific_token)
    result, kind = validate_credentials(APP_SPECIFIC_TOKEN_USERNAME, full_token)
    assert kind == CredentialKind.app_specific_token
    assert result == ValidateResult(AuthKind.credentials, appspecifictoken=app_specific_token)


def test_valid_app_specific_token_for_disabled_user(app):
    user = model.user.get_user("devtable")
    user.enabled = False
    user.save()

    app_specific_token = model.appspecifictoken.create_token(user, "some token")
    full_token = model.appspecifictoken.get_full_token_string(app_specific_token)
    result, kind = validate_credentials(APP_SPECIFIC_TOKEN_USERNAME, full_token)
    assert kind == CredentialKind.app_specific_token

    err = "This user has been disabled. Please contact your administrator."
    assert result == ValidateResult(AuthKind.credentials, error_message=err)


def test_invalid_app_specific_token(app):
    result, kind = validate_credentials(APP_SPECIFIC_TOKEN_USERNAME, "somecode")
    assert kind == CredentialKind.app_specific_token
    assert result == ValidateResult(AuthKind.credentials, error_message="Invalid token")


def test_invalid_app_specific_token_code(app):
    user = model.user.get_user("devtable")
    app_specific_token = model.appspecifictoken.create_token(user, "some token")
    full_token = app_specific_token.token_name + "something"
    result, kind = validate_credentials(APP_SPECIFIC_TOKEN_USERNAME, full_token)
    assert kind == CredentialKind.app_specific_token
    assert result == ValidateResult(AuthKind.credentials, error_message="Invalid token")


def test_unicode(app):
    result, kind = validate_credentials("someusername", "some₪code")
    assert kind == CredentialKind.user
    assert not result.auth_valid
    assert result == ValidateResult(
        AuthKind.credentials, error_message="Invalid Username or Password"
    )


def test_unicode_robot(app):
    robot, _ = model.user.create_robot("somerobot", model.user.get_user("devtable"))
    result, kind = validate_credentials(robot.username, "some₪code")

    assert kind == CredentialKind.robot
    assert not result.auth_valid

    msg = "Could not find robot with username: devtable+somerobot and supplied password."
    assert result == ValidateResult(AuthKind.credentials, error_message=msg)


def test_invalid_user(app):
    result, kind = validate_credentials("someinvaliduser", "password")
    assert kind == CredentialKind.user
    assert not result.authed_user
    assert not result.auth_valid


def test_invalid_user_password(app):
    result, kind = validate_credentials("devtable", "somepassword")
    assert kind == CredentialKind.user
    assert not result.authed_user
    assert not result.auth_valid


def test_invalid_robot(app):
    result, kind = validate_credentials("devtable+doesnotexist", "password")
    assert kind == CredentialKind.robot
    assert not result.authed_user
    assert not result.auth_valid


def test_invalid_robot_token(app):
    robot, _ = model.user.create_robot("somerobot", model.user.get_user("devtable"))
    result, kind = validate_credentials(robot.username, "invalidpassword")
    assert kind == CredentialKind.robot
    assert not result.authed_user
    assert not result.auth_valid


def test_invalid_unicode_robot(app):
    token = "“QUAY_FIXTURE_ONLY-4JPCOLIVMAY32Q3XGVPHC4CBF8SKII5FWNYMASOFDIVSXTC5I5NBU”"
    result, kind = validate_credentials("devtable+somerobot", token)
    assert kind == CredentialKind.robot
    assert not result.auth_valid
    msg = "Could not find robot with username: devtable+somerobot and supplied password."
    assert result == ValidateResult(AuthKind.credentials, error_message=msg)


def test_invalid_unicode_robot_2(app):
    user = model.user.get_user("devtable")
    robot, password = model.user.create_robot("somerobot", user)

    token = "“QUAY_FIXTURE_ONLY-4JPCOLIVMAY32Q3XGVPHC4CBF8SKII5FWNYMASOFDIVSXTC5I5NBU”"
    result, kind = validate_credentials("devtable+somerobot", token)
    assert kind == CredentialKind.robot
    assert not result.auth_valid
    msg = "Could not find robot with username: devtable+somerobot and supplied password."
    assert result == ValidateResult(AuthKind.credentials, error_message=msg)


def test_registry_jwt_rejected_as_robot_basic_credential(app):
    """CVE-2026-134651: /v2/auth registry JWT must not authenticate via basic robot password."""
    from auth.auth_context_type import ValidatedAuthContext

    robot, _ = model.user.create_robot("regcred", model.user.get_user("devtable"))
    context, subject = build_context_and_subject(ValidatedAuthContext(robot=robot))
    registry_jwt = generate_bearer_token(
        model_config.app_config["SERVER_HOSTNAME"],
        subject,
        context,
        [{"type": "repository", "name": "devtable/frontend", "actions": ["pull"]}],
        3600,
        instance_keys,
    )

    result, kind = validate_credentials(robot.username, registry_jwt)

    assert kind == CredentialKind.robot
    assert not result.auth_valid
    assert result.error_message == "Registry token cannot be used as robot password"


def test_registry_jwt_missing_robot_and_owner_still_returns_credential_error(app):
    """Audit login_failure must not raise when robot and owner namespace are gone."""
    ghost = "ghostowner+ghostbot"
    registry_jwt = generate_bearer_token(
        model_config.app_config["SERVER_HOSTNAME"],
        ghost,
        {"kind": "user", "user": ghost, "entity_kind": "robot"},
        [{"type": "repository", "name": "ghostowner/repo", "actions": ["pull"]}],
        3600,
        instance_keys,
    )

    result, kind = validate_credentials(ghost, registry_jwt)

    assert kind == CredentialKind.robot
    assert not result.auth_valid
    assert result.error_message == "Registry token cannot be used as robot password"


def test_federated_robot_jwt_still_validates_via_basic_credentials(app):
    """Federation JWTs with api_scopes keep working through validate_robot_api_jwt."""
    robot, _ = model.user.create_robot("fedcred", model.user.get_user("devtable"))
    binding = model.user.create_robot_federation_config(
        robot,
        [
            {
                "issuer": "https://issuer.example",
                "subject": robot.username,
                "api_scopes": "repo:read",
            }
        ],
    )[0]
    federation_jwt = generate_federated_robot_jwt_token(instance_keys, robot, "repo:read", binding)

    result, kind = validate_credentials(robot.username, federation_jwt)

    assert kind == CredentialKind.robot
    assert result.auth_valid
    assert result.context.robot == robot
    assert result.context.federation_binding == binding
