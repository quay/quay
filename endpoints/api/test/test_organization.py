import pytest
from httmock import HTTMock, response, urlmatch
from mock import patch

from app import app as realapp
from data import model
from endpoints.api import api
from endpoints.api.organization import (
    Organization,
    OrganizationCollaboratorList,
    OrganizationList,
    OrganizationProxyCacheConfig,
    ProxyCacheConfigValidation,
)
from endpoints.api.test.shared import conduct_api_call
from endpoints.test.shared import client_with_identity, toggle_feature
from features import FeatureNameValue
from test.fixtures import *


@pytest.mark.parametrize(
    "expiration, expected_code",
    [
        (0, 200),
        (100, 400),
        (100000000000000000000, 400),
    ],
)
def test_change_tag_expiration(expiration, expected_code, app):
    with client_with_identity("devtable", app) as cl:
        conduct_api_call(
            cl,
            Organization,
            "PUT",
            {"orgname": "buynlarge"},
            body={"tag_expiration_s": expiration},
            expected_code=expected_code,
        )


def test_get_organization_collaborators(app):
    params = {"orgname": "buynlarge"}

    with client_with_identity("devtable", app) as cl:
        resp = conduct_api_call(cl, OrganizationCollaboratorList, "GET", params)

    collaborator_names = [c["name"] for c in resp.json["collaborators"]]
    assert "outsideorg" in collaborator_names
    assert "devtable" not in collaborator_names
    assert "reader" not in collaborator_names

    for collaborator in resp.json["collaborators"]:
        if collaborator["name"] == "outsideorg":
            assert "orgrepo" in collaborator["repositories"]
            assert "anotherorgrepo" not in collaborator["repositories"]


def test_create_org_as_superuser_with_restricted_users_set(app):
    body = {
        "name": "buyandlarge",
        "email": "some@email.com",
    }

    # check if super users can create organizations regardles of restricted users set
    with patch("features.RESTRICTED_USERS", FeatureNameValue("RESTRICTED_USERS", True)):
        with client_with_identity("devtable", app) as cl:
            resp = conduct_api_call(
                cl, OrganizationList, "POST", None, body=body, expected_code=201
            )

    body = {
        "name": "buyandlargetimes2",
        "email": "some1@email.com",
    }

    # check if users who are not super users can create organizations when restricted users is set
    with patch("features.RESTRICTED_USERS", FeatureNameValue("RESTRICTED_USERS", True)):
        with patch("endpoints.api.organization.usermanager.is_superuser", return_value=False):
            with client_with_identity("devtable", app) as cl:
                conduct_api_call(cl, OrganizationList, "POST", None, body=body, expected_code=403)


def test_create_org_as_ldap_superuser_with_restricted_users_set(app):
    """
    Test that LDAP-detected superusers can create organizations
    even when not in the config SUPER_USERS list.
    """
    body = {
        "name": "ldapsuperuserorg",
        "email": "ldap@email.com",
    }

    # Remove user from config SUPER_USERS to simulate LDAP-only superuser
    superuser_list = realapp.config.get("SUPER_USERS")
    realapp.config["SUPER_USERS"] = []

    with patch("features.RESTRICTED_USERS", FeatureNameValue("RESTRICTED_USERS", True)):
        # Mock usermanager.is_superuser to return True (simulating LDAP detection)
        with patch("endpoints.api.organization.usermanager.is_superuser", return_value=True):
            with client_with_identity("devtable", app) as cl:
                conduct_api_call(cl, OrganizationList, "POST", None, body=body, expected_code=201)

    # Restore superuser list
    realapp.config["SUPER_USERS"] = superuser_list


@pytest.fixture()
def _mock_dns_for_ssrf_validation():
    with patch("util.security.ssrf._getaddrinfo") as mock_dns:
        mock_dns.return_value = [(2, 1, 6, "", ("93.184.216.34", 0))]
        yield mock_dns


@pytest.mark.usefixtures("_mock_dns_for_ssrf_validation")
class TestProxyCacheSSRFProtection:
    """Tests for SSRF protection in proxy cache configuration endpoints (CVE-2026-32591)."""

    def _cleanup_proxy_cache_config(self, orgname):
        try:
            model.proxy_cache.delete_proxy_cache_config(orgname)
        except Exception:
            pass

    def test_create_with_private_ip_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "10.0.0.1"}
                resp = conduct_api_call(cl, OrganizationProxyCacheConfig, "POST", params, body, 400)
                assert "not allowed" in resp.json.get("error_message", "")

    def test_create_with_loopback_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "127.0.0.1"}
                resp = conduct_api_call(cl, OrganizationProxyCacheConfig, "POST", params, body, 400)
                assert "not allowed" in resp.json.get("error_message", "")

    def test_create_with_aws_metadata_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "169.254.169.254"}
                resp = conduct_api_call(cl, OrganizationProxyCacheConfig, "POST", params, body, 400)
                assert "not allowed" in resp.json.get("error_message", "")

    def test_create_with_kubernetes_hostname_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "kubernetes.default.svc"}
                resp = conduct_api_call(cl, OrganizationProxyCacheConfig, "POST", params, body, 400)
                assert "not allowed" in resp.json.get("error_message", "")

    def test_create_with_gcp_metadata_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "metadata.google.internal"}
                resp = conduct_api_call(cl, OrganizationProxyCacheConfig, "POST", params, body, 400)
                assert "not allowed" in resp.json.get("error_message", "")

    def test_create_with_valid_registry_succeeds(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "docker.io"}
                conduct_api_call(cl, OrganizationProxyCacheConfig, "POST", params, body, 201)

        self._cleanup_proxy_cache_config("buynlarge")

    def test_validate_with_private_ip_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "10.0.0.1"}
                resp = conduct_api_call(cl, ProxyCacheConfigValidation, "POST", params, body, 400)
                assert "not allowed" in resp.json.get("error_message", "")

    def test_validate_with_aws_metadata_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "169.254.169.254"}
                resp = conduct_api_call(cl, ProxyCacheConfigValidation, "POST", params, body, 400)
                assert "not allowed" in resp.json.get("error_message", "")

    def test_validate_with_localhost_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "localhost"}
                resp = conduct_api_call(cl, ProxyCacheConfigValidation, "POST", params, body, 400)
                assert "not allowed" in resp.json.get("error_message", "")

    def test_create_with_upstream_namespace_and_private_ip_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with client_with_identity("devtable", app) as cl:
                params = {"orgname": "buynlarge"}
                body = {"upstream_registry": "10.0.0.1/myorg"}
                resp = conduct_api_call(cl, OrganizationProxyCacheConfig, "POST", params, body, 400)
                assert "not allowed" in resp.json.get("error_message", "")

    def test_validate_with_malicious_realm_rejected(self, app):
        """upstream_registry itself (docker.io) is fine; the upstream's WWW-Authenticate realm
        is attacker-controlled and must be rejected - without ever contacting it - the same
        way a malicious upstream_registry host would be."""
        self._cleanup_proxy_cache_config("buynlarge")

        malicious_realm_header = (
            'Bearer realm="http://169.254.169.254/evil-token",service="registry.docker.io"'
        )

        @urlmatch(netloc=r"registry-1\.docker\.io")
        def docker_v2_probe_malicious_realm(url, request):
            if url.path in ("/v2", "/v2/"):
                headers = {"www-authenticate": malicious_realm_header}
                content = {
                    "errors": [{"code": "UNAUTHORIZED", "message": "authentication required"}]
                }
                return response(401, content, headers, request=request)
            return response(404, {"errors": [{"message": "not mocked"}]}, request=request)

        @urlmatch(netloc=r"169\.254\.169\.254")
        def fail_if_realm_contacted(url, request):
            raise AssertionError("malicious realm must never be contacted")

        with toggle_feature("PROXY_CACHE", True):
            with patch(
                "util.security.ssrf._getaddrinfo",
                return_value=[(2, 1, 6, "", ("93.184.216.34", 0))],
            ):
                with HTTMock(fail_if_realm_contacted, docker_v2_probe_malicious_realm):
                    with client_with_identity("devtable", app) as cl:
                        params = {"orgname": "buynlarge"}
                        body = {"upstream_registry": "docker.io"}
                        resp = conduct_api_call(
                            cl, ProxyCacheConfigValidation, "POST", params, body, 400
                        )
                        assert resp.json.get("error_message")

        self._cleanup_proxy_cache_config("buynlarge")
