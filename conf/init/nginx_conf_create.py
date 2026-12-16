import os
import os.path
import re

import jinja2
import yaml

try:
    from . import service_gating
except ImportError:
    import service_gating  # type: ignore[import,no-redef]

QUAYPATH = os.getenv("QUAYPATH", ".")
QUAYDIR = os.getenv("QUAYDIR", "/")
QUAYCONF_DIR = os.getenv("QUAYCONF", os.path.join(QUAYDIR, QUAYPATH, "conf"))
STATIC_DIR = os.path.join(QUAYDIR, "static")

MANIFESTS_MAX_BODY_SIZE_DEFAULT = "1M"
# Manifests are validated and processed before storage, so keep a hard upper
# bound well below a size that could be abused for denial of service.
MANIFESTS_MAX_BODY_SIZE_PATTERN = re.compile(r"^[1-4]M$")

SSL_PROTOCOL_DEFAULTS = ["TLSv1.2", "TLSv1.3"]
SSL_CIPHER_DEFAULTS = [
    "ECDHE-RSA-AES128-GCM-SHA256",
    "ECDHE-ECDSA-AES128-GCM-SHA256",
    "ECDHE-RSA-AES256-GCM-SHA384",
    "ECDHE-ECDSA-AES256-GCM-SHA384",
    "DHE-RSA-AES128-GCM-SHA256",
    "DHE-DSS-AES128-GCM-SHA256",
    "kEDH+AESGCM",
    "ECDHE-RSA-AES128-SHA256",
    "ECDHE-ECDSA-AES128-SHA256",
    "ECDHE-RSA-AES128-SHA",
    "ECDHE-ECDSA-AES128-SHA",
    "ECDHE-RSA-AES256-SHA384",
    "ECDHE-ECDSA-AES256-SHA384",
    "ECDHE-RSA-AES256-SHA",
    "ECDHE-ECDSA-AES256-SHA",
    "DHE-RSA-AES128-SHA256",
    "DHE-RSA-AES128-SHA",
    "DHE-DSS-AES128-SHA256",
    "DHE-RSA-AES256-SHA256",
    "DHE-DSS-AES256-SHA",
    "DHE-RSA-AES256-SHA",
    "AES128-GCM-SHA256",
    "AES256-GCM-SHA384",
    "AES128-SHA256",
    "AES256-SHA256",
    "AES128-SHA",
    "AES256-SHA",
    "AES",
    "CAMELLIA",
    "!3DES",
    "!aNULL",
    "!eNULL",
    "!EXPORT",
    "!DES",
    "!RC4",
    "!MD5",
    "!PSK",
    "!aECDH",
    "!EDH-DSS-DES-CBC3-SHA",
    "!EDH-RSA-DES-CBC3-SHA",
    "!KRB5-DES-CBC3-SHA",
]


def write_config(filename, **kwargs):
    with open(filename + ".jnj") as f:
        template = jinja2.Template(f.read())
    rendered = template.render(kwargs)

    with open(filename, "w") as f:
        f.write(rendered)


def listen_ip_versions(config):
    # Enable IPv4 and/or IPv6. Valid values are IPv4, IPv6 or dual-stack.
    ip_version = config.get("FEATURE_LISTEN_IP_VERSION", "IPv4")
    use_ipv4 = True if ip_version.lower() != "ipv6" else False
    use_ipv6 = True if ip_version.lower() in ["ipv6", "dual-stack"] else False
    return use_ipv4, use_ipv6


def generate_nginx_config(config):
    """
    Generates nginx config from the app config.
    """
    config = config or {}
    use_https = os.path.exists(os.path.join(QUAYCONF_DIR, "stack/ssl.key"))
    v1_only_domain = config.get("V1_ONLY_DOMAIN", None)
    enable_rate_limits = config.get("FEATURE_RATE_LIMITS", False)
    ssl_protocols = config.get("SSL_PROTOCOLS", SSL_PROTOCOL_DEFAULTS)
    ssl_ciphers = config.get("SSL_CIPHERS", SSL_CIPHER_DEFAULTS)
    ssl_ciphersuites = config.get("SSL_CIPHERSUITES", [])
    ssl_ecdh_curves = config.get("SSL_ECDH_CURVES")

    use_ipv4, use_ipv6 = listen_ip_versions(config)

    # Set preferred URL scheme explicitly in the headers to avoid collisions and
    # infinite redirects. Use https as default value.
    if config.get("EXTERNAL_TLS_TERMINATION", False):
        preferred_scheme = config.get("PREFERRED_URL_SCHEME", "http").lower()
    else:
        preferred_scheme = "https" if use_https else "http"

    write_config(
        os.path.join(QUAYCONF_DIR, "nginx/nginx.conf"),
        use_https=use_https,
        enable_rate_limits=enable_rate_limits,
        v1_only_domain=v1_only_domain,
        ssl_protocols=ssl_protocols,
        ssl_ciphers=":".join(ssl_ciphers),
        ssl_ciphersuites=":".join(ssl_ciphersuites),
        ssl_ecdh_curves=":".join(ssl_ecdh_curves) if ssl_ecdh_curves else None,
        use_ipv4=use_ipv4,
        use_ipv6=use_ipv6,
        preferred_scheme=preferred_scheme,
    )


def generate_server_config(config):
    """
    Generates server config from the app config.
    """
    config = config or {}
    tuf_server = config.get("TUF_SERVER", None)
    tuf_host = config.get("TUF_HOST", None)
    signing_enabled = config.get("FEATURE_SIGNING", False)
    maximum_layer_size = config.get("MAXIMUM_LAYER_SIZE", "20G")
    enable_rate_limits = config.get("FEATURE_RATE_LIMITS", False)
    manifests_endpoint_read_timeout = config.get("MANIFESTS_ENDPOINT_READ_TIMEOUT", None)
    manifests_endpoint_max_body_size = str(
        config.get("MANIFESTS_ENDPOINT_MAX_BODY_SIZE", MANIFESTS_MAX_BODY_SIZE_DEFAULT) or ""
    ).strip()
    if not MANIFESTS_MAX_BODY_SIZE_PATTERN.match(manifests_endpoint_max_body_size):
        manifests_endpoint_max_body_size = MANIFESTS_MAX_BODY_SIZE_DEFAULT
    blob_upload_client_body_timeout = config.get("BLOB_UPLOAD_CLIENT_BODY_TIMEOUT", None)
    blob_upload_lingering_close = config.get("BLOB_UPLOAD_LINGERING_CLOSE", None)
    blob_upload_lingering_time = config.get("BLOB_UPLOAD_LINGERING_TIME", None)
    blob_upload_lingering_timeout = config.get("BLOB_UPLOAD_LINGERING_TIMEOUT", None)

    enable_alb_health_check = config.get("FEATURE_ALB_HEALTH_CHECK", False)
    default_keepalive_timeout = int(config.get("DEFAULT_NGINX_KEEPALIVE_TIMEOUT", 5))
    keepalive_timeout = int(config.get("NGINX_KEEPALIVE_TIMEOUT", 0))

    effective = service_gating.resolve_effective_config(config)
    if effective is None:
        # gating failed, so start all workers as a safe fallback
        secscan_enabled = True
        secscan_notifications_enabled = True
        proxy_cache_enabled = True
    else:
        secscan_enabled = service_gating.secscan_enabled(effective)
        secscan_notifications_enabled = service_gating.secscan_notifications_enabled(effective)
        proxy_cache_enabled = service_gating.proxy_cache_enabled(effective)

    # Get default UI setting from config
    default_ui = config.get("DEFAULT_UI", "react").lower()
    # Validate against allowed values
    if default_ui not in ["angular", "react"]:
        default_ui = "react"

    write_config(
        os.path.join(QUAYCONF_DIR, "nginx/server-base.conf"),
        tuf_server=tuf_server,
        tuf_host=tuf_host,
        signing_enabled=signing_enabled,
        maximum_layer_size=maximum_layer_size,
        enable_rate_limits=enable_rate_limits,
        static_dir=STATIC_DIR,
        manifests_endpoint_read_timeout=manifests_endpoint_read_timeout,
        manifests_endpoint_max_body_size=manifests_endpoint_max_body_size,
        blob_upload_client_body_timeout=blob_upload_client_body_timeout,
        blob_upload_lingering_close=blob_upload_lingering_close,
        blob_upload_lingering_time=blob_upload_lingering_time,
        blob_upload_lingering_timeout=blob_upload_lingering_timeout,
        default_ui=default_ui,
        enable_alb_health_check=enable_alb_health_check,
        default_keepalive_timeout=default_keepalive_timeout,
        keepalive_timeout=keepalive_timeout,
        secscan_enabled=secscan_enabled,
        secscan_notifications_enabled=secscan_notifications_enabled,
        proxy_cache_enabled=proxy_cache_enabled,
    )


def generate_rate_limiting_config(config):
    """
    Generates rate limiting config from the app config.
    """
    config = config or {}
    non_rate_limited_namespaces = config.get("NON_RATE_LIMITED_NAMESPACES") or set()
    enable_rate_limits = config.get("FEATURE_RATE_LIMITS", False)
    write_config(
        os.path.join(QUAYCONF_DIR, "nginx/rate-limiting.conf"),
        non_rate_limited_namespaces=non_rate_limited_namespaces,
        enable_rate_limits=enable_rate_limits,
        static_dir=STATIC_DIR,
    )


def generate_http_base_config(config):
    """
    Generates http base config from the app config.
    """
    config = config or {}
    trusted_proxy_cidr = config.get("TRUSTED_PROXY_CIDR", None)

    write_config(
        os.path.join(QUAYCONF_DIR, "nginx/http-base.conf"),
        trusted_proxy_cidr=trusted_proxy_cidr,
    )


def generate_hosted_http_base_config(config):
    """
    Generates hosted http base config from the app config.
    """
    config = config or {}
    feature_proxy_protocol = config.get("FEATURE_PROXY_PROTOCOL", False)
    use_ipv4, use_ipv6 = listen_ip_versions(config)

    write_config(
        os.path.join(QUAYCONF_DIR, "nginx/hosted-http-base.conf"),
        feature_proxy_protocol=feature_proxy_protocol,
        use_ipv4=use_ipv4,
        use_ipv6=use_ipv6,
    )


if __name__ == "__main__":
    if os.path.exists(os.path.join(QUAYCONF_DIR, "stack/config.yaml")):
        with open(os.path.join(QUAYCONF_DIR, "stack/config.yaml"), "r") as f:
            config = yaml.safe_load(f)
    else:
        config = None

    generate_http_base_config(config)
    generate_hosted_http_base_config(config)
    generate_rate_limiting_config(config)
    generate_server_config(config)
    generate_nginx_config(config)
