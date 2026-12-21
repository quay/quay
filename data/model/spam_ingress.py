import fcntl
import hashlib
import json
import logging
import math
import os
import re
import tempfile
import time
from dataclasses import dataclass
from typing import Dict, Optional, Tuple

from util.metrics.prometheus import (
    spam_classifier_last_verified,
    spam_classifier_refresh,
    spam_classifier_version_info,
)

logger = logging.getLogger(__name__)

DEFAULT_INGRESS_THRESHOLD = 0.9
DEFAULT_TOKEN_PATTERN = r"[a-z0-9][a-z0-9_-]*"
DEFAULT_CLASSIFICATION_WINDOW_TOKENS = 128
DEFAULT_CLASSIFICATION_WINDOW_STRIDE = 64
MAX_CLASSIFICATION_WINDOW_TOKENS = 4096
DEFAULT_S3_REGION = "us-east-1"
REFRESH_SECONDS = 3600
FAILURE_RETRY_SECONDS = 60
CACHE_PATH = "/tmp/spam-detection/classifier.json"
MAX_ARTIFACT_BYTES = 25 * 1024 * 1024
CHECKSUM_MAX_BYTES = 4096
S3_CONNECT_TIMEOUT_SECONDS = 3
S3_READ_TIMEOUT_SECONDS = 5
HYPERLINK_PATTERN = re.compile(r"\bhttps?://[^\s<>()]+", re.IGNORECASE)
REQUIRED_ARTIFACT_FIELDS = {
    "version": str,
    "training_corpus_version": str,
    "spam_prior": (int, float),
    "ham_prior": (int, float),
    "token_spam_counts": dict,
    "token_ham_counts": dict,
    "spam_token_total": (int, float),
    "ham_token_total": (int, float),
    "vocabulary_size": (int, float),
    "smoothing": (int, float),
    "ingress_threshold": (int, float),
    "ingress_thresholds": dict,
    "feature_config": dict,
    "training_metrics": dict,
}
ARTIFACT_INTEGER_FIELDS = ("spam_token_total", "ham_token_total", "vocabulary_size")


class SpamIngressUnavailable(Exception):
    """
    Raised when the local classifier cannot be loaded or evaluated.
    """


@dataclass(frozen=True)
class SpamIngressContext:
    namespace: str
    repository: str
    description: str
    visibility: Optional[str] = None
    action: Optional[str] = None


@dataclass(frozen=True)
class SpamIngressDecision:
    allowed: bool
    score: Optional[float] = None
    reason: Optional[str] = None
    classifier_version: Optional[str] = None


class BayesianSpamClassifier:
    def __init__(self, artifact):
        _validate_artifact_schema(artifact)
        self._artifact = artifact
        self.version = artifact.get("version")
        self._spam_counts = artifact.get("token_spam_counts") or {}
        self._ham_counts = artifact.get("token_ham_counts") or {}
        self._spam_total = int(artifact["spam_token_total"])
        self._ham_total = int(artifact["ham_token_total"])
        self._vocabulary_size = int(artifact["vocabulary_size"])
        self._smoothing = float(artifact.get("smoothing", 1.0))
        self._spam_prior = float(artifact.get("spam_prior", 0.5))
        self._ham_prior = float(artifact.get("ham_prior", 0.5))
        self._threshold = float(artifact.get("ingress_threshold", DEFAULT_INGRESS_THRESHOLD))
        self._thresholds = artifact.get("ingress_thresholds") or {}
        feature_config = artifact.get("feature_config") or {}
        token_pattern = feature_config.get("token_pattern", DEFAULT_TOKEN_PATTERN)
        if token_pattern != DEFAULT_TOKEN_PATTERN:
            raise SpamIngressUnavailable("Custom spam classifier token patterns are not supported")
        self._token_pattern = re.compile(token_pattern, re.IGNORECASE)
        self._include_repository_name = feature_config.get("include_repository_name", False)
        self._window_tokens = _feature_config_int(
            feature_config,
            "classification_window_tokens",
            DEFAULT_CLASSIFICATION_WINDOW_TOKENS,
        )
        self._window_stride = _feature_config_int(
            feature_config,
            "classification_window_stride",
            DEFAULT_CLASSIFICATION_WINDOW_STRIDE,
        )
        if self._window_tokens > MAX_CLASSIFICATION_WINDOW_TOKENS:
            raise SpamIngressUnavailable(
                f"classification_window_tokens must be {MAX_CLASSIFICATION_WINDOW_TOKENS} or fewer"
            )
        if self._window_stride > self._window_tokens:
            raise SpamIngressUnavailable(
                "classification_window_stride must not exceed classification_window_tokens"
            )

        if self._spam_prior <= 0 or self._ham_prior <= 0:
            raise SpamIngressUnavailable("Classifier priors must be greater than zero")
        if self._smoothing <= 0:
            raise SpamIngressUnavailable("Classifier smoothing must be greater than zero")

        # A finite-but-oversized smoothing or token total can overflow the
        # normalization denominators to infinity, which would surface as a
        # math domain error during classification instead of an invalid
        # artifact.
        spam_denominator = self._spam_total + self._smoothing * self._vocabulary_size
        ham_denominator = self._ham_total + self._smoothing * self._vocabulary_size
        if (
            not _is_finite(spam_denominator)
            or not _is_finite(ham_denominator)
            or spam_denominator <= 0
            or ham_denominator <= 0
        ):
            raise SpamIngressUnavailable(
                "Classifier normalization denominators must be finite and positive"
            )

    def classify(self, context):
        tokens = self._tokens(context)
        spam_score = max(
            self._posterior_spam_probability(window)
            for _, window in self._classification_windows(tokens)
        )
        threshold = self._threshold_for_visibility(context.visibility)
        allowed = spam_score < threshold

        return SpamIngressDecision(
            allowed=allowed,
            score=spam_score,
            reason="score_below_threshold" if allowed else "score_exceeded_threshold",
            classifier_version=self.version,
        )

    def _tokens(self, context):
        text = context.description or ""
        if self._include_repository_name:
            text = " ".join([text, context.repository or ""])
        return [match.group(0).lower() for match in self._token_pattern.finditer(text)]

    def _posterior_spam_probability(self, tokens):
        log_spam = math.log(self._spam_prior)
        log_ham = math.log(self._ham_prior)
        spam_denominator = self._spam_total + self._smoothing * self._vocabulary_size
        ham_denominator = self._ham_total + self._smoothing * self._vocabulary_size
        # Log the numerator and denominator separately: dividing first can
        # underflow the ratio to zero (or overflow it) for extreme but valid
        # configurations, which raises a math domain error below.
        log_spam_denominator = math.log(spam_denominator)
        log_ham_denominator = math.log(ham_denominator)

        for token in tokens:
            spam_count = self._spam_counts.get(token, 0)
            ham_count = self._ham_counts.get(token, 0)
            log_spam += math.log(spam_count + self._smoothing) - log_spam_denominator
            log_ham += math.log(ham_count + self._smoothing) - log_ham_denominator

        if log_spam >= log_ham:
            return 1 / (1 + math.exp(log_ham - log_spam))
        return math.exp(log_spam - log_ham) / (1 + math.exp(log_spam - log_ham))

    def _classification_windows(self, tokens):
        if len(tokens) <= self._window_tokens:
            return [(0, tokens)]

        last_start = len(tokens) - self._window_tokens
        starts = list(range(0, last_start + 1, self._window_stride))
        if starts[-1] != last_start:
            starts.append(last_start)
        return [(start, tokens[start : start + self._window_tokens]) for start in starts]

    def _threshold_for_visibility(self, visibility):
        if visibility and visibility in self._thresholds:
            return float(self._thresholds[visibility])
        return self._threshold


def _validate_artifact_schema(artifact):
    for field, expected_type in REQUIRED_ARTIFACT_FIELDS.items():
        if field not in artifact:
            raise SpamIngressUnavailable(
                f"Spam classifier artifact missing required field: {field}"
            )
        if not isinstance(artifact[field], expected_type):
            raise SpamIngressUnavailable(
                f"Spam classifier artifact field has invalid type: {field}"
            )

    for field in ARTIFACT_INTEGER_FIELDS:
        value = artifact[field]
        if (
            isinstance(value, bool)
            or not _is_finite(value)
            or (isinstance(value, float) and not value.is_integer())
        ):
            raise SpamIngressUnavailable(
                f"Spam classifier artifact field must be an integer: {field}"
            )

    if artifact["spam_token_total"] < 0 or artifact["ham_token_total"] < 0:
        raise SpamIngressUnavailable("Classifier token totals must be non-negative")
    if artifact["vocabulary_size"] <= 0:
        raise SpamIngressUnavailable("Classifier vocabulary size must be greater than zero")

    # json.loads accepts NaN and Infinity, and booleans pass the (int, float)
    # type checks above, so reject them explicitly: a non-finite prior,
    # smoothing, or threshold can silently block or allow every description.
    for field in ("spam_prior", "ham_prior", "smoothing"):
        value = artifact[field]
        if isinstance(value, bool) or not _is_finite(value) or value <= 0:
            raise SpamIngressUnavailable(
                f"Spam classifier artifact field must be a finite number "
                f"greater than zero: {field}"
            )

    _validate_threshold(artifact["ingress_threshold"], "ingress_threshold")
    for visibility, threshold in artifact["ingress_thresholds"].items():
        _validate_threshold(threshold, f"ingress_thresholds.{visibility}")

    for field, total_field in (
        ("token_spam_counts", "spam_token_total"),
        ("token_ham_counts", "ham_token_total"),
    ):
        total = artifact[total_field]
        for token, count in artifact[field].items():
            # count + smoothing is computed per token during classification;
            # reject counts whose numerator overflows to infinity, which
            # would produce inf logits and NaN scores. A count above the
            # class total is logically inconsistent and biases the score.
            if (
                isinstance(count, bool)
                or not isinstance(count, (int, float))
                or not _is_finite(count)
                or count < 0
                or not _is_finite(count + float(artifact["smoothing"]))
                or count > total
            ):
                raise SpamIngressUnavailable(
                    f"Spam classifier artifact has invalid token counts in {field}"
                    f" (token {token!r} exceeds {total_field})"
                )


def _is_finite(value):
    """Overflow-safe finiteness check; ints beyond the float range are not finite."""
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def _validate_threshold(value, name):
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not _is_finite(value)
        or not 0 <= float(value) <= 1
    ):
        raise SpamIngressUnavailable(
            f"Spam classifier artifact {name} must be a number between 0 and 1"
        )


def _feature_config_int(feature_config, field, default):
    value = feature_config.get(field, default)
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise SpamIngressUnavailable(f"{field} must be a positive integer")
    return value


_CLASSIFIER_CACHE: Dict[Tuple[str, int, int], BayesianSpamClassifier] = {}
_LAST_PUBLISHED_VERSION: Optional[str] = None


def clear_classifier_cache():
    _CLASSIFIER_CACHE.clear()


def evaluate_description(context, config):
    if not HYPERLINK_PATTERN.search(context.description or ""):
        return SpamIngressDecision(
            allowed=True,
            reason="hyperlink_required",
        )
    classifier = _get_classifier(config)
    return classifier.classify(context)


def _get_classifier(config):
    paths = _classifier_paths(config)
    if not paths:
        raise SpamIngressUnavailable("SPAM_DETECTION_CLASSIFIER_PATH is not configured")

    last_error = None
    for path in paths:
        try:
            classifier = _load_classifier(config, path)
        except SpamIngressUnavailable as exc:
            last_error = exc
            continue
        _publish_loaded_version(classifier.version)
        return classifier
    raise last_error or SpamIngressUnavailable("Unable to read spam classifier artifact")


def _classifier_paths(config):
    """
    Return the local paths to try, in order.

    When SPAM_DETECTION_CLASSIFIER_S3_URI is configured, the promoted artifact is
    refreshed into CACHE_PATH at most once per REFRESH_SECONDS. Refresh failures
    never discard a previously cached artifact. The in-image path is tried after
    the cache so a corrupt or unreadable cache does not disable classification
    while a valid in-image artifact exists.
    """
    fallback_path = config.get("SPAM_DETECTION_CLASSIFIER_PATH")
    s3_uri = config.get("SPAM_DETECTION_CLASSIFIER_S3_URI")
    if not s3_uri:
        return [fallback_path] if fallback_path else []

    cache_path = CACHE_PATH
    _refresh_classifier_cache(config, s3_uri, cache_path)

    paths = []
    if os.path.exists(cache_path):
        paths.append(cache_path)
    if fallback_path and fallback_path != cache_path and os.path.exists(fallback_path):
        if not paths:
            logger.warning(
                "Using in-image spam classifier artifact %s because %s could not be refreshed",
                fallback_path,
                s3_uri,
            )
        paths.append(fallback_path)
    if not paths:
        paths.append(cache_path)
    return paths


def _load_classifier(config, path):
    try:
        stat = os.stat(path)
    except OSError as exc:
        raise SpamIngressUnavailable("Unable to read spam classifier artifact") from exc

    cache_key = (path, stat.st_mtime_ns, stat.st_size)
    cached = _CLASSIFIER_CACHE.get(cache_key)
    if cached is not None:
        return cached

    artifact_bytes = _read_and_verify_artifact(path, config)
    try:
        artifact = json.loads(artifact_bytes.decode("utf-8"))
        if not isinstance(artifact, dict):
            raise ValueError("artifact must be a JSON object")
        classifier = BayesianSpamClassifier(artifact)
    except SpamIngressUnavailable:
        _invalidate_cached_artifact(config, path)
        raise
    except (TypeError, ValueError, re.error) as exc:
        _invalidate_cached_artifact(config, path)
        raise SpamIngressUnavailable("Invalid spam classifier artifact") from exc

    expected_version = config.get("SPAM_DETECTION_CLASSIFIER_VERSION")
    if expected_version and classifier.version != expected_version:
        raise SpamIngressUnavailable("Spam classifier artifact version mismatch")

    _CLASSIFIER_CACHE.clear()
    _CLASSIFIER_CACHE[cache_key] = classifier
    return classifier


def _refresh_classifier_cache(config, s3_uri, cache_path):
    now = time.time()
    metadata = _read_cache_metadata(cache_path)
    if not _refresh_is_due(cache_path, metadata, now):
        _publish_artifact_metrics(metadata)
        return

    lock_file = _acquire_refresh_lock(cache_path)
    if lock_file is None:
        # Another worker in this pod is refreshing; keep serving the current file.
        _publish_artifact_metrics(metadata)
        return

    try:
        now = time.time()
        metadata = _read_cache_metadata(cache_path)
        if not _refresh_is_due(cache_path, metadata, now):
            _publish_artifact_metrics(metadata)
            return
        _download_classifier(config, s3_uri, cache_path)
    except SpamIngressUnavailable as exc:
        _record_refresh_failure(cache_path)
        spam_classifier_refresh.labels(result="failure").inc()
        logger.warning("Unable to refresh spam classifier artifact from %s: %s", s3_uri, exc)
    except Exception:
        _record_refresh_failure(cache_path)
        spam_classifier_refresh.labels(result="failure").inc()
        logger.exception("Unexpected error refreshing spam classifier artifact from %s", s3_uri)
    finally:
        _release_refresh_lock(lock_file)


def _refresh_is_due(cache_path, metadata, now):
    if not metadata:
        return True
    checked_at = metadata.get("checked_at", 0)
    if metadata.get("last_result") == "failure":
        return now - checked_at >= FAILURE_RETRY_SECONDS
    return not os.path.exists(cache_path) or now - checked_at >= REFRESH_SECONDS


def _record_refresh_failure(cache_path):
    metadata = _read_cache_metadata(cache_path) or {}
    if "verified_at" not in metadata and metadata.get("last_result") != "failure":
        metadata["verified_at"] = metadata.get("checked_at")
    metadata["checked_at"] = time.time()
    metadata["last_result"] = "failure"
    _write_cache_metadata(cache_path, metadata)


def _download_classifier(config, s3_uri, cache_path):
    bucket, key = _parse_s3_uri(s3_uri)
    max_bytes = MAX_ARTIFACT_BYTES
    client = _s3_client(config)

    try:
        head = client.head_object(Bucket=bucket, Key=key)
    except Exception as exc:
        raise SpamIngressUnavailable(f"Unable to stat classifier artifact: {exc}") from exc

    raw_etag = head.get("ETag")
    etag = _normalize_etag(raw_etag)
    metadata = _read_cache_metadata(cache_path)
    if (
        etag
        and metadata
        and metadata.get("etag") == etag
        and metadata.get("sha256")
        and os.path.exists(cache_path)
        and _file_sha256(cache_path) == metadata["sha256"]
    ):
        now = time.time()
        metadata["checked_at"] = now
        metadata["verified_at"] = now
        metadata["last_result"] = "unchanged"
        _write_cache_metadata(cache_path, metadata)
        spam_classifier_refresh.labels(result="unchanged").inc()
        _publish_artifact_metrics(metadata)
        return

    content_length = head.get("ContentLength")
    if content_length is not None and int(content_length) > max_bytes:
        raise SpamIngressUnavailable("Classifier artifact exceeds the maximum allowed size")

    try:
        artifact_bytes = _s3_object_bytes(client, bucket, key, max_bytes, if_match=raw_etag)
        checksum_bytes = _s3_object_bytes(client, bucket, f"{key}.sha256", CHECKSUM_MAX_BYTES)
    except Exception as exc:
        raise SpamIngressUnavailable(f"Unable to download classifier artifact: {exc}") from exc

    _verify_checksum_file(artifact_bytes, checksum_bytes, key)
    expected_sha256 = config.get("SPAM_DETECTION_CLASSIFIER_SHA256")
    if (
        expected_sha256
        and hashlib.sha256(artifact_bytes).hexdigest().lower() != expected_sha256.lower()
    ):
        raise SpamIngressUnavailable("Spam classifier artifact checksum mismatch")

    try:
        artifact = json.loads(artifact_bytes.decode("utf-8"))
        if not isinstance(artifact, dict):
            raise ValueError("artifact must be a JSON object")
        classifier = BayesianSpamClassifier(artifact)
    except (UnicodeDecodeError, TypeError, ValueError, re.error) as exc:
        raise SpamIngressUnavailable("Invalid spam classifier artifact") from exc

    expected_version = config.get("SPAM_DETECTION_CLASSIFIER_VERSION")
    if expected_version and classifier.version != expected_version:
        raise SpamIngressUnavailable("Spam classifier artifact version mismatch")

    _write_cache(cache_path, artifact_bytes)
    now = time.time()
    metadata = {
        "etag": etag,
        "checked_at": now,
        "verified_at": now,
        "last_result": "success",
        "sha256": hashlib.sha256(artifact_bytes).hexdigest(),
        "version": classifier.version,
    }
    _write_cache_metadata(cache_path, metadata)
    spam_classifier_refresh.labels(result="success").inc()
    _publish_artifact_metrics(metadata)
    logger.info(
        "Refreshed spam classifier artifact from %s (version=%s sha256=%s)",
        s3_uri,
        metadata["version"],
        metadata["sha256"],
    )


def _parse_s3_uri(s3_uri):
    match = re.fullmatch(r"s3://([^/]+)/(.+)", s3_uri or "")
    if not match:
        raise SpamIngressUnavailable(
            "SPAM_DETECTION_CLASSIFIER_S3_URI must be an s3://bucket/key URI"
        )
    return match.group(1), match.group(2)


def _s3_client(config):
    try:
        import boto3
        from botocore.config import Config
    except ImportError as exc:
        raise SpamIngressUnavailable(
            "boto3 is required to refresh the spam classifier artifact"
        ) from exc

    kwargs = {
        "region_name": config.get("SPAM_DETECTION_CLASSIFIER_S3_REGION") or DEFAULT_S3_REGION,
        "config": Config(
            connect_timeout=S3_CONNECT_TIMEOUT_SECONDS,
            read_timeout=S3_READ_TIMEOUT_SECONDS,
            retries={"max_attempts": 2},
        ),
    }
    # Use boto3's default credential chain so pods can authenticate with
    # short-lived credentials (for example IRSA web identity tokens).
    return boto3.client("s3", **kwargs)


def _s3_object_bytes(client, bucket, key, max_bytes, if_match=None):
    kwargs = {"Bucket": bucket, "Key": key}
    if if_match:
        kwargs["IfMatch"] = if_match
    body = client.get_object(**kwargs)["Body"]
    try:
        content = body.read(max_bytes + 1)
    finally:
        body.close()
    if len(content) > max_bytes:
        raise SpamIngressUnavailable("Classifier artifact exceeds the maximum allowed size")
    return content


def _verify_checksum_file(artifact_bytes, checksum_bytes, key):
    try:
        checksum_parts = checksum_bytes.decode("utf-8").strip().split()
    except UnicodeDecodeError as exc:
        raise SpamIngressUnavailable("Classifier .sha256 checksum file is not valid UTF-8") from exc
    if len(checksum_parts) != 2 or not re.fullmatch(r"[0-9a-fA-F]{64}", checksum_parts[0]):
        raise SpamIngressUnavailable("Classifier .sha256 checksum file is invalid")
    if checksum_parts[1] != os.path.basename(key):
        raise SpamIngressUnavailable("Classifier checksum filename does not match artifact")
    actual_sha256 = hashlib.sha256(artifact_bytes).hexdigest()
    if actual_sha256.lower() != checksum_parts[0].lower():
        raise SpamIngressUnavailable("Spam classifier artifact checksum mismatch")


def _normalize_etag(value):
    if not value:
        return None
    return value.strip('"')


def _file_sha256(path):
    digest = hashlib.sha256()
    try:
        with open(path, "rb") as cached_file:
            for chunk in iter(lambda: cached_file.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError:
        return None
    return digest.hexdigest()


def _cache_metadata_path(cache_path):
    return f"{cache_path}.meta"


def _read_cache_metadata(cache_path):
    try:
        with open(_cache_metadata_path(cache_path), encoding="utf-8") as metadata_file:
            metadata = json.load(metadata_file)
    except (OSError, ValueError):
        return None
    return metadata if isinstance(metadata, dict) else None


def _write_cache_metadata(cache_path, metadata):
    try:
        _atomic_write(_cache_metadata_path(cache_path), json.dumps(metadata).encode("utf-8"))
    except OSError:
        logger.warning("Unable to write spam classifier cache metadata", exc_info=True)


def _write_cache(cache_path, content):
    _atomic_write(cache_path, content)


def _atomic_write(path, content):
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    descriptor, temp_path = tempfile.mkstemp(
        dir=directory, prefix=".spam-classifier-", suffix=".tmp"
    )
    try:
        with os.fdopen(descriptor, "wb") as temp_file:
            temp_file.write(content)
            temp_file.flush()
            os.fsync(temp_file.fileno())
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, path)
    except Exception:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise


def _acquire_refresh_lock(cache_path):
    try:
        os.makedirs(os.path.dirname(cache_path) or ".", exist_ok=True)
        lock_file = open(f"{cache_path}.lock", "w", encoding="utf-8")
    except OSError:
        return None
    try:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        lock_file.close()
        return None
    return lock_file


def _release_refresh_lock(lock_file):
    try:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
    finally:
        lock_file.close()


def _invalidate_cached_artifact(config, path):
    """Force the next refresh to re-download after a corrupt cache read.

    The retry timestamp is preserved so a corrupt cache cannot defeat the
    failure backoff while S3 is unavailable.
    """
    if not config.get("SPAM_DETECTION_CLASSIFIER_S3_URI") or path != CACHE_PATH:
        return
    metadata = _read_cache_metadata(path) or {}
    metadata["etag"] = None
    metadata["sha256"] = None
    metadata["version"] = None
    if metadata.get("last_result") != "failure":
        metadata["checked_at"] = time.time()
        metadata["last_result"] = "failure"
    _write_cache_metadata(path, metadata)


def _publish_artifact_metrics(metadata):
    """Publish the S3 verification timestamp; the version gauge tracks the
    classifier that actually loads (see _publish_loaded_version), not the
    artifact the metadata describes."""
    if not metadata:
        return
    verified_at = metadata.get("verified_at")
    if verified_at is None and metadata.get("last_result") != "failure":
        verified_at = metadata.get("checked_at")
    if isinstance(verified_at, (int, float)):
        spam_classifier_last_verified.set(float(verified_at))


def _publish_loaded_version(version):
    """Publish the version of the classifier serving traffic after it loads
    successfully, including in-memory cache hits."""
    global _LAST_PUBLISHED_VERSION

    if not version:
        return
    version = str(version)
    if _LAST_PUBLISHED_VERSION and _LAST_PUBLISHED_VERSION != version:
        spam_classifier_version_info.labels(version=_LAST_PUBLISHED_VERSION).set(0)
    spam_classifier_version_info.labels(version=version).set(1)
    _LAST_PUBLISHED_VERSION = version


def _read_and_verify_artifact(path, config):
    try:
        with open(path, "rb") as artifact_file:
            artifact_bytes = artifact_file.read()
    except OSError as exc:
        raise SpamIngressUnavailable("Unable to read spam classifier artifact") from exc

    expected_sha256 = config.get("SPAM_DETECTION_CLASSIFIER_SHA256")
    if expected_sha256:
        actual_sha256 = hashlib.sha256(artifact_bytes).hexdigest()
        if actual_sha256.lower() != expected_sha256.lower():
            raise SpamIngressUnavailable("Spam classifier artifact checksum mismatch")

    return artifact_bytes
