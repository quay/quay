from unittest.mock import MagicMock, patch

import pytest

import features
from test.fixtures import *
from workers.quotaregistrysizeworker import main

from app import app as flask_app  # isort: skip

# since all checks are happening only when the worker is the main process `if __name__ == "__main__:`
# we need to re-implement the call/not-call logic as duplicate.
# Considering to move it into the `_calculate_registry_size` instead is dropped as dependencies are not clear


class _EscapeLoop(Exception):
    """
    Sentinel used to break out of main()'s infinite-sleep loop in tests.
    """


def test_registrysizeworker_recovery(initialized_db):
    # we expect to fail since we are in recovery mode

    with (
        patch.dict(flask_app.config, {"ACCOUNT_RECOVERY_MODE": True, "SUPER_USERS": ["someuser"]}),
        patch(
            "workers.quotaregistrysizeworker.QuotaRegistrySizeWorker", MagicMock()
        ) as mock_calculate_registry_size,
        patch("workers.quotaregistrysizeworker.time.sleep", side_effect=_EscapeLoop),
    ):
        with pytest.raises(_EscapeLoop):
            main()

    mock_calculate_registry_size.assert_not_called()


def test_registrysizeworker_no_quotamanagement(initialized_db):
    # we expect to fail since we do not have quota management enabled
    with (
        patch.dict(flask_app.config, {"SUPER_USERS": ["someone"]}),
        patch("features.SUPER_USERS", True),
        patch("features.QUOTA_MANAGEMENT", False),
        patch(
            "workers.quotaregistrysizeworker.QuotaRegistrySizeWorker", MagicMock()
        ) as mock_calculate_registry_size,
        patch("workers.quotaregistrysizeworker.time.sleep", side_effect=_EscapeLoop),
    ):
        with pytest.raises(_EscapeLoop):
            main()

    mock_calculate_registry_size.assert_not_called()


def test_registrysizeworker_no_superusers(initialized_db):
    # we expect to fail since we do not have any superusers
    with (
        patch.dict(flask_app.config, {"SUPER_USERS": []}),
        patch("features.QUOTA_MANAGEMENT", True),
        patch("features.SUPER_USERS", True),
        patch(
            "workers.quotaregistrysizeworker.QuotaRegistrySizeWorker", MagicMock()
        ) as mock_calculate_registry_size,
        patch("workers.quotaregistrysizeworker.time.sleep", side_effect=_EscapeLoop),
    ):
        with pytest.raises(_EscapeLoop):
            main()

    mock_calculate_registry_size.assert_not_called()


def test_registrysizeworker_ldap_superusers(initialized_db):
    # we expect to succeed since LDAP_SUPERUSERS_FILTER is not empty
    with (
        patch.dict(
            flask_app.config, {"LDAP_SUPERUSER_FILTER": "(objectClass=*)", "SUPER_USERS": []}
        ),
        patch("features.QUOTA_MANAGEMENT", True),
        patch("features.SUPER_USERS", True),
        patch(
            "workers.quotaregistrysizeworker.QuotaRegistrySizeWorker", MagicMock()
        ) as mock_calculate_registry_size,
        patch("workers.quotaregistrysizeworker.time.sleep", side_effect=_EscapeLoop),
        patch("logging.config.fileConfig", MagicMock()),
    ):
        main()

    mock_calculate_registry_size.assert_called()
