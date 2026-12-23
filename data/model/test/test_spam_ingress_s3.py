import hashlib
import io
import json
import os
import time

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
    return json.dumps(artifact).encode("utf-8")


def _checksum(content, key="classifier.json"):
    return f"{hashlib.sha256(content).hexdigest()}  {key}\n".encode("utf-8")


class FakeS3:
    def __init__(
        self,
        artifact_bytes=None,
        checksum_bytes=None,
        etag='"etag-1"',
        head_error=None,
        head_length=None,
        if_match_error=None,
    ):
        self.artifact_bytes = artifact_bytes
        self.checksum_bytes = checksum_bytes
        self.etag = etag
        self.head_error = head_error
        self.head_length = head_length
        self.if_match_error = if_match_error
        self.head_calls = 0
        self.get_calls = 0
        self.if_match_values = []

    def head_object(self, Bucket, Key):
        self.head_calls += 1
        if self.head_error:
            raise self.head_error
        length = self.head_length
        if length is None:
            length = len(self.artifact_bytes or b"")
        return {"ETag": self.etag, "ContentLength": length}

    def get_object(self, Bucket, Key, **kwargs):
        self.get_calls += 1
        if_match = kwargs.get("IfMatch")
        if if_match is not None:
            self.if_match_values.append(if_match)
            if self.if_match_error:
                raise self.if_match_error
        if Key.endswith(".sha256"):
            return {"Body": io.BytesIO(self.checksum_bytes)}
        return {"Body": io.BytesIO(self.artifact_bytes)}


SPAM_CONTEXT = spam_ingress.SpamIngressContext(
    namespace="devtable",
    repository="spamrepo",
    description="casino casino bonus https://spam.example",
    visibility="public",
    action="create",
)


def _s3_config():
    return {
        "SPAM_DETECTION_CLASSIFIER_S3_URI": "s3://bucket/spam-detection/promoted/classifier.json",
        "SPAM_DETECTION_CLASSIFIER_PATH": None,
    }


@pytest.fixture(autouse=True)
def _isolated_cache(tmp_path, monkeypatch):
    monkeypatch.setattr(spam_ingress, "CACHE_PATH", str(tmp_path / "classifier.json"))
    monkeypatch.setattr(spam_ingress, "REFRESH_SECONDS", 3600)
    spam_ingress.clear_classifier_cache()


def test_s3_refresh_downloads_artifact_and_checksum(monkeypatch):
    artifact_bytes = _artifact()
    fake = FakeS3(artifact_bytes, _checksum(artifact_bytes))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert not decision.allowed
    assert decision.classifier_version == "test-v1"
    assert fake.get_calls == 2
    assert fake.if_match_values == ['"etag-1"']
    with open(spam_ingress.CACHE_PATH, "rb") as cache_file:
        assert cache_file.read() == artifact_bytes


def test_s3_precondition_failure_keeps_cached_artifact(monkeypatch):
    cached_bytes = _artifact()
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(cached_bytes)
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump({"etag": "etag-old", "checked_at": 0, "version": "test-v1"}, metadata_file)

    replacement_bytes = _artifact(version="test-v2")
    fake = FakeS3(
        replacement_bytes,
        _checksum(replacement_bytes),
        etag='"etag-new"',
        if_match_error=RuntimeError("PreconditionFailed"),
    )
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert not decision.allowed
    assert decision.classifier_version == "test-v1"
    assert fake.if_match_values == ['"etag-new"']
    with open(spam_ingress.CACHE_PATH, "rb") as cache_file:
        assert cache_file.read() == cached_bytes


def test_s3_corrupt_cache_uses_in_image_fallback(monkeypatch, tmp_path):
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(b"{not json")

    fallback_path = tmp_path / "image-classifier.json"
    fallback_path.write_bytes(_artifact())

    fake = FakeS3(head_error=RuntimeError("boom"))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    config = _s3_config()
    config["SPAM_DETECTION_CLASSIFIER_PATH"] = str(fallback_path)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, config)

    assert not decision.allowed
    assert decision.classifier_version == "test-v1"


def test_s3_schema_invalid_cache_is_invalidated(monkeypatch):
    invalid_artifact = json.loads(_artifact())
    del invalid_artifact["training_corpus_version"]
    invalid_bytes = json.dumps(invalid_artifact).encode("utf-8")
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(invalid_bytes)
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump(
            {
                "etag": "etag-1",
                "checked_at": time.time(),
                "last_result": "success",
                "sha256": hashlib.sha256(invalid_bytes).hexdigest(),
                "version": "test-v1",
            },
            metadata_file,
        )

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    with open(f"{spam_ingress.CACHE_PATH}.meta", encoding="utf-8") as metadata_file:
        metadata = json.load(metadata_file)
    assert metadata["last_result"] == "failure"
    assert metadata["etag"] is None
    assert metadata["sha256"] is None


def test_version_metric_reflects_loaded_classifier_not_cache_metadata(monkeypatch, tmp_path):
    # Corrupt cache whose metadata claims a different version than the
    # in-image fallback that actually serves the request.
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(b"{not json")
    now = time.time()
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump(
            {
                "etag": "etag-1",
                "checked_at": now,
                "verified_at": now,
                "last_result": "success",
                "version": "cache-version",
            },
            metadata_file,
        )

    fallback_path = tmp_path / "image-classifier.json"
    fallback_path.write_bytes(_artifact())

    fake = FakeS3(head_error=RuntimeError("boom"))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    config = _s3_config()
    config["SPAM_DETECTION_CLASSIFIER_PATH"] = str(fallback_path)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, config)

    from prometheus_client import REGISTRY

    assert decision.classifier_version == "test-v1"
    assert (
        REGISTRY.get_sample_value("quay_spam_classifier_version_info", {"version": "test-v1"})
        == 1.0
    )


def test_s3_refresh_skips_download_when_etag_is_unchanged(monkeypatch, tmp_path):
    artifact_bytes = _artifact()
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(artifact_bytes)
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump(
            {
                "etag": "etag-1",
                "checked_at": 0,
                "sha256": hashlib.sha256(artifact_bytes).hexdigest(),
                "version": "test-v1",
            },
            metadata_file,
        )

    fake = FakeS3(artifact_bytes, _checksum(artifact_bytes), etag='"etag-1"')
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert not decision.allowed
    assert fake.head_calls == 1
    assert fake.get_calls == 0


def test_s3_refresh_within_interval_does_not_call_s3(monkeypatch):
    artifact_bytes = _artifact()
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(artifact_bytes)
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump(
            {"etag": "etag-1", "checked_at": time.time(), "version": "test-v1"}, metadata_file
        )

    calls = []

    def fail_client(config):
        calls.append(config)
        raise RuntimeError("S3 must not be called while the cache is fresh")

    monkeypatch.setattr(spam_ingress, "_s3_client", fail_client)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert not decision.allowed
    assert calls == []


def test_s3_failure_is_throttled_between_attempts(monkeypatch):
    cached_bytes = _artifact()
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(cached_bytes)

    fake = FakeS3(head_error=RuntimeError("boom"))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    first = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())
    second = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert not first.allowed
    assert not second.allowed
    assert fake.head_calls == 1


def test_s3_invalid_classifier_keeps_cached_artifact(monkeypatch):
    cached_bytes = _artifact()
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(cached_bytes)
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump({"etag": "etag-old", "checked_at": 0, "version": "test-v1"}, metadata_file)

    replacement_bytes = _artifact(
        version="test-v2",
        feature_config={"token_pattern": "(a+)+", "include_repository_name": False},
    )
    fake = FakeS3(replacement_bytes, _checksum(replacement_bytes))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert not decision.allowed
    assert decision.classifier_version == "test-v1"
    with open(spam_ingress.CACHE_PATH, "rb") as cache_file:
        assert cache_file.read() == cached_bytes


def test_s3_corrupt_cache_preserves_failure_backoff(monkeypatch):
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(b"{not json")

    fake = FakeS3(head_error=RuntimeError("boom"))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())
    head_calls = fake.head_calls

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert fake.head_calls == head_calls


def test_s3_invalid_token_counts_keep_cached_artifact(monkeypatch):
    cached_bytes = _artifact()
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(cached_bytes)
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump({"etag": "etag-old", "checked_at": 0, "version": "test-v1"}, metadata_file)

    replacement_bytes = _artifact(version="test-v2", token_spam_counts={"casino": -1})
    fake = FakeS3(replacement_bytes, _checksum(replacement_bytes))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert not decision.allowed
    assert decision.classifier_version == "test-v1"
    with open(spam_ingress.CACHE_PATH, "rb") as cache_file:
        assert cache_file.read() == cached_bytes


def test_s3_unchanged_etag_with_mismatched_cache_redownloads(monkeypatch):
    old_bytes = _artifact()
    new_bytes = _artifact(version="test-v2")
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(new_bytes)
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump(
            {
                "etag": "etag-1",
                "checked_at": 0,
                "verified_at": 0,
                "last_result": "success",
                "sha256": hashlib.sha256(old_bytes).hexdigest(),
                "version": "test-v1",
            },
            metadata_file,
        )

    fake = FakeS3(old_bytes, _checksum(old_bytes), etag='"etag-1"')
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert decision.classifier_version == "test-v1"
    assert fake.get_calls == 2
    with open(spam_ingress.CACHE_PATH, "rb") as cache_file:
        assert cache_file.read() == old_bytes


def test_s3_body_read_is_bounded_by_max_bytes(monkeypatch):
    artifact_bytes = _artifact()
    fake = FakeS3(artifact_bytes, _checksum(artifact_bytes), head_length=1)
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)
    monkeypatch.setattr(spam_ingress, "MAX_ARTIFACT_BYTES", 10)

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert not os.path.exists(spam_ingress.CACHE_PATH)


def test_s3_configured_checksum_pin_keeps_cached_artifact(monkeypatch):
    cached_bytes = _artifact()
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(cached_bytes)
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump({"etag": "etag-old", "checked_at": 0, "version": "test-v1"}, metadata_file)

    replacement_bytes = _artifact(version="test-v2")
    fake = FakeS3(replacement_bytes, _checksum(replacement_bytes))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    config = _s3_config()
    config["SPAM_DETECTION_CLASSIFIER_SHA256"] = hashlib.sha256(cached_bytes).hexdigest()

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, config)

    assert not decision.allowed
    assert decision.classifier_version == "test-v1"
    with open(spam_ingress.CACHE_PATH, "rb") as cache_file:
        assert cache_file.read() == cached_bytes


def test_s3_checksum_mismatch_keeps_cached_artifact(monkeypatch):
    cached_bytes = _artifact()
    with open(spam_ingress.CACHE_PATH, "wb") as cache_file:
        cache_file.write(cached_bytes)
    with open(f"{spam_ingress.CACHE_PATH}.meta", "w", encoding="utf-8") as metadata_file:
        json.dump({"etag": "etag-old", "checked_at": 0, "version": "test-v1"}, metadata_file)

    replacement_bytes = _artifact(version="test-v2", token_spam_counts={"casino": 1})
    fake = FakeS3(replacement_bytes, _checksum(b"other content"))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())

    assert not decision.allowed
    assert decision.classifier_version == "test-v1"
    with open(spam_ingress.CACHE_PATH, "rb") as cache_file:
        assert cache_file.read() == cached_bytes


def test_s3_unavailable_without_cache_raises_unavailable(monkeypatch):
    fake = FakeS3(head_error=RuntimeError("boom"))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())


def test_s3_refresh_falls_back_to_image_artifact(monkeypatch, tmp_path):
    fallback_path = tmp_path / "image-classifier.json"
    fallback_bytes = _artifact()
    fallback_path.write_bytes(fallback_bytes)

    fake = FakeS3(head_error=RuntimeError("boom"))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    config = _s3_config()
    config["SPAM_DETECTION_CLASSIFIER_PATH"] = str(fallback_path)

    decision = spam_ingress.evaluate_description(SPAM_CONTEXT, config)

    assert not decision.allowed
    assert decision.classifier_version == "test-v1"


def test_s3_refresh_rejects_oversized_artifact(monkeypatch):
    artifact_bytes = _artifact()
    fake = FakeS3(artifact_bytes, _checksum(artifact_bytes))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)
    monkeypatch.setattr(spam_ingress, "MAX_ARTIFACT_BYTES", 10)

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(SPAM_CONTEXT, _s3_config())


def test_invalid_s3_uri_raises_unavailable(monkeypatch):
    fake = FakeS3(_artifact(), _checksum(_artifact()))
    monkeypatch.setattr(spam_ingress, "_s3_client", lambda config: fake)

    config = _s3_config()
    config["SPAM_DETECTION_CLASSIFIER_S3_URI"] = "https://bucket/classifier.json"

    with pytest.raises(spam_ingress.SpamIngressUnavailable):
        spam_ingress.evaluate_description(SPAM_CONTEXT, config)
