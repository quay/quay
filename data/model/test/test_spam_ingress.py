import hashlib
import json

import pytest

from data.model import spam_ingress


def _artifact(**overrides):
    artifact = {
        "version": "test-v1",
        "training_corpus_version": "2-test",
        "spam_prior": 0.5,
        "ham_prior": 0.5,
        "token_spam_counts": {"casino": 100},
        "token_ham_counts": {"project": 100},
        "spam_token_total": 100,
        "ham_token_total": 100,
        "vocabulary_size": 2,
        "smoothing": 1.0,
        "ingress_threshold": 0.9,
        "ingress_thresholds": {"public": 0.9, "private": 0.98},
        "feature_config": {
            "token_pattern": spam_ingress.DEFAULT_TOKEN_PATTERN,
            "include_repository_name": False,
        },
        "training_metrics": {
            "example_count": 2,
            "spam_examples": 1,
            "ham_examples": 1,
            "validation_status": "not_available",
        },
    }
    artifact.update(overrides)
    return artifact


def _write_artifact(tmp_path, artifact):
    artifact_path = tmp_path / "classifier.json"
    artifact_bytes = json.dumps(artifact).encode("utf-8")
    artifact_path.write_bytes(artifact_bytes)
    return artifact_path, hashlib.sha256(artifact_bytes).hexdigest()


def test_bayesian_classifier_rejects_matching_spam_artifact(tmp_path):
    spam_ingress.clear_classifier_cache()
    artifact_path, artifact_sha = _write_artifact(
        tmp_path,
        _artifact(),
    )
    context = spam_ingress.SpamIngressContext(
        namespace="devtable",
        repository="spamrepo",
        description="casino casino bonus https://spam.example",
        visibility="public",
        action="create",
    )

    decision = spam_ingress.evaluate_description(
        context,
        {
            "SPAM_DETECTION_CLASSIFIER_PATH": str(artifact_path),
            "SPAM_DETECTION_CLASSIFIER_VERSION": "test-v1",
            "SPAM_DETECTION_CLASSIFIER_SHA256": artifact_sha,
        },
    )

    assert not decision.allowed
    assert decision.score > 0.9
    assert decision.classifier_version == "test-v1"


def test_windowed_scoring_prevents_link_padding_from_diluting_spam(tmp_path):
    spam_ingress.clear_classifier_cache()
    artifact_path, artifact_sha = _write_artifact(tmp_path, _artifact())
    context = spam_ingress.SpamIngressContext(
        namespace="devtable",
        repository="spamrepo",
        description="casino " * 128 + "project " * 512 + "https://spam.example",
        visibility="public",
        action="create",
    )

    decision = spam_ingress.evaluate_description(
        context,
        {
            "SPAM_DETECTION_CLASSIFIER_PATH": str(artifact_path),
            "SPAM_DETECTION_CLASSIFIER_SHA256": artifact_sha,
        },
    )

    assert not decision.allowed
    assert decision.score > 0.99


@pytest.mark.parametrize(
    "feature_config",
    [
        {"classification_window_tokens": 0},
        {"classification_window_tokens": 64, "classification_window_stride": 65},
        {"classification_window_tokens": 4097},
    ],
)
def test_invalid_classification_window_config_raises_unavailable(feature_config):
    configured = {
        "token_pattern": spam_ingress.DEFAULT_TOKEN_PATTERN,
        "include_repository_name": False,
        **feature_config,
    }

    with pytest.raises(spam_ingress.SpamIngressUnavailable, match="classification_window"):
        spam_ingress.BayesianSpamClassifier(_artifact(feature_config=configured))


def test_classifier_version_mismatch_raises_unavailable(tmp_path):
    spam_ingress.clear_classifier_cache()
    artifact_path, artifact_sha = _write_artifact(
        tmp_path,
        _artifact(),
    )
    context = spam_ingress.SpamIngressContext(
        namespace="devtable",
        repository="spamrepo",
        description="casino https://spam.example",
    )

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(
            context,
            {
                "SPAM_DETECTION_CLASSIFIER_PATH": str(artifact_path),
                "SPAM_DETECTION_CLASSIFIER_VERSION": "other-version",
                "SPAM_DETECTION_CLASSIFIER_SHA256": artifact_sha,
            },
        )


def test_classifier_checksum_mismatch_raises_unavailable(tmp_path):
    spam_ingress.clear_classifier_cache()
    artifact_path, _ = _write_artifact(
        tmp_path,
        _artifact(),
    )
    context = spam_ingress.SpamIngressContext(
        namespace="devtable",
        repository="spamrepo",
        description="casino https://spam.example",
    )

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(
            context,
            {
                "SPAM_DETECTION_CLASSIFIER_PATH": str(artifact_path),
                "SPAM_DETECTION_CLASSIFIER_SHA256": "0" * 64,
            },
        )


def test_custom_token_pattern_raises_unavailable(tmp_path):
    spam_ingress.clear_classifier_cache()
    artifact_path, artifact_sha = _write_artifact(
        tmp_path,
        _artifact(feature_config={"token_pattern": "(a+)+", "include_repository_name": False}),
    )
    context = spam_ingress.SpamIngressContext(
        namespace="devtable",
        repository="spamrepo",
        description="casino https://spam.example",
    )

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(
            context,
            {
                "SPAM_DETECTION_CLASSIFIER_PATH": str(artifact_path),
                "SPAM_DETECTION_CLASSIFIER_SHA256": artifact_sha,
            },
        )


def test_missing_required_artifact_field_raises_unavailable(tmp_path):
    spam_ingress.clear_classifier_cache()
    artifact = _artifact()
    del artifact["training_corpus_version"]
    artifact_path, artifact_sha = _write_artifact(tmp_path, artifact)
    context = spam_ingress.SpamIngressContext(
        namespace="devtable",
        repository="spamrepo",
        description="casino https://spam.example",
    )

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(
            context,
            {
                "SPAM_DETECTION_CLASSIFIER_PATH": str(artifact_path),
                "SPAM_DETECTION_CLASSIFIER_SHA256": artifact_sha,
            },
        )


def test_integral_float_artifact_counts_are_normalized():
    classifier = spam_ingress.BayesianSpamClassifier(
        _artifact(
            spam_token_total=100.0,
            ham_token_total=100.0,
            vocabulary_size=2.0,
        )
    )

    assert classifier._spam_total == 100
    assert classifier._ham_total == 100
    assert classifier._vocabulary_size == 2


@pytest.mark.parametrize("value", [1.5, True])
def test_non_integral_artifact_counts_raise_unavailable(value):
    with pytest.raises(spam_ingress.SpamIngressUnavailable, match="must be an integer"):
        spam_ingress.BayesianSpamClassifier(_artifact(spam_token_total=value))


@pytest.mark.parametrize(
    "overrides",
    [
        {"spam_prior": float("nan")},
        {"spam_prior": float("inf")},
        {"ham_prior": float("nan")},
        {"ham_prior": -1},
        {"smoothing": True},
        {"smoothing": float("nan")},
        {"ingress_threshold": float("nan")},
        {"ingress_threshold": float("inf")},
        {"ingress_threshold": 1.5},
        {"ingress_thresholds": {"public": float("inf")}},
        {"ingress_thresholds": {"public": True}},
        {"ingress_thresholds": {"public": 1.5}},
        # Ints beyond the float range overflow math.isfinite; they must be
        # rejected as invalid rather than raising OverflowError.
        {"spam_prior": 10**400},
        {"ingress_threshold": 10**400},
        {"ingress_thresholds": {"public": 10**400}},
        {"token_spam_counts": {"casino": 10**400}},
        {"spam_token_total": 10**400},
        {"ham_token_total": 10**400},
        {"vocabulary_size": 10**400},
        # Finite-but-oversized values that overflow the normalization
        # denominators to infinity.
        {"smoothing": 1e308},
        # A finite huge count plus a finite huge smoothing overflows the
        # per-token numerator to infinity (which would produce NaN scores),
        # while the denominators stay finite.
        {"token_spam_counts": {"casino": 1.7e308}, "smoothing": 8.9e307},
        {"token_ham_counts": {"project": 1.7e308}, "smoothing": 8.9e307},
        # A token count above its class total is logically inconsistent.
        {"token_spam_counts": {"casino": 101}},
        {"token_ham_counts": {"project": 101}},
    ],
)
def test_non_finite_or_out_of_range_numeric_config_raises_unavailable(overrides):
    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.BayesianSpamClassifier(_artifact(**overrides))


def test_high_scoring_description_without_hyperlink_is_allowed():
    context = spam_ingress.SpamIngressContext(
        namespace="devtable",
        repository="spamrepo",
        description="casino casino bonus",
        visibility="public",
        action="create",
    )

    decision = spam_ingress.evaluate_description(context, {})

    assert decision.allowed
    assert decision.score is None
    assert decision.reason == "hyperlink_required"


def test_visibility_specific_thresholds_change_decision(tmp_path):
    spam_ingress.clear_classifier_cache()
    artifact_path, artifact_sha = _write_artifact(
        tmp_path,
        _artifact(
            token_spam_counts={"borderline": 19},
            token_ham_counts={"borderline": 1},
            spam_token_total=100,
            ham_token_total=100,
            vocabulary_size=1,
        ),
    )
    config = {
        "SPAM_DETECTION_CLASSIFIER_PATH": str(artifact_path),
        "SPAM_DETECTION_CLASSIFIER_SHA256": artifact_sha,
    }

    public = spam_ingress.evaluate_description(
        spam_ingress.SpamIngressContext(
            namespace="devtable",
            repository="spamrepo",
            description="borderline https://spam.example",
            visibility="public",
        ),
        config,
    )
    private = spam_ingress.evaluate_description(
        spam_ingress.SpamIngressContext(
            namespace="devtable",
            repository="spamrepo",
            description="borderline https://spam.example",
            visibility="private",
        ),
        config,
    )

    assert not public.allowed
    assert private.allowed
    assert public.score == private.score


def test_repository_name_can_contribute_to_classification(tmp_path):
    spam_ingress.clear_classifier_cache()
    artifact_path, artifact_sha = _write_artifact(
        tmp_path,
        _artifact(
            feature_config={
                "token_pattern": spam_ingress.DEFAULT_TOKEN_PATTERN,
                "include_repository_name": True,
            }
        ),
    )

    decision = spam_ingress.evaluate_description(
        spam_ingress.SpamIngressContext(
            namespace="devtable",
            repository="casino",
            description="https://spam.example",
            visibility="public",
        ),
        {
            "SPAM_DETECTION_CLASSIFIER_PATH": str(artifact_path),
            "SPAM_DETECTION_CLASSIFIER_SHA256": artifact_sha,
        },
    )

    assert not decision.allowed
