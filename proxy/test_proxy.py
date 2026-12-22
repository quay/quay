import json
import unittest
from datetime import datetime
from socket import gaierror
from unittest import mock

import pytest
from httmock import HTTMock, response, urlmatch

from app import app
from data.cache.impl import InMemoryDataModelCache
from data.database import ProxyCacheConfig, User
from data.encryption import FieldEncrypter
from data.fields import LazyEncryptedValue
from proxy import Proxy, UpstreamAuthError, UpstreamRegistryError, parse_www_auth
from util.security.ssrf import SSRFBlockedError

ANONYMOUS_TOKEN = "anonymous-token"
USER_TOKEN = "user-token"
TAG = "14"
TAG_404 = "666"
TAG_NO_DIGEST = "11"
DIGEST = "sha256:2e7d2c03a9507ae265ecf5b5356885a53393a2029d241394997265a1a25aefc6"
DIGEST_404 = "sha256:3e23e8160039594a33894f6564e1b1348bbd7a0088d42c4acb73eeaed59c009d"


class TestWWWAuthParser(unittest.TestCase):
    realm = "https://auth.docker.io/token"
    service = "registry.docker.io"

    def test_parse_scheme_bearer(self):
        scheme = "Bearer"
        header = f'{scheme} realm="{self.realm}",service="{self.service}"'
        parsed = parse_www_auth(header)
        self.assertEqual(parsed["scheme"], scheme)

    def test_parse_scheme_basic(self):
        scheme = "Basic"
        header = f'{scheme} realm="{self.realm}",service="{self.service}"'
        parsed = parse_www_auth(header)
        self.assertEqual(parsed["scheme"], scheme)

    def test_parse_realm(self):
        header = f'Bearer realm="{self.realm}",service="{self.service}"'
        parsed = parse_www_auth(header)
        self.assertEqual(parsed["realm"], self.realm)

    def test_parse_service(self):
        header = f'Bearer realm="{self.realm}",service="{self.service}"'
        parsed = parse_www_auth(header)
        self.assertEqual(parsed["service"], self.service)

    def test_parse_empty(self):
        parsed = parse_www_auth("")
        self.assertEqual(parsed, {})


WWW_AUTHENTICATE_BEARER = 'Bearer realm="https://auth.docker.io/token",service="registry.docker.io"'


def docker_registry_mock_401(url, request):
    headers = {"www-authenticate": WWW_AUTHENTICATE_BEARER}
    content = {
        "errors": [
            {
                "code": "UNAUTHORIZED",
                "message": "authentication required",
                "detail": None,
            }
        ]
    }
    return response(401, content, headers, request=request)


def docker_registry_mock_401_basic_auth(url, request):
    basic_auth = 'Basic realm="https://auth.docker.io/token",service="registry.docker.io"'
    headers = {
        "www-authenticate": basic_auth,
    }
    content = {
        "errors": [
            {
                "code": "UNAUTHORIZED",
                "message": "authentication required",
                "detail": None,
            }
        ]
    }
    return response(401, content, headers, request=request)


def docker_auth_mock(url, request):
    token = ANONYMOUS_TOKEN
    auth_header = request.headers.get("Authorization", None)
    if auth_header is not None:
        token = USER_TOKEN

    content = {
        "token": token,
        "access_token": "access-token",
        "expires_in": 300,
        "issued_at": str(datetime.utcnow().isoformat() + "Z"),
    }
    return response(200, content, request=request)


def docker_registry_manifest(url, request):
    content = {
        "schemaVersion": 2,
        "mediaType": "application/vnd.docker.distribution.manifest.v2+json",
        "config": {
            "mediaType": "application/vnd.docker.container.image.v1+json",
            "size": 10231,
            "digest": "sha256:07e2ee723e2d9c8c141137bf9de1037fd2494248e13da2805a95ad840f61dd6c",
        },
        "layers": [
            {
                "mediaType": "application/vnd.docker.image.rootfs.diff.tar.gzip",
                "size": 31357624,
                "digest": "sha256:a2abf6c4d29d43a4bf9fbb769f524d0fb36a2edab49819c1bf3e76f409f953ea",
            }
        ],
    }
    headers = {
        "docker-content-digest": DIGEST,
        "content-type": "application/vnd.docker.distribution.manifest.v2+json",
    }
    return response(200, content, headers, request=request)


def docker_registry_manifest_404(url, request):
    content = {
        "errors": [
            {
                "code": "MANIFEST_UNKNOWN",
                "message": "manifest unknown",
                "detail": f"unknown tag={TAG_404}",
            }
        ]
    }
    return response(404, content, request=request)


def docker_registry_manifest_no_digest(url, request):
    return response(200, "", request=request)


def docker_registry_blob(url, request):
    return response(200, request=request)


WWW_AUTHENTICATE_MALICIOUS_REALM = (
    'Bearer realm="http://169.254.169.254/evil-token",service="registry.docker.io"'
)


def docker_registry_mock_401_malicious_realm(url, request):
    headers = {"www-authenticate": WWW_AUTHENTICATE_MALICIOUS_REALM}
    content = {
        "errors": [
            {
                "code": "UNAUTHORIZED",
                "message": "authentication required",
                "detail": None,
            }
        ]
    }
    return response(401, content, headers, request=request)


@urlmatch(netloc=r"(.*\.)?docker\.io")
def docker_registry_malicious_realm_mock(url, request):
    if url.netloc == "registry-1.docker.io" and url.path in ("/v2", "/v2/"):
        return docker_registry_mock_401_malicious_realm(url, request)
    msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
    return response(404, {"errors": [{"message": msg}]}, request=request)


@urlmatch(netloc=r"169\.254\.169\.254")
def fail_if_realm_contacted(url, request):
    raise AssertionError(
        f"Credentials must not be sent to an attacker-controlled realm: {url.netloc}{url.path}"
    )


def docker_registry_mock_401_redirect_realm(url, request):
    headers = {"www-authenticate": WWW_AUTHENTICATE_BEARER}
    content = {
        "errors": [
            {
                "code": "UNAUTHORIZED",
                "message": "authentication required",
                "detail": None,
            }
        ]
    }
    return response(401, content, headers, request=request)


@urlmatch(netloc=r"(.*\.)?docker\.io")
def docker_registry_realm_redirects_to_metadata_mock(url, request):
    if url.netloc == "registry-1.docker.io" and url.path in ("/v2", "/v2/"):
        return docker_registry_mock_401_redirect_realm(url, request)
    if url.netloc == "auth.docker.io":
        # A real token endpoint would never normally redirect; simulate one that does
        # (e.g. a compromised/malicious auth host behind a CDN, or a 3xx injected on-path).
        headers = {"Location": "http://169.254.169.254/latest/meta-data/"}
        return response(302, "", headers, request=request)
    msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
    return response(404, {"errors": [{"message": msg}]}, request=request)


@urlmatch(netloc=r"169\.254\.169\.254")
def fail_if_redirect_target_contacted(url, request):
    raise AssertionError(f"Redirect target must never be contacted: {url.netloc}{url.path}")


def docker_registry_blob_404(url, request):
    content = {
        "errors": [
            {"code": "BLOB_UNKNOWN", "message": "blob unknown to registry", "detail": DIGEST_404}
        ]
    }
    return response(404, content, request=request)


@urlmatch(netloc=r"(.*\.)?docker\.io")
def docker_registry_mock(url, request):
    if url.netloc == "registry-1.docker.io":
        if url.path == "/v2" or url.path == "/v2/":
            return docker_registry_mock_401(url, request)

        elif url.path == f"/v2/library/postgres/manifests/{TAG}":
            return docker_registry_manifest(url, request)

        elif url.path == f"/v2/library/postgres/manifests/{TAG_404}":
            return docker_registry_manifest_404(url, request)

        elif url.path == f"/v2/library/postgres/manifests/{TAG_NO_DIGEST}":
            return docker_registry_manifest_no_digest(url, request)

        elif url.path == f"/v2/library/postgres/blobs/{DIGEST}":
            return docker_registry_blob(url, request)

        elif f"/v2/library/postgres/blobs/{DIGEST_404}" == url.path:
            return docker_registry_blob_404(url, request)

    elif url.netloc == "auth.docker.io":
        return docker_auth_mock(url, request)

    msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
    content = {"errors": [{"message": msg}]}
    return response(404, content, request=request)


class TestProxy(unittest.TestCase):
    def setUp(self):
        registry_url = "docker.io"

        self.config = ProxyCacheConfig(
            upstream_registry=registry_url,
            organization=User(username="cache-org", organization=True),
        )

        encrypter = FieldEncrypter(app.config.get("DATABASE_SECRET_KEY"))
        username_field = ProxyCacheConfig.upstream_registry_username
        password_field = ProxyCacheConfig.upstream_registry_password
        user = LazyEncryptedValue(
            encrypter.encrypt_value("user", field_max_length=username_field.max_length),
            username_field,
        )
        password = LazyEncryptedValue(
            encrypter.encrypt_value("pass", field_max_length=password_field.max_length),
            password_field,
        )

        self.auth_config = ProxyCacheConfig(
            upstream_registry=registry_url,
            upstream_registry_username=user,
            upstream_registry_password=password,
            organization=User(username="cache-org", organization=True),
        )

    def test_anonymous_auth_sets_session_token(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            proxy.manifest_exists(image_ref=TAG)

        self.assertEqual(proxy._session.headers.get("Authorization"), f"Bearer {ANONYMOUS_TOKEN}")

    def test_auth_with_user_creds_set_session_token(self):
        cache_config = app.config.get("DATA_MODEL_CACHE_CONFIG", {})
        cache = InMemoryDataModelCache(cache_config)
        with mock.patch("proxy.model_cache", cache):
            with HTTMock(docker_registry_mock):
                proxy = Proxy(self.auth_config, "library/postgres")
                proxy.manifest_exists(image_ref=TAG)

        self.assertEqual(proxy._session.headers.get("Authorization"), f"Bearer {USER_TOKEN}")

    def test_auth_with_user_creds_and_basic_auth(self):
        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_basic_auth_mock(url, request):
            if url.path == f"/v2/library/postgres/manifests/{TAG}":
                return docker_registry_manifest(url, request)
            return docker_registry_mock_401_basic_auth(url, request)

        cache_mock = mock.MagicMock()
        cache_mock.retrieve.return_value = None
        with mock.patch("proxy.model_cache", cache_mock):
            with HTTMock(docker_basic_auth_mock):
                proxy = Proxy(self.auth_config, "library/postgres")
                proxy.manifest_exists(image_ref=TAG)

        self.assertIn("Basic", proxy._session.headers.get("Authorization"))

    def test_auth_caches_session_token(self):
        cache_mock = mock.MagicMock()
        cache_mock.retrieve.return_value = None
        with mock.patch("proxy.model_cache", cache_mock):
            with HTTMock(docker_registry_mock):
                proxy = Proxy(self.auth_config, "library/postgres")
                proxy.manifest_exists(image_ref=TAG)

        expected_count = 2  # one to check, another to cache
        self.assertEqual(cache_mock.retrieve.call_count, expected_count)
        self.assertIn("Authorization", proxy._session.headers)

    def test_auth_uses_cached_token(self):
        cache_mock = mock.MagicMock()
        token = "this-token"
        cache_mock.retrieve.return_value = {
            "token": token,
            "issued_at": datetime.timestamp(datetime.utcnow()),
            "expires_in": 300,
        }
        with mock.patch("proxy.model_cache", cache_mock):
            with HTTMock(docker_registry_mock):
                proxy = Proxy(self.auth_config, "library/postgres")
                proxy.manifest_exists(image_ref=TAG)

        expected_count = 1  # value already cached
        self.assertEqual(cache_mock.retrieve.call_count, expected_count)
        self.assertIn(token, proxy._session.headers["Authorization"])

    def test_get_manifest(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            raw_manifest, _ = proxy.get_manifest(image_ref=TAG)

        manifest = json.loads(raw_manifest)
        self.assertEqual(list(manifest.keys()), ["schemaVersion", "mediaType", "config", "layers"])

    def test_get_manifest_404(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            with pytest.raises(UpstreamRegistryError) as excinfo:
                proxy.get_manifest(image_ref=TAG_404)
        self.assertIn("404", str(excinfo.value))

    def test_session_request_wrapper_retries_request_on_failed_auth(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")

        manifests_url = "https://registry-1.docker.io/v2/library/postgres/manifests/14"
        manifests_headers = {"Accept": "application/vnd.docker.distribution.manifest.v2+json"}

        class UpstreamMock:
            auth_calls = 0
            get_calls = 0

            def get_mock(self, *args, **kwargs):
                m = mock.MagicMock(status_code=200)
                if self.get_calls == 0:
                    m = mock.MagicMock(status_code=401)
                self.get_calls += 1
                return m

            def auth_mock(self, *args, **kwargs):
                self.auth_calls += 1
                return mock.MagicMock(status_code=200)

        upstream_mock = UpstreamMock()

        get_mock = upstream_mock.get_mock
        proxy._authorize = upstream_mock.auth_mock
        proxy._request(
            get_mock,
            manifests_url,
            headers=manifests_headers,
        )
        self.assertEqual(upstream_mock.get_calls, 2)
        # 2 auth calls: one from lazy _ensure_authorized, one from 401 retry
        self.assertEqual(upstream_mock.auth_calls, 2)

    def test_manifest_exists(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            digest = proxy.manifest_exists(image_ref=TAG)
        self.assertNotEqual(digest, "")
        self.assertNotEqual(digest, None)

    def test_manifest_exists_404(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            with pytest.raises(UpstreamRegistryError) as excinfo:
                proxy.manifest_exists(image_ref=TAG_404)

        self.assertIn("404", str(excinfo.value))

    def test_manifest_exists_without_digest_header(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            digest = proxy.manifest_exists(image_ref=TAG_NO_DIGEST)
        self.assertIsNone(digest, None)

    def test_get_blob(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            try:
                proxy.get_blob(digest=DIGEST)
            except UpstreamRegistryError as e:
                pytest.fail(f"unexpected UpstreamRegistryError {e}")

    def test_get_blob_404(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            with pytest.raises(UpstreamRegistryError) as excinfo:
                proxy.get_blob(digest=DIGEST_404)

        self.assertIn("404", str(excinfo.value))

    def test_blob_exists(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            resp = proxy.blob_exists(digest=DIGEST)

        self.assertEqual(resp["status"], 200)

    def test_blob_exists_404(self):
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")
            with pytest.raises(UpstreamRegistryError) as excinfo:
                proxy.blob_exists(digest=DIGEST_404)
        self.assertIn("404", str(excinfo.value))

    def test_deferred_auth_no_network_on_construction(self):
        """Proxy construction should not make network calls (auth is deferred)."""

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def fail_on_any_request(url, request):
            raise AssertionError(f"Unexpected network call to {url.netloc}{url.path}")

        with HTTMock(fail_on_any_request):
            proxy = Proxy(self.config, "library/postgres")

        self.assertFalse(proxy._authorized)
        self.assertNotIn("Authorization", proxy._session.headers)

    def test_validation_mode_auth_is_eager(self):
        """Proxy with validation=True should authorize during construction."""
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres", validation=True)

        self.assertTrue(proxy._authorized)

    def test_request_timeout_applied(self):
        """Requests should have a default timeout to prevent indefinite blocking."""
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")

        with mock.patch.object(proxy._session, "head") as mock_head:
            mock_head.return_value = mock.MagicMock(status_code=200, ok=True)
            # _ensure_authorized will need to be handled
            proxy._authorized = True
            proxy.head("https://example.com/v2/test")
            _, kwargs = mock_head.call_args
            self.assertEqual(kwargs.get("timeout"), (5, 30))

    def test_auth_error_raised_for_401_after_retry(self):
        """After 401 retry, a persistent 401 should raise UpstreamAuthError."""
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")

        proxy._authorized = True
        with mock.patch.object(proxy._session, "get") as mock_get:
            mock_get.return_value = mock.MagicMock(status_code=401, ok=False)
            with mock.patch.object(proxy, "_authorize"):
                with pytest.raises(UpstreamAuthError) as excinfo:
                    proxy.get("https://registry-1.docker.io/v2/library/postgres/manifests/14")
                assert excinfo.value.status_code == 401

    def test_auth_error_raised_for_403(self):
        """A 403 response should raise UpstreamAuthError, not UpstreamRegistryError."""
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")

        proxy._authorized = True
        with mock.patch.object(proxy._session, "get") as mock_get:
            mock_get.return_value = mock.MagicMock(status_code=403, ok=False)
            with mock.patch.object(proxy, "_authorize"):
                with pytest.raises(UpstreamAuthError) as excinfo:
                    proxy.get("https://registry-1.docker.io/v2/library/postgres/manifests/14")
                assert excinfo.value.status_code == 403

    def test_non_auth_error_preserves_status_code(self):
        """Non-auth errors should carry their HTTP status code."""
        with HTTMock(docker_registry_mock):
            proxy = Proxy(self.config, "library/postgres")

        proxy._authorized = True
        with mock.patch.object(proxy._session, "get") as mock_get:
            mock_get.return_value = mock.MagicMock(status_code=500, ok=False)
            with pytest.raises(UpstreamRegistryError) as excinfo:
                proxy.get("https://registry-1.docker.io/v2/library/postgres/manifests/14")
            assert not isinstance(excinfo.value, UpstreamAuthError)
            assert excinfo.value.status_code == 500


class TestProxySSRFProtection(unittest.TestCase):
    """Defense-in-depth SSRF validation in Proxy constructor (CVE-2026-32591)."""

    def _make_config(self, hostname, insecure=False):
        return ProxyCacheConfig(
            upstream_registry=hostname,
            organization=User(username="cache-org", organization=True),
            insecure=insecure,
        )

    def test_private_ip_rejected(self):
        config = self._make_config("10.0.0.1")
        with pytest.raises(SSRFBlockedError):
            Proxy(config, "library/postgres")

    def test_loopback_rejected(self):
        config = self._make_config("127.0.0.1")
        with pytest.raises(SSRFBlockedError):
            Proxy(config, "library/postgres")

    def test_aws_metadata_rejected(self):
        config = self._make_config("169.254.169.254")
        with pytest.raises(SSRFBlockedError):
            Proxy(config, "library/postgres")

    def test_localhost_rejected(self):
        config = self._make_config("localhost")
        with pytest.raises(SSRFBlockedError):
            Proxy(config, "library/postgres")

    def test_kubernetes_hostname_rejected(self):
        config = self._make_config("kubernetes.default.svc")
        with pytest.raises(SSRFBlockedError):
            Proxy(config, "library/postgres")

    def test_hostname_with_namespace_extracts_correctly(self):
        config = self._make_config("10.0.0.1/myorg")
        with pytest.raises(SSRFBlockedError):
            Proxy(config, "library/postgres")

    def test_valid_registry_allowed(self):
        config = self._make_config("docker.io")
        with HTTMock(docker_registry_mock):
            proxy = Proxy(config, "library/postgres")
        self.assertIsNotNone(proxy.base_url)

    def test_allowlisted_private_ip_allowed(self):
        config = self._make_config("10.0.0.1")
        original = app.config.get("SSRF_ALLOWED_HOSTS", [])
        app.config["SSRF_ALLOWED_HOSTS"] = ["10.0.0.0/8"]
        try:
            with HTTMock(docker_registry_mock):
                proxy = Proxy(config, "library/postgres")
            self.assertIsNotNone(proxy.base_url)
        finally:
            app.config["SSRF_ALLOWED_HOSTS"] = original


class TestProxyRealmSSRFProtection(unittest.TestCase):
    """
    The upstream_registry host is validated once at config time (CVE-2026-32591), but the
    WWW-Authenticate `realm` used for the token exchange is supplied by the upstream itself,
    at request time, and must be validated too - otherwise an allowed (or later compromised)
    upstream can redirect the token request, and our stored Basic Auth credentials, anywhere.
    """

    def _make_config(self, hostname="docker.io"):
        return ProxyCacheConfig(
            upstream_registry=hostname,
            organization=User(username="cache-org", organization=True),
        )

    def test_malicious_realm_rejected(self):
        """A validly-configured upstream must not be able to redirect the token request
        (and our credentials) to a private/blocked address via `realm`."""
        config = self._make_config()
        # Use a repo name not touched by other tests, so this doesn't hit a token
        # already cached under org/upstream_registry/repo by an earlier test.
        with HTTMock(fail_if_realm_contacted, docker_registry_malicious_realm_mock):
            proxy = Proxy(config, "library/realm-ssrf-rejected-test")
            with pytest.raises(UpstreamRegistryError):
                proxy._authorize(proxy._credentials())
        self.assertNotIn("Authorization", proxy._session.headers)

    def test_realm_allowlisted_address_allowed(self):
        """An explicitly allowlisted realm host should still be followed, matching the
        existing upstream_registry allowlist behavior. Uses an https realm, since realms
        must be https unless the upstream itself is configured as insecure."""
        config = self._make_config()
        www_auth_https_realm = (
            'Bearer realm="https://169.254.169.254/token",service="registry.docker.io"'
        )

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_allowlisted_realm_mock(url, request):
            if url.netloc == "registry-1.docker.io" and url.path in ("/v2", "/v2/"):
                headers = {"www-authenticate": www_auth_https_realm}
                content = {
                    "errors": [{"code": "UNAUTHORIZED", "message": "authentication required"}]
                }
                return response(401, content, headers, request=request)
            msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
            return response(404, {"errors": [{"message": msg}]}, request=request)

        original = app.config.get("SSRF_ALLOWED_HOSTS", [])
        app.config["SSRF_ALLOWED_HOSTS"] = ["169.254.169.254/32"]
        try:

            @urlmatch(netloc=r"169\.254\.169\.254")
            def allowed_realm_mock(url, request):
                return docker_auth_mock(url, request)

            with HTTMock(allowed_realm_mock, docker_registry_allowlisted_realm_mock):
                proxy = Proxy(config, "library/realm-ssrf-allowed-test")
                proxy._authorize(proxy._credentials())
            self.assertIn("Authorization", proxy._session.headers)
        finally:
            app.config["SSRF_ALLOWED_HOSTS"] = original

    def test_realm_allowlisted_dns_unresolvable_with_proxy_env_allowed(self):
        """An allowlisted realm host that Quay cannot resolve directly - e.g. an internal
        auth host (GitLab/Harbor-behind-an-LB style) only reachable through the configured
        egress proxy - should still be accepted, matching config-time validation of
        upstream_registry in endpoints/api/organization.py::_validate_upstream_registry.
        """
        config = self._make_config()
        realm_host = "internal-auth.example.corp"
        www_auth_internal = (
            f'Bearer realm="https://{realm_host}/token",service="registry.docker.io"'
        )

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_mock_401_internal_realm(url, request):
            headers = {"www-authenticate": www_auth_internal}
            content = {"errors": [{"code": "UNAUTHORIZED", "message": "authentication required"}]}
            return response(401, content, headers, request=request)

        @urlmatch(netloc=realm_host.replace(".", r"\."))
        def internal_realm_token_mock(url, request):
            return docker_auth_mock(url, request)

        def unresolvable_except_safe_default(host, *args, **kwargs):
            if host == realm_host:
                raise gaierror(f"simulated unresolvable host: {host}")
            return [(2, 1, 6, "", ("93.184.216.34", 0))]

        original = app.config.get("SSRF_ALLOWED_HOSTS", [])
        app.config["SSRF_ALLOWED_HOSTS"] = [realm_host]
        try:
            with mock.patch(
                "util.security.ssrf._getaddrinfo", side_effect=unresolvable_except_safe_default
            ):
                with mock.patch(
                    "proxy.get_environment_proxy_config",
                    return_value={
                        "http_proxy": None,
                        "https_proxy": "http://egress-proxy.local:3128",
                        "all_proxy": None,
                        "no_proxy": None,
                    },
                ):
                    with HTTMock(
                        internal_realm_token_mock, docker_registry_mock_401_internal_realm
                    ):
                        proxy = Proxy(config, "library/realm-proxy-env-test")
                        proxy._authorize(proxy._credentials())
            self.assertIn("Authorization", proxy._session.headers)
        finally:
            app.config["SSRF_ALLOWED_HOSTS"] = original

    def test_realm_redirect_to_private_ip_not_followed(self):
        """Even a validly-allowed realm (auth.docker.io) must not be able to redirect the
        token exchange to a private/internal address."""
        config = self._make_config()
        with HTTMock(
            fail_if_redirect_target_contacted, docker_registry_realm_redirects_to_metadata_mock
        ):
            proxy = Proxy(config, "library/realm-redirect-test")
            with pytest.raises(UpstreamRegistryError):
                proxy._authorize(proxy._credentials())
        self.assertNotIn("Authorization", proxy._session.headers)

    def test_realm_dns_resolving_to_private_ip_rejected(self):
        """The realistic attack: a realm hostname (not an IP literal) that resolves to a
        private address via DNS. SSRF_ALLOWED_HOSTS and the IP blocklist only catch literals
        and known ranges, not what a hostname happens to resolve to."""
        config = self._make_config()
        www_auth_evil_hostname_realm = (
            'Bearer realm="https://evil.example.com/token",service="registry.docker.io"'
        )

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_mock_401_evil_hostname_realm(url, request):
            if url.netloc == "registry-1.docker.io" and url.path in ("/v2", "/v2/"):
                headers = {"www-authenticate": www_auth_evil_hostname_realm}
                content = {
                    "errors": [{"code": "UNAUTHORIZED", "message": "authentication required"}]
                }
                return response(401, content, headers, request=request)
            msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
            return response(404, {"errors": [{"message": msg}]}, request=request)

        @urlmatch(netloc=r"evil\.example\.com")
        def fail_if_evil_hostname_contacted(url, request):
            raise AssertionError("A realm resolving to a private IP must never be contacted")

        with mock.patch(
            "util.security.ssrf._getaddrinfo",
            return_value=[(2, 1, 6, "", ("10.0.0.5", 0))],
        ):
            with HTTMock(
                fail_if_evil_hostname_contacted, docker_registry_mock_401_evil_hostname_realm
            ):
                proxy = Proxy(config, "library/realm-dns-rebind-test")
                with pytest.raises(UpstreamRegistryError):
                    proxy._authorize(proxy._credentials())
        self.assertNotIn("Authorization", proxy._session.headers)

    def test_realm_blocked_hostname_rejected(self):
        """Known internal-service hostnames must be rejected as a realm regardless of what
        they resolve to - BLOCKED_HOSTNAMES is checked independent of DNS."""
        for blocked_host in ("localhost", "kubernetes.default.svc", "metadata.google.internal"):
            with self.subTest(blocked_host=blocked_host):
                config = self._make_config()
                www_auth = f'Bearer realm="https://{blocked_host}/token",service="registry.docker.io"'

                @urlmatch(netloc=r"(.*\.)?docker\.io")
                def docker_registry_mock_401_blocked_realm(url, request, www_auth=www_auth):
                    if url.netloc == "registry-1.docker.io" and url.path in ("/v2", "/v2/"):
                        headers = {"www-authenticate": www_auth}
                        content = {
                            "errors": [
                                {"code": "UNAUTHORIZED", "message": "authentication required"}
                            ]
                        }
                        return response(401, content, headers, request=request)
                    msg = (
                        f"Oops, this endpoint isn't mocked. requested "
                        f"{url.netloc}/{url.path.lstrip('/')}"
                    )
                    return response(404, {"errors": [{"message": msg}]}, request=request)

                @urlmatch(netloc=blocked_host.replace(".", r"\."))
                def fail_if_blocked_host_contacted(url, request, blocked_host=blocked_host):
                    raise AssertionError(f"blocked hostname must never be contacted: {blocked_host}")

                with HTTMock(fail_if_blocked_host_contacted, docker_registry_mock_401_blocked_realm):
                    proxy = Proxy(config, f"library/realm-blocked-{blocked_host.replace('.', '-')}")
                    with pytest.raises(UpstreamRegistryError):
                        proxy._authorize(proxy._credentials())
                self.assertNotIn("Authorization", proxy._session.headers)

    def test_realm_non_http_scheme_rejected(self):
        """A realm using a non-http(s) scheme (e.g. ftp) must be rejected."""
        config = self._make_config()
        www_auth_ftp_realm = 'Bearer realm="ftp://auth.docker.io/token",service="registry.docker.io"'

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_mock_401_ftp_realm(url, request):
            if url.netloc == "registry-1.docker.io" and url.path in ("/v2", "/v2/"):
                headers = {"www-authenticate": www_auth_ftp_realm}
                content = {
                    "errors": [{"code": "UNAUTHORIZED", "message": "authentication required"}]
                }
                return response(401, content, headers, request=request)
            msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
            return response(404, {"errors": [{"message": msg}]}, request=request)

        with HTTMock(docker_registry_mock_401_ftp_realm):
            proxy = Proxy(config, "library/realm-ftp-scheme-test")
            with pytest.raises(UpstreamRegistryError):
                proxy._authorize(proxy._credentials())
        self.assertNotIn("Authorization", proxy._session.headers)


class TestProxyRedirectSSRFProtection(unittest.TestCase):
    """Every outbound call in Proxy must validate redirect hops against SSRF rules, not just
    the realm token exchange: the /v2/ probe, manifest, and blob requests can all be
    redirected by a malicious or compromised upstream."""

    def _make_config(self, hostname="docker.io"):
        return ProxyCacheConfig(
            upstream_registry=hostname,
            organization=User(username="cache-org", organization=True),
        )

    def test_v2_probe_redirect_to_private_ip_not_followed(self):
        """A 302 on the /v2/ probe itself (before any auth) must not be followed to a
        private/internal address."""
        config = self._make_config()

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_v2_probe_redirects_mock(url, request):
            if url.netloc == "registry-1.docker.io" and url.path in ("/v2", "/v2/"):
                headers = {"Location": "http://169.254.169.254/latest/meta-data/"}
                return response(302, "", headers, request=request)
            msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
            return response(404, {"errors": [{"message": msg}]}, request=request)

        with HTTMock(fail_if_redirect_target_contacted, docker_registry_v2_probe_redirects_mock):
            proxy = Proxy(config, "library/v2-probe-redirect-test")
            with pytest.raises(UpstreamRegistryError):
                proxy._authorize(proxy._credentials())
        self.assertNotIn("Authorization", proxy._session.headers)

    def test_manifest_redirect_to_private_ip_not_followed(self):
        """A manifest request redirected to a private/internal address must not be followed."""
        config = self._make_config()

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_manifest_redirects_mock(url, request):
            if url.netloc == "registry-1.docker.io":
                if url.path in ("/v2", "/v2/"):
                    return docker_registry_mock_401(url, request)
                if url.path == f"/v2/library/postgres/manifests/{TAG}":
                    headers = {"Location": "http://169.254.169.254/latest/meta-data/"}
                    return response(302, "", headers, request=request)
            elif url.netloc == "auth.docker.io":
                return docker_auth_mock(url, request)
            msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
            return response(404, {"errors": [{"message": msg}]}, request=request)

        with HTTMock(fail_if_redirect_target_contacted, docker_registry_manifest_redirects_mock):
            proxy = Proxy(config, "library/postgres")
            with pytest.raises(UpstreamRegistryError):
                proxy.manifest_exists(image_ref=TAG)

    def test_blob_redirect_to_private_ip_not_followed(self):
        """A blob request redirected to a private/internal address must not be followed - the
        worst case, since get_blob's response is streamed straight to the pulling client."""
        config = self._make_config()

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_blob_redirects_mock(url, request):
            if url.netloc == "registry-1.docker.io":
                if url.path in ("/v2", "/v2/"):
                    return docker_registry_mock_401(url, request)
                if url.path == f"/v2/library/postgres/blobs/{DIGEST}":
                    headers = {"Location": "http://169.254.169.254/latest/meta-data/"}
                    return response(302, "", headers, request=request)
            elif url.netloc == "auth.docker.io":
                return docker_auth_mock(url, request)
            msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
            return response(404, {"errors": [{"message": msg}]}, request=request)

        with HTTMock(fail_if_redirect_target_contacted, docker_registry_blob_redirects_mock):
            proxy = Proxy(config, "library/postgres")
            with pytest.raises(UpstreamRegistryError):
                proxy.get_blob(DIGEST)

    def test_blob_redirect_to_allowed_public_host_followed(self):
        """The normal path needs its own coverage, not just the blocked case: a blob
        redirected to an allowed public host (e.g. a CDN) must still be followed, with its
        body returned, and must not carry the stored bearer token to the new host."""
        config = self._make_config()
        cdn_netloc = "cdn.example.com"
        blob_body = b"blob-bytes"
        seen_auth = {}

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_blob_redirects_to_cdn_mock(url, request):
            if url.netloc == "registry-1.docker.io":
                if url.path in ("/v2", "/v2/"):
                    return docker_registry_mock_401(url, request)
                if url.path == f"/v2/library/postgres/blobs/{DIGEST}":
                    headers = {"Location": f"https://{cdn_netloc}/blobs/{DIGEST}"}
                    return response(302, "", headers, request=request)
            elif url.netloc == "auth.docker.io":
                return docker_auth_mock(url, request)
            msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
            return response(404, {"errors": [{"message": msg}]}, request=request)

        @urlmatch(netloc=cdn_netloc.replace(".", r"\."))
        def cdn_blob_mock(url, request):
            seen_auth["value"] = request.headers.get("Authorization")
            return response(200, blob_body, request=request)

        with HTTMock(cdn_blob_mock, docker_registry_blob_redirects_to_cdn_mock):
            proxy = Proxy(config, "library/postgres")
            resp = proxy.get_blob(DIGEST)

        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.content, blob_body)
        self.assertIsNone(seen_auth["value"])

    def test_blob_redirect_preserves_additional_headers(self):
        """A Range header set via additional_headers must survive the redirect hop."""
        config = self._make_config()
        cdn_netloc = "cdn.example.com"
        seen_range = {}

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_blob_redirects_to_cdn_mock(url, request):
            if url.netloc == "registry-1.docker.io":
                if url.path in ("/v2", "/v2/"):
                    return docker_registry_mock_401(url, request)
                if url.path == f"/v2/library/postgres/blobs/{DIGEST}":
                    headers = {"Location": f"https://{cdn_netloc}/blobs/{DIGEST}"}
                    return response(302, "", headers, request=request)
            elif url.netloc == "auth.docker.io":
                return docker_auth_mock(url, request)
            msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
            return response(404, {"errors": [{"message": msg}]}, request=request)

        @urlmatch(netloc=cdn_netloc.replace(".", r"\."))
        def cdn_blob_mock(url, request):
            seen_range["value"] = request.headers.get("Range")
            return response(206, b"partial", request=request)

        with HTTMock(cdn_blob_mock, docker_registry_blob_redirects_to_cdn_mock):
            proxy = Proxy(config, "library/postgres")
            proxy.get_blob(DIGEST, additional_headers={"Range": "bytes=0-10"})

        self.assertEqual(seen_range["value"], "bytes=0-10")

    def test_blob_redirect_relative_location_resolved(self):
        """A relative Location (same host, different path) must resolve against the current
        URL and be followed."""
        config = self._make_config()

        @urlmatch(netloc=r"(.*\.)?docker\.io")
        def docker_registry_blob_relative_redirect_mock(url, request):
            if url.netloc == "registry-1.docker.io":
                if url.path in ("/v2", "/v2/"):
                    return docker_registry_mock_401(url, request)
                if url.path == f"/v2/library/postgres/blobs/{DIGEST}":
                    headers = {"Location": f"/cdn-cache/blobs/{DIGEST}"}
                    return response(302, "", headers, request=request)
                if url.path == f"/cdn-cache/blobs/{DIGEST}":
                    return response(200, b"relative-blob", request=request)
            elif url.netloc == "auth.docker.io":
                return docker_auth_mock(url, request)
            msg = f"Oops, this endpoint isn't mocked. requested {url.netloc}/{url.path.lstrip('/')}"
            return response(404, {"errors": [{"message": msg}]}, request=request)

        with HTTMock(docker_registry_blob_relative_redirect_mock):
            proxy = Proxy(config, "library/postgres")
            resp = proxy.get_blob(DIGEST)

        self.assertEqual(resp.content, b"relative-blob")

    def test_too_many_redirects_raises(self):
        """A redirect loop (or a chain longer than MAX_REDIRECTS) must not be followed
        forever."""
        config = self._make_config()
        redirect_netloc = "redirect-loop.example.com"

        @urlmatch(netloc=redirect_netloc.replace(".", r"\."))
        def redirect_loop_mock(url, request):
            headers = {"Location": f"https://{redirect_netloc}/next"}
            return response(302, "", headers, request=request)

        with HTTMock(redirect_loop_mock):
            proxy = Proxy(config, "library/postgres")
            with pytest.raises(UpstreamRegistryError):
                proxy._safe_request(proxy._session.get, f"https://{redirect_netloc}/start")
