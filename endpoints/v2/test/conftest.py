"""Shared fixtures for endpoints/v2 tests."""

import logging
from unittest.mock import patch

import pytest

logger = logging.getLogger(__name__)


@pytest.fixture(autouse=True)
def _mock_dns_for_ssrf_validation():
    """
    Keep tests independent of external DNS.

    Several tests here exercise the real Proxy class (data/registry_model/registry_proxy_model.py)
    against mocked upstream responses that use made-up auth realms (e.g. auth.example.com), which
    Proxy._authorize() now validates with validate_external_registry_url(resolve_dns=True). Mock DNS
    so those made-up hostnames don't depend on - or fail differently based on - real resolution.
    """
    with patch("util.security.ssrf._getaddrinfo") as mock_dns:
        mock_dns.return_value = [(2, 1, 6, "", ("93.184.216.34", 0))]
        yield mock_dns
