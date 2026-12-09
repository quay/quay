"""
The proxy module provides the means to proxy images from other registry instances.
Registries following the distribution spec are supported.
"""

from __future__ import annotations

import logging
import re
from urllib.parse import urlencode, urljoin, urlparse

import requests
from requests.exceptions import RequestException

from app import app, model_cache
from data.cache import cache_key
from data.database import ProxyCacheConfig
from util.security.ssrf import (
    ProxyRoute,
    get_environment_proxy_config,
    proxy_route_for_url,
    validate_external_registry_url,
)

logger = logging.getLogger(__name__)

WWW_AUTHENTICATE_REGEX = re.compile(r'(\w+)[=] ?"?([^",]+)"?')
TOKEN_VALIDITY_LIFETIME_S = 60 * 60  # 1 hour, in seconds - Quay's default
TOKEN_RENEWAL_THRESHOLD = 10  # interval (in seconds) when to renew auth token

REGISTRY_URLS = {"docker.io": "registry-1.docker.io"}


class UpstreamRegistryError(Exception):
    def __init__(self, detail, status_code=None, headers=None):
        self.status_code = status_code
        self.headers = headers or {}
        msg = (
            "the requested image may not exist in the upstream registry, or the configured "
            f"Quay organization credentials have insufficient rights to access it ({detail})"
        )
        super().__init__(msg)


class UpstreamAuthError(UpstreamRegistryError):
    """Raised when upstream credentials are rejected (401/403 after retry)."""

    pass


class UpstreamRealmBlockedError(UpstreamRegistryError):
    """Raised when an SSRF check rejects an upstream-controlled target: the auth realm's
    host or scheme, or a redirect hop from the /v2/ probe, token, manifest, or blob
    requests. Kept distinct from UpstreamRegistryError so callers (e.g. the proxy cache
    validation endpoint) can show admins a message that points at the real cause instead of
    a generic "check your credentials" error.

    `reason` distinguishes a blocked host ("host" - fixed by adding it to
    SSRF_ALLOWED_HOSTS) from an insecure scheme ("scheme" - SSRF_ALLOWED_HOSTS doesn't help;
    the upstream's external URL needs to be https, or the proxy cache needs `insecure` set).
    """

    def __init__(self, detail, reason="host", status_code=None, headers=None):
        self.reason = reason
        super().__init__(detail, status_code=status_code, headers=headers)


def parse_www_auth(value: str) -> dict[str, str]:
    """
    Parses WWW-Authenticate parameters and returns a dict of key=val.
    See https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/WWW-Authenticate
    for details.
    This parser is *not* fully compliant with RFC 7235, notably it does not support
    multiple challenges.
    """
    scheme = value.split(" ", 1)[0]
    matches = WWW_AUTHENTICATE_REGEX.findall(value)
    parsed = dict(matches)
    if scheme:
        parsed["scheme"] = scheme
    return parsed


class Proxy:
    # TODO: replace self._repo with a parameter on each public method instead
    def __init__(
        self, config: ProxyCacheConfig, repository: str | None = None, validation: bool = False
    ):
        self._config = config
        self._validation = validation

        hostname = REGISTRY_URLS.get(
            config.upstream_registry_hostname,
            config.upstream_registry_hostname,
        )
        url = f"https://{hostname}"
        if config.insecure:
            url = f"http://{hostname}"

        # resolve_dns=False: format/name-block only. Proxy-aware DNS skip is
        # performed at the API layer (resolve_dns=True) before persistence.
        validate_external_registry_url(
            url,
            resolve_dns=False,
            allowed_hosts=app.config.get("SSRF_ALLOWED_HOSTS", []),
        )

        self.base_url = url
        self._session = requests.Session()
        self._repo = repository
        self._authorized = False
        if self._validation:
            self._authorize(self._credentials(), force_renewal=True)
            self._authorized = True

    def get_manifest(
        self, image_ref: str, media_types: list[str] | None = None
    ) -> tuple[bytes, str | None]:
        url = f"{self.base_url}/v2/{self._repo}/manifests/{image_ref}"
        headers = {}
        if media_types is not None:
            headers["Accept"] = ", ".join(media_types)
        resp = self.get(url, headers=headers)
        raw_manifest = resp.content
        content_type = resp.headers.get("content-type")
        return raw_manifest, content_type

    def manifest_exists(self, image_ref: str, media_types: list[str] | None = None) -> str | None:
        """
        Returns the manifest digest.

        Looks for the digest in the docker-content-digest header. If not
        present in the response, parses the manifest then calculate the digest.

        If the manifest does not exist or the upstream registry errors, raises
        an UpstreamRegistryError exception.
        """
        url = f"{self.base_url}/v2/{self._repo}/manifests/{image_ref}"
        headers = {}
        if media_types is not None:
            headers["Accept"] = ", ".join(media_types)
        resp = self.head(url, headers=headers)
        return resp.headers.get("docker-content-digest")

    def get_blob(self, digest: str, additional_headers: dict | None = None):
        url = f"{self.base_url}/v2/{self._repo}/blobs/{digest}"

        headers = {
            "Accept-Encoding": "identity",
        }

        if additional_headers:
            headers.update(additional_headers)

        resp = self.get(
            url,
            headers=headers,
            stream=True,
            timeout=(5, 120),
        )
        return resp

    def blob_exists(self, digest: str):
        url = f"{self.base_url}/v2/{self._repo}/blobs/{digest}"
        resp = self.head(url)
        return {
            "response": resp.text,
            "status": resp.status_code,
            "headers": dict(resp.headers),
        }

    def get(self, *args, **kwargs) -> requests.Response:
        """
        Wrapper for session.get for renewing auth tokens and retrying requests in case of 401.
        """
        return self._request(self._session.get, *args, **kwargs)

    def head(self, *args, **kwargs) -> requests.Response:
        """
        Wrapper for session.head for renewing auth tokens and retrying requests in case of 401.
        """
        return self._request(self._session.head, *args, **kwargs)

    def _ensure_authorized(self):
        if not self._authorized:
            self._authorize(self._credentials())
            self._authorized = True

    def _request(self, request_func, *args, **kwargs) -> requests.Response:
        self._ensure_authorized()
        resp = self._safe_request(request_func, *args, **kwargs)
        if resp.status_code == 401:
            self._authorize(self._credentials(), force_renewal=True)
            resp = self._safe_request(request_func, *args, **kwargs)
        # allow 401 for anonymous pulls when validating proxy cache config
        if resp.status_code == 401 and self._validation:
            return resp
        if not resp.ok:
            if resp.status_code in (401, 403):
                raise UpstreamAuthError(resp.status_code, status_code=resp.status_code)
            raise UpstreamRegistryError(
                resp.status_code, status_code=resp.status_code, headers=resp.headers
            )
        return resp

    # Defense in depth: requests' own default is 30. A proxied registry request legitimately
    # redirecting this many times would be unusual.
    MAX_REDIRECTS = 10
    # Mirrors requests.Response.is_redirect's status codes. Checked explicitly against
    # status_code/headers (rather than using resp.is_redirect) so this also behaves
    # correctly against plain mocks in tests that don't set is_redirect.
    _REDIRECT_STATUS_CODES = (301, 302, 303, 307, 308)

    def _safe_request(self, request_func, url, *args, **kwargs):
        """
        Issues a request and resolves any redirect ourselves, one hop at a time, instead of
        letting `requests` follow it: each hop's target is validated against the same SSRF
        rules as the upstream registry and the auth realm before being requested. This covers
        every outbound call made through this method - the /v2/ probe, the auth token
        request, and manifest/blob requests - from one place, so a malicious or compromised
        upstream can't use a redirect to reach an internal address, while legitimate
        redirects (e.g. blobs served from a CDN) are still followed once their target passes
        validation.

        Any `allow_redirects` kwarg passed in is ignored: redirects are always resolved here.
        """
        if "timeout" not in kwargs:
            kwargs["timeout"] = (5, 30)
        kwargs["allow_redirects"] = False

        current_url = url
        for _ in range(self.MAX_REDIRECTS):
            try:
                resp = request_func(current_url, *args, **kwargs)
            except (RequestException, ConnectionError) as e:
                # Log the real failure server-side only. Returning str(e) to the client (as
                # this used to) lets it tell refused/timeout/TLS/DNS failures apart, which
                # turns the proxy cache into a precise internal port/host scanner.
                logger.warning("Request to upstream registry %s failed: %s", self.base_url, e)
                raise UpstreamRegistryError("failed to contact upstream registry")

            if resp.status_code not in self._REDIRECT_STATUS_CODES:
                return resp

            location = resp.headers.get("location")
            if not location:
                return resp

            target = urljoin(resp.url, location)
            proxy_config = get_environment_proxy_config()
            # Skip the live DNS lookup when: (a) the target is on the same host as the
            # already-validated upstream registry - matching the realm's same-host
            # exemption below, this also covers a redirect back to the registry's own host
            # (e.g. a relative Location); or (b) the hop routes through Quay's configured
            # egress proxy - the proxy, not local DNS, determines where it actually connects
            # (production.cloudflare.docker.com, Docker Hub's blob CDN, is a common example
            # that only resolves at the proxy in an egress-proxy-only environment). IP-literal
            # and blocked-hostname checks still run either way.
            #
            # This does *not* help a redirect to an internal, non-proxied storage backend
            # (e.g. an upstream Quay/Harbor backed by NooBaa, Ceph RGW, or MinIO) that isn't
            # behind the egress proxy: that host must be added to SSRF_ALLOWED_HOSTS.
            skip_dns = self._is_same_host_as_upstream(target) or (
                proxy_route_for_url(target, proxy_config) == ProxyRoute.PROXY
            )
            try:
                validate_external_registry_url(
                    target,
                    resolve_dns=not skip_dns,
                    allowed_hosts=app.config.get("SSRF_ALLOWED_HOSTS", []),
                    proxy_config=proxy_config,
                )
            except ValueError as ve:
                logger.warning(
                    "Refusing to follow upstream redirect from %s to %s: %s",
                    resp.url,
                    target,
                    ve,
                )
                resp.close()
                raise UpstreamRealmBlockedError(
                    "upstream redirected to an invalid or disallowed address"
                )

            # Match requests' own redirect behavior: don't carry stored credentials to a
            # different host (or scheme/port) than the one they were sent to.
            if self._session.should_strip_auth(resp.url, target):
                headers = dict(kwargs.get("headers") or {})
                headers["Authorization"] = None
                kwargs["headers"] = headers
                kwargs.pop("auth", None)

            resp.close()
            current_url = target

        raise UpstreamRegistryError("too many redirects")

    def _is_same_host_as_upstream(self, url: str) -> bool:
        return (urlparse(url).hostname or "").lower() == (
            urlparse(self.base_url).hostname or ""
        ).lower()

    def _credentials(self) -> tuple[str, str] | None:
        auth = None
        username = self._config.upstream_registry_username
        password = self._config.upstream_registry_password
        if username is not None and password is not None:
            auth = (
                (username, password)
                if isinstance(username, str) and isinstance(password, str)
                else (username.decrypt(), password.decrypt())
            )
        return auth

    def _authorize(self, auth: tuple[str, str] | None = None, force_renewal: bool = False) -> None:
        raw_token = model_cache.retrieve(self._cache_key(), lambda: None)
        if raw_token is not None and not force_renewal:
            token = raw_token["token"]
            if isinstance(token, bytes):
                token = token.decode("ascii")
            self._session.headers["Authorization"] = f"Bearer {token}"
            return

        if force_renewal:
            self._session.headers.pop("Authorization", None)

        # the /v2/ endpoint returns 401 when the client is not authorized.
        # if we get 200, there's no need to proceed.
        resp = self._safe_request(self._session.get, f"{self.base_url}/v2/")
        if resp.status_code == 200:
            return

        www_auth = parse_www_auth(resp.headers.get("www-authenticate", ""))
        scheme = www_auth.get("scheme")
        service = www_auth.get("service")
        realm = www_auth.get("realm")

        if str(scheme).lower() == "basic" and auth is not None:
            # attach basic auth header to session
            requests.auth.HTTPBasicAuth(auth[0], auth[1])(self._session)
            return

        if not realm:
            raise UpstreamRegistryError("upstream did not provide a valid authentication realm")

        # Require an HTTPS realm unless the upstream itself was configured as insecure (http).
        # An https upstream returning an http realm would make us send the stored Basic Auth
        # credentials in cleartext over the network.
        if urlparse(realm).scheme != "https" and not self._config.insecure:
            logger.warning(
                "Refusing insecure (non-HTTPS) authentication realm from %s: %s",
                self.base_url,
                realm,
            )
            raise UpstreamRealmBlockedError(
                "upstream provided an authentication realm using an insecure scheme",
                reason="scheme",
            )

        # The upstream registry controls `realm` (it can be any URL, pointing anywhere).
        # Validate it the same way upstream_registry itself is validated at config time
        # (endpoints/api/organization.py::_validate_upstream_registry), before sending our
        # stored credentials to it. Without this, a malicious or compromised upstream could
        # redirect the token request to an arbitrary internal address (requests drops the
        # Authorization header on a cross-host/port redirect, so credentials themselves
        # wouldn't follow it there - but the request, and a forged token response, would).
        #
        # A realm on the same host as the upstream registry itself (the common case: most
        # registries serve auth from their own host) is checked with resolve_dns=False, like
        # the constructor's check of upstream_registry - that host was already validated with
        # a live DNS lookup there, and re-resolving it here could flip the result if DNS
        # changed since, or need the host in SSRF_ALLOWED_HOSTS even though we already trust it.
        #
        # proxy_config is passed through for parity with that same config-time check: some
        # legitimate cross-host auth realms (GitLab, Harbor behind a load balancer, or an
        # upstream whose docker_auth host differs from the registry host, e.g. Docker Hub's
        # auth.docker.io) are only resolvable via Quay's configured egress proxy, not via
        # direct DNS. Deployments relying on that must add the realm's own host to
        # SSRF_ALLOWED_HOSTS - this was not previously required before realm validation
        # existed, so it is a behavior change for those upstreams (and for any proxy-cache
        # configured before this fix shipped).
        try:
            validate_external_registry_url(
                realm,
                resolve_dns=not self._is_same_host_as_upstream(realm),
                allowed_hosts=app.config.get("SSRF_ALLOWED_HOSTS", []),
                proxy_config=get_environment_proxy_config(),
            )
        except ValueError as ve:
            logger.warning(
                "Refusing to follow upstream-supplied auth realm for %s: %s",
                self.base_url,
                ve,
            )
            raise UpstreamRealmBlockedError(
                "upstream provided an invalid or disallowed authentication realm"
            )

        params = {}
        if service is not None:
            params["service"] = service
        if self._repo is not None:
            params["scope"] = f"repository:{self._repo}:pull"
        query_string = urlencode(params)

        auth_url = f"{realm}"
        if query_string != "":
            auth_url = f"{auth_url}?{query_string}"

        basic_auth = None
        if auth is not None:
            basic_auth = requests.auth.HTTPBasicAuth(auth[0], auth[1])
        # Any redirect from here is validated hop-by-hop in _safe_request, so a validly-
        # allowed realm can't be used to 302 the token request to a private/internal address.
        # This also lets a legitimate realm that 3xx's (e.g. http->https) succeed instead of
        # failing hard.
        resp = self._safe_request(self._session.get, auth_url, auth=basic_auth)

        # ignore fetching a token when validating proxy cache config to allow anonymous pulls from registries,
        # since the repo name is not known during the initial proxy configuration
        if (
            (resp.status_code == 401 or resp.status_code == 403)
            and auth is None
            and self._repo is None
        ):
            return

        if not (200 <= resp.status_code < 300):
            exc_cls = UpstreamAuthError if resp.status_code in (401, 403) else UpstreamRegistryError
            raise exc_cls(
                f"Failed to get token from: '{realm}', with status code: {resp.status_code}",
                status_code=resp.status_code,
            )

        resp_json = resp.json()
        token = resp_json.get("token")
        if token is None:
            # For OAuth2.0 compatability, "access_token" can also used and is equivalent to "token" "
            # https://docs.docker.com/registry/spec/auth/token/#token-response-fields
            token = resp_json.get("access_token")
            if token is None:
                raise UpstreamRegistryError(
                    f"Failed to get authentication token from: '{realm}' response"
                )

        # our cached token will expire a few seconds (TOKEN_RENEWAL_THRESHOLD)
        # before the actual token expiration.
        # we do this so that we can renew the token before actually hitting
        # any 401s, to save some http requests.
        expires_in = resp_json.get("expires_in", TOKEN_VALIDITY_LIFETIME_S)
        expires_in -= TOKEN_RENEWAL_THRESHOLD
        model_cache.retrieve(self._cache_key(expires_in), lambda: {"token": token})
        self._session.headers["Authorization"] = f"{scheme} {token}"

    def _cache_key(self, expires_in=TOKEN_VALIDITY_LIFETIME_S):
        key = cache_key.for_upstream_registry_token(
            self._config.organization.username,
            self._config.upstream_registry,
            self._repo,
            f"{expires_in}s",
        )
        return key
