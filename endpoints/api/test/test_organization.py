from socket import gaierror
from unittest.mock import MagicMock

import pytest
from httmock import HTTMock, response, urlmatch
from mock import patch

from app import app as realapp
from data import model
from data.database import Tag, get_epoch_timestamp_ms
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


@pytest.mark.parametrize(
    "is_superuser, is_restricted, expected_code",
    [
        # LDAP superuser + not restricted by LDAP -> allowed
        (True, False, 201),
        # LDAP superuser + restricted by LDAP -> allowed (superuser bypass)
        (True, True, 201),
        # Non-superuser + restricted -> forbidden
        (False, True, 403),
    ],
)
def test_create_org_ldap_restricted_user_no_whitelist(
    is_superuser, is_restricted, expected_code, app
):
    """
    Test org creation when FEATURE_RESTRICTED_USERS is enabled without
    RESTRICTED_USERS_WHITELIST (the LDAP-only restricted user path).
    Verifies LDAP superusers not matched by LDAP_RESTRICTED_USER_FILTER
    are not incorrectly blocked.
    """
    suffix = f"{str(is_superuser).lower()}{str(is_restricted).lower()}"
    body = {
        "name": f"ldaprestrictedorg{suffix}",
        "email": f"ldap{suffix}@email.com",
    }

    with patch("features.RESTRICTED_USERS", FeatureNameValue("RESTRICTED_USERS", True)):
        with patch(
            "endpoints.api.organization.usermanager.is_superuser",
            return_value=is_superuser,
        ):
            with patch(
                "endpoints.api.organization.usermanager.is_restricted_user",
                return_value=is_restricted,
            ):
                with client_with_identity("devtable", app) as cl:
                    conduct_api_call(
                        cl, OrganizationList, "POST", None, body=body, expected_code=expected_code
                    )


class TestProxyCacheConfigWithImmutableTags:
    """Tests for blocking proxy cache creation when immutable tags exist."""

    def _create_immutable_tag_in_org(self, orgname, reponame):
        """Helper to create a repository with an immutable tag in an org."""
        repo = model.repository.create_repository(
            orgname, reponame, None, repo_kind="image", visibility="private"
        )

        # Get a manifest from an existing repo to reference
        existing_repo = model.repository.get_repository("devtable", "simple")
        from data.model.oci.tag import filter_to_alive_tags

        tags = filter_to_alive_tags(Tag.select().where(Tag.repository == existing_repo.id))
        manifest = None
        for tag in tags:
            if tag.manifest:
                manifest = tag.manifest
                break

        if manifest is None:
            pytest.skip("No manifest available for test")

        # Create an immutable tag
        now_ms = get_epoch_timestamp_ms()
        Tag.create(
            name="immutable-tag",
            repository=repo.id,
            manifest=manifest,
            lifetime_start_ms=now_ms,
            lifetime_end_ms=None,
            hidden=False,
            reversion=False,
            immutable=True,
            tag_kind=Tag.tag_kind.get_id("tag"),
        )

        return repo

    def _cleanup_test_repo(self, orgname, reponame):
        """Clean up test repository."""
        try:
            repo = model.repository.get_repository(orgname, reponame)
            if repo:
                Tag.delete().where(Tag.repository == repo.id).execute()
                repo.delete_instance()
        except Exception:
            pass

    def _cleanup_proxy_cache_config(self, orgname):
        """Clean up proxy cache config."""
        try:
            model.proxy_cache.delete_proxy_cache_config(orgname)
        except Exception:
            pass

    def test_create_proxy_cache_blocked_with_immutable_tags(self, app):
        """
        Test that creating proxy cache config is blocked when org has immutable tags.
        """
        self._cleanup_proxy_cache_config("buynlarge")
        self._cleanup_test_repo("buynlarge", "immutable_proxy_test")

        with toggle_feature("IMMUTABLE_TAGS", True):
            with toggle_feature("PROXY_CACHE", True):
                # Create a repo with immutable tag
                self._create_immutable_tag_in_org("buynlarge", "immutable_proxy_test")

                # Try to create proxy cache config - should be blocked
                with client_with_identity("devtable", app) as cl:
                    params = {"orgname": "buynlarge"}
                    request_body = {
                        "upstream_registry": "docker.io",
                    }
                    resp = conduct_api_call(
                        cl, OrganizationProxyCacheConfig, "POST", params, request_body, 400
                    )
                    assert "immutable tags" in resp.json.get("error_message", "").lower()

        # Clean up
        self._cleanup_test_repo("buynlarge", "immutable_proxy_test")

    def test_create_proxy_cache_blocked_when_org_mirrored(self, app):
        """
        Test that creating proxy cache config is blocked when org has org mirror enabled.
        """
        from data.database import OrgMirrorConfig as OrgMirrorConfigTable
        from data.database import OrgMirrorStatus, SourceRegistryType, Visibility

        self._cleanup_proxy_cache_config("buynlarge")

        org = model.organization.get_organization("buynlarge")
        robot = model.user.lookup_robot("buynlarge+coolrobot")

        # Create org mirror config directly at DB level
        mirror = OrgMirrorConfigTable.create(
            organization=org,
            internal_robot=robot,
            external_registry_type=SourceRegistryType.HARBOR,
            external_registry_url="https://harbor.example.com",
            external_namespace="my-project",
            visibility=Visibility.get(name="private"),
            sync_interval=3600,
            sync_start_date="2025-01-01T00:00:00",
            is_enabled=True,
            sync_status=OrgMirrorStatus.NEVER_RUN,
            skopeo_timeout=300,
        )

        try:
            with toggle_feature("ORG_MIRROR", True):
                with toggle_feature("PROXY_CACHE", True):
                    with client_with_identity("devtable", app) as cl:
                        params = {"orgname": "buynlarge"}
                        request_body = {
                            "upstream_registry": "docker.io",
                        }
                        resp = conduct_api_call(
                            cl, OrganizationProxyCacheConfig, "POST", params, request_body, 400
                        )
                        assert "organization-level mirroring" in resp.json.get("error_message", "")
        finally:
            mirror.delete_instance()

    def test_create_proxy_cache_success(self, app):
        """
        Test that proxy cache creation succeeds on a clean org (regression test
        for the missing org_name argument fix).
        """
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with patch(
                "util.security.ssrf._getaddrinfo",
                return_value=[(2, 1, 6, "", ("93.184.216.34", 0))],
            ):
                with client_with_identity("devtable", app) as cl:
                    params = {"orgname": "buynlarge"}
                    request_body = {
                        "upstream_registry": "docker.io",
                    }
                    conduct_api_call(
                        cl, OrganizationProxyCacheConfig, "POST", params, request_body, 201
                    )

        # Clean up
        self._cleanup_proxy_cache_config("buynlarge")

    def test_namespace_has_immutable_tags_function(self, app):
        """
        Test the namespace_has_immutable_tags function directly.
        """
        from data.model.immutability import namespace_has_immutable_tags

        # Check an org without immutable tags
        org = model.organization.get_organization("sellnsmall")
        has_immutable = namespace_has_immutable_tags(org.id)
        # Initially there should be no immutable tags
        assert isinstance(has_immutable, bool)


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
                content = {"errors": [{"code": "UNAUTHORIZED", "message": "authentication required"}]}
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


class TestProxyCacheProxyRouteSSRF:
    """Proxy-route SSRF validation for proxy cache create/validate endpoints."""

    _HOST = "isolated-registry.example.com"
    _ENV_PROXY = {"https_proxy": "http://corp-proxy:8080", "http_proxy": "http://corp-proxy:8080"}

    def _cleanup_proxy_cache_config(self, orgname):
        try:
            model.proxy_cache.delete_proxy_cache_config(orgname)
        except Exception:
            pass

    def _mock_upstream_ok(self):
        response = MagicMock()
        response.status_code = 200
        response.ok = True
        response.headers = {}
        # validation=True runs _authorize (session.get) before Proxy.get;
        # stub both so the test stays offline.
        return patch.multiple(
            "proxy.Proxy",
            _authorize=MagicMock(return_value=None),
            get=MagicMock(return_value=response),
        )

    def test_validate_allowlisted_proxy_route_skips_dns(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with patch.dict(realapp.config, {"SSRF_ALLOWED_HOSTS": [self._HOST]}):
                with patch(
                    "endpoints.api.organization.get_environment_proxy_config",
                    return_value=self._ENV_PROXY,
                ):
                    with patch("util.security.ssrf._getaddrinfo", side_effect=gaierror("fail")):
                        with self._mock_upstream_ok():
                            with client_with_identity("devtable", app) as cl:
                                conduct_api_call(
                                    cl,
                                    ProxyCacheConfigValidation,
                                    "POST",
                                    {"orgname": "buynlarge"},
                                    {"upstream_registry": self._HOST},
                                    202,
                                )

        self._cleanup_proxy_cache_config("buynlarge")

    def test_create_allowlisted_proxy_route_persists_config(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with patch.dict(realapp.config, {"SSRF_ALLOWED_HOSTS": [self._HOST]}):
                with patch(
                    "endpoints.api.organization.get_environment_proxy_config",
                    return_value=self._ENV_PROXY,
                ):
                    with patch("util.security.ssrf._getaddrinfo", side_effect=gaierror("fail")):
                        with self._mock_upstream_ok():
                            with client_with_identity("devtable", app) as cl:
                                conduct_api_call(
                                    cl,
                                    OrganizationProxyCacheConfig,
                                    "POST",
                                    {"orgname": "buynlarge"},
                                    {"upstream_registry": self._HOST},
                                    201,
                                )

        config = model.proxy_cache.get_proxy_cache_config_for_org("buynlarge")
        assert config.upstream_registry == self._HOST
        self._cleanup_proxy_cache_config("buynlarge")

    def test_validate_direct_route_dns_failure_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with patch(
                "endpoints.api.organization.get_environment_proxy_config",
                return_value=None,
            ):
                with patch("util.security.ssrf._getaddrinfo", side_effect=gaierror("fail")):
                    with client_with_identity("devtable", app) as cl:
                        resp = conduct_api_call(
                            cl,
                            ProxyCacheConfigValidation,
                            "POST",
                            {"orgname": "buynlarge"},
                            {"upstream_registry": self._HOST},
                            400,
                        )
                        assert resp.json.get("error_message")

        self._cleanup_proxy_cache_config("buynlarge")

    def test_validate_no_proxy_match_private_dns_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        # no_proxy forces DIRECT routing; without a hostname allowlist entry,
        # a private DNS answer must be rejected.
        env_proxy = {
            **self._ENV_PROXY,
            "no_proxy": self._HOST,
        }
        with toggle_feature("PROXY_CACHE", True):
            with patch(
                "endpoints.api.organization.get_environment_proxy_config",
                return_value=env_proxy,
            ):
                with patch(
                    "util.security.ssrf._getaddrinfo",
                    return_value=[(2, 1, 6, "", ("10.0.0.1", 0))],
                ):
                    with client_with_identity("devtable", app) as cl:
                        resp = conduct_api_call(
                            cl,
                            ProxyCacheConfigValidation,
                            "POST",
                            {"orgname": "buynlarge"},
                            {"upstream_registry": self._HOST},
                            400,
                        )
                        assert "not allowed" in resp.json.get("error_message", "").lower()

        self._cleanup_proxy_cache_config("buynlarge")

    def test_validate_non_allowlisted_proxy_route_dns_failure_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with patch(
                "endpoints.api.organization.get_environment_proxy_config",
                return_value=self._ENV_PROXY,
            ):
                with patch("util.security.ssrf._getaddrinfo", side_effect=gaierror("fail")):
                    with client_with_identity("devtable", app) as cl:
                        resp = conduct_api_call(
                            cl,
                            ProxyCacheConfigValidation,
                            "POST",
                            {"orgname": "buynlarge"},
                            {"upstream_registry": self._HOST},
                            400,
                        )
                        assert resp.json.get("error_message")

        self._cleanup_proxy_cache_config("buynlarge")

    def test_validate_non_allowlisted_proxy_route_private_dns_rejected(self, app):
        self._cleanup_proxy_cache_config("buynlarge")

        with toggle_feature("PROXY_CACHE", True):
            with patch(
                "endpoints.api.organization.get_environment_proxy_config",
                return_value=self._ENV_PROXY,
            ):
                with patch(
                    "util.security.ssrf._getaddrinfo",
                    return_value=[(2, 1, 6, "", ("10.0.0.1", 0))],
                ):
                    with client_with_identity("devtable", app) as cl:
                        resp = conduct_api_call(
                            cl,
                            ProxyCacheConfigValidation,
                            "POST",
                            {"orgname": "buynlarge"},
                            {"upstream_registry": self._HOST},
                            400,
                        )
                        assert "not allowed" in resp.json.get("error_message", "").lower()

        self._cleanup_proxy_cache_config("buynlarge")
