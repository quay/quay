import pytest

import features
from config import DefaultConfig


@pytest.fixture
def restore_features():
    """Snapshot the global feature state and restore it after the test."""
    saved_registry = dict(features._FEATURES)

    yield

    for name in set(features._FEATURES) - set(saved_registry):
        delattr(features, name)
    features._FEATURES.clear()
    features._FEATURES.update(saved_registry)
    for name, value in saved_registry.items():
        setattr(features, name, value)


def test_sha512_digests_default_is_false():
    assert DefaultConfig.FEATURE_SHA512_DIGESTS is False


def test_sha512_digests_feature_is_disabled_by_default(restore_features):
    default_config = {
        key: getattr(DefaultConfig, key) for key in dir(DefaultConfig) if key.isupper()
    }

    features.import_features(default_config)

    assert "SHA512_DIGESTS" in features.get_features()
    assert not features.SHA512_DIGESTS
