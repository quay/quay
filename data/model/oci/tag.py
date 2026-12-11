import datetime
import logging
import re
import uuid
from calendar import timegm

from peewee import fn

import features
from data.database import (
    Manifest,
    ManifestChild,
    MediaType,
    Namespace,
    Repository,
    RepositoryState,
    Tag,
    TagPullStatistics,
    User,
    compute_advisory_lock_id,
    db_advisory_xact_lock,
    db_random_func,
    db_regex_search,
    db_transaction,
    get_epoch_timestamp_ms,
)
from data.model import (
    DataModelException,
    ImmutableTagException,
    config,
    immutability,
    user,
)
from data.model.notification import delete_tag_notifications_for_tag
from data.text import match_like
from image.docker.schema1 import (
    DOCKER_SCHEMA1_CONTENT_TYPES,
    DockerSchema1Manifest,
    MalformedSchema1Manifest,
)
from util.bytes import Bytes
from util.timedeltastring import convert_to_timedelta

logger = logging.getLogger(__name__)

GC_CANDIDATE_COUNT = 500  # repositories

COSIGN_TAG_SCHEMA_PATTERN = r"^sha256-[a-f0-9]{64}\.(sig|att|sbom)$"
COSIGN_TAG_SCHEMA_RE = re.compile(COSIGN_TAG_SCHEMA_PATTERN)
COSIGN_TAG_SCHEMA_PREFIX = "sha256-"
COSIGN_TAG_SCHEMA_DIGEST_LEN = 64
COSIGN_TAG_SCHEMA_SUFFIXES = ("sig", "att", "sbom")


def is_cosign_tag_schema(tag_name):
    return bool(COSIGN_TAG_SCHEMA_RE.fullmatch(tag_name))


def _lowercase_hex_digest_clause(digest_expr):
    """True when digest_expr is exactly lowercase hexadecimal (empty after stripping hex digits)."""
    stripped = digest_expr
    for ch in "0123456789abcdef":
        stripped = fn.REPLACE(stripped, ch, "")
    return stripped == ""


def _not_cosign_tag_schema_clause(model=Tag):
    """
    SQL clause matching is_cosign_tag_schema without REGEXP (SQLite-safe).

    Requires sha256- prefix, exactly 64 lowercase hex digest chars, and a supported suffix.
    Uses SUBSTR equality so prefix/suffix checks are case-sensitive (unlike LIKE).
    Accepts a Tag model or alias so the clause can be used in subqueries.
    """
    prefix = COSIGN_TAG_SCHEMA_PREFIX
    digest_len = COSIGN_TAG_SCHEMA_DIGEST_LEN
    digest_expr = fn.SUBSTR(model.name, len(prefix) + 1, digest_len)
    hex_digest = _lowercase_hex_digest_clause(digest_expr)
    prefix_match = fn.SUBSTR(model.name, 1, len(prefix)) == prefix
    suffix_clauses = []
    for suffix in COSIGN_TAG_SCHEMA_SUFFIXES:
        expected_len = len(prefix) + digest_len + 1 + len(suffix)
        suffix_start = len(prefix) + digest_len + 1
        suffix_clauses.append(
            (fn.LENGTH(model.name) == expected_len)
            & (fn.SUBSTR(model.name, suffix_start, 1 + len(suffix)) == f".{suffix}")
        )
    suffix_match = suffix_clauses[0]
    for clause in suffix_clauses[1:]:
        suffix_match = suffix_match | clause
    return ~(prefix_match & hex_digest & suffix_match)


class RetargetTagException(Exception):
    """Exception raised when re-targetting a tag fails and explicit exception
    raising is requested."""


def get_tag_by_id(tag_id):
    """
    Returns the tag with the given ID, joined with its manifest or None if none.
    """
    try:
        return Tag.select(Tag, Manifest).join(Manifest).where(Tag.id == tag_id).get()
    except Tag.DoesNotExist:
        return None


def get_tag_by_manifest_id(repository_id, manifest_id):
    """
    Gets the tag with greatest lifetime_end_ms for the manifest with the given id,
    regardless if the tag is alive or dead.

    Retuns the tag joined with its manifest if one exists, or None otherwise.
    """
    try:
        return (
            Tag.select(Tag, Manifest)
            .join(Manifest)
            .where((Tag.repository_id == repository_id) & (Tag.manifest_id == manifest_id))
            .order_by(-Tag.lifetime_end_ms)
            .get()
        )
    except Tag.DoesNotExist:
        return None


def get_tag(repository_id, tag_name):
    """
    Returns the alive, non-hidden tag with the given name under the specified repository or None if
    none.

    The tag is returned joined with its manifest.
    """
    query = (
        Tag.select(Tag, Manifest, can_use_read_replica=True)
        .join(Manifest)
        .where(Tag.repository == repository_id)
        .where(Tag.name == tag_name)
    )

    query = filter_to_alive_tags(query)

    try:
        found = query.get()
        assert not found.hidden
        return found
    except Tag.DoesNotExist:
        return None


def get_current_tag(repository_id, tag_name):
    """
    Returns the current tag with the given name for the given repository.

    The current tag is the tag with the highest lifetime_end_ms, regardless of
    the tag being expired or hidden.
    """
    try:
        return (
            Tag.select(Tag, Manifest)
            .join(Manifest)
            .where(Tag.repository == repository_id)
            .where(Tag.name == tag_name)
            .order_by(-Tag.lifetime_end_ms)
            .get()
        )
    except Tag.DoesNotExist:
        return None


def get_child_manifests(repo_id: int, manifest_id: int):
    return ManifestChild.select(ManifestChild.child_manifest).where(
        ManifestChild.repository == repo_id,
        ManifestChild.manifest == manifest_id,
    )


def tag_names_for_manifest(manifest_id, limit=None):
    """
    Returns the names of the tags pointing to the given manifest.
    """

    query = Tag.select(Tag.id, Tag.name).where(Tag.manifest == manifest_id)

    if limit is not None:
        query = query.limit(limit)

    return [tag.name for tag in filter_to_alive_tags(query)]


def lookup_alive_tags_shallow(repository_id, last_pagination_tag_name=None, limit=None):
    """
    Returns a list of the tags alive in the specified repository and
    has_more to indicate whethere further pagination is required.
    Note that the tags returned *only* contain their ID and name.
    The tags are returned ordered by tag name to comply with OCI spec.
    """
    query = Tag.select(Tag.id, Tag.name).where(Tag.repository == repository_id).order_by(Tag.name)

    if last_pagination_tag_name is not None:
        query = query.where(Tag.name > last_pagination_tag_name)

    if limit is not None:
        query = query.limit(limit + 1)

    tags = filter_to_alive_tags(query)

    has_more = len(tags) > limit if limit is not None else False

    # If there are more tags, remove the extra one and return the rest
    if has_more:
        tags = tags[:-1]

    return tags, has_more


def list_alive_tags(repository_id):
    """
    Returns a list of all the tags alive in the specified repository.

    Tag's returned are joined with their manifest.
    """
    query = Tag.select(Tag, Manifest).join(Manifest).where(Tag.repository == repository_id)

    return filter_to_alive_tags(query)


def list_repository_tag_history(
    repository_id,
    page,
    page_size,
    specific_tag_name=None,
    active_tags_only=False,
    since_time_ms=None,
    filter_tag_name=None,
):
    """
    Returns a tuple of the full set of tags found in the specified repository, including those that
    are no longer alive (unless active_tags_only is True), and whether additional tags exist. If
    specific_tag_name is given, the tags are further filtered by name. If since is given, tags are
    further filtered to newer than that date.

    Note that the returned Manifest will not contain the manifest contents.
    """
    query = (
        Tag.select(
            Tag,
            Manifest.id,
            Manifest.digest,
            Manifest.media_type,
            Manifest.layers_compressed_size,
            Manifest.config_media_type,
            can_use_read_replica=True,
        )
        .join(Manifest)
        .where(Tag.repository == repository_id)
        .order_by(Tag.lifetime_start_ms.desc(), Tag.name)
        .limit(page_size + 1)
        .offset(page_size * (page - 1))
    )
    try:
        if filter_tag_name is not None:
            operation, value = filter_tag_name.split(":", 1)
            if operation == "like":
                query = query.where(match_like(Tag.name, value))
            elif operation == "eq":
                query = query.where(Tag.name == value)
    except ValueError:
        raise ValueError(
            "Unsupported syntax for filter_tag_name. Expected <operation>:<tag_name> where <operation>"
            "can be 'like' or 'eq'."
        )

    if specific_tag_name is not None:
        query = query.where(Tag.name == specific_tag_name)

    if since_time_ms is not None:
        query = query.where(
            (Tag.lifetime_start_ms > since_time_ms) | (Tag.lifetime_end_ms > since_time_ms)
        )

    if active_tags_only:
        query = filter_to_alive_tags(query)
    else:
        query = filter_to_visible_tags(query)

    results = list(query)

    return results[0:page_size], len(results) > page_size


def find_matching_tag(repository_id, tag_names, tag_kinds=None):
    """
    Finds an alive tag in the specified repository with one of the specified tag names and returns
    it or None if none.

    Tag's returned are joined with their manifest.
    """
    assert repository_id
    assert tag_names

    query = (
        Tag.select(Tag, Manifest)
        .join(Manifest)
        .where(Tag.repository == repository_id)
        .where(Tag.name << tag_names)
    )

    if tag_kinds:
        query = query.where(Tag.tag_kind << tag_kinds)

    try:
        found = filter_to_alive_tags(query).get()
        assert not found.hidden
        return found
    except Tag.DoesNotExist:
        return None


def get_most_recent_tag_lifetime_start(repository_ids):
    """
    Returns a map from repo ID to the timestamp of the most recently pushed alive tag for each
    specified repository or None if none.
    """
    if not repository_ids:
        return {}

    assert len(repository_ids) > 0 and None not in repository_ids
    assert len(repository_ids) <= 100

    query = (
        Tag.select(Tag.repository, fn.Max(Tag.lifetime_start_ms))
        .where(Tag.repository << [repo_id for repo_id in repository_ids])
        .group_by(Tag.repository)
    )
    tuples = filter_to_alive_tags(query).tuples()

    return {repo_id: timestamp for repo_id, timestamp in tuples}


def get_tag_with_least_lifetime_end_for_ns(namespace_name):
    """
    Returns tags that have the least lifetime end in the specified namespace or None if none.
    """
    namespace = user.get_user_or_org(namespace_name)
    try:
        return (
            Tag.select()
            .join(Repository)
            .where(Tag.hidden == False)
            .where(Repository.namespace_user == namespace.id)
            .where(Tag.lifetime_end_ms > get_epoch_timestamp_ms())
            .order_by(Tag.lifetime_end_ms)
        )
    except Tag.DoesNotExist:
        return None


def get_most_recent_tag(repository_id):
    """
    Returns the most recently pushed alive tag in the specified repository or None if none.

    The Tag returned is joined with its manifest.
    """
    assert repository_id

    query = (
        Tag.select(Tag, Manifest)
        .join(Manifest)
        .where(Tag.repository == repository_id)
        .order_by(Tag.lifetime_start_ms.desc())
    )

    try:
        found = filter_to_alive_tags(query).get()
        assert not found.hidden
        return found
    except Tag.DoesNotExist:
        return None


def get_expired_tag(repository_id, tag_name):
    """
    Returns a tag with the given name that is expired in the repository or None if none.
    """
    try:
        return (
            Tag.select()
            .where(Tag.name == tag_name, Tag.repository == repository_id)
            .where(~(Tag.lifetime_end_ms >> None))
            .where(Tag.lifetime_end_ms <= get_epoch_timestamp_ms())
            .get()
        )
    except Tag.DoesNotExist:
        return None


def create_temporary_tag_if_necessary(manifest, expiration_sec, skip_expiration=False):
    """
    Creates a temporary tag pointing to the given manifest, with the given expiration in seconds,
    unless there is an existing tag that will keep the manifest around.
    """
    tag_name = "$temp-%s" % str(uuid.uuid4())
    now_ms = get_epoch_timestamp_ms()
    if skip_expiration:
        # Skip expiration for hidden tags used for OCI artifacts referring to a subject manifest
        end_ms = None
    else:
        end_ms = now_ms + (expiration_sec * 1000)

    # Check if there is an existing tag on the manifest that won't expire within the
    # timeframe. If so, no need for a temporary tag.
    with db_transaction():
        try:
            (
                Tag.select()
                .where(
                    Tag.manifest == manifest,
                    (Tag.lifetime_end_ms >> None) | (Tag.lifetime_end_ms >= end_ms),
                )
                .get()
            )
            return None
        except Tag.DoesNotExist:
            pass

        return Tag.create(
            name=tag_name,
            repository=manifest.repository_id,
            lifetime_start_ms=now_ms,
            lifetime_end_ms=end_ms,
            reversion=False,
            hidden=True,
            manifest=manifest,
            tag_kind=Tag.tag_kind.get_id("tag"),
        )


def create_temporary_tag_outside_timemachine(manifest):
    """
    Creates a temporary tag that is outside the time machine window.
    Tag is immediately available for garbage collection.
    """
    tag_name = "$temp-%s" % str(uuid.uuid4())
    now_ms = get_epoch_timestamp_ms()

    return Tag.create(
        name=tag_name,
        repository=manifest.repository_id,
        lifetime_start_ms=now_ms,
        lifetime_end_ms=0,  # Start of unix epoch time
        reversion=False,
        hidden=True,
        manifest=manifest,
        tag_kind=Tag.tag_kind.get_id("tag"),
    )


def retarget_tag(
    tag_name,
    manifest_id,
    is_reversion=False,
    now_ms=None,
    raise_on_error=False,
    expiration_seconds=None,
    immutable_from_label=False,
):
    """
    Creates or updates a tag with the specified name to point to the given manifest under its
    repository.

    If this action is a reversion to a previous manifest, is_reversion should be set to True.
    Returns the newly created tag row or None on error.
    """
    try:
        manifest = (
            Manifest.select(Manifest, MediaType)
            .join(MediaType)
            .where(Manifest.id == manifest_id)
            .get()
        )
    except Manifest.DoesNotExist:
        if raise_on_error:
            raise RetargetTagException("Manifest requested no longer exists")

        return None

    # CHECK: Make sure that we are not mistargeting a schema 1 manifest to a tag with a different
    # name.
    if manifest.media_type.name in DOCKER_SCHEMA1_CONTENT_TYPES:
        try:
            parsed = DockerSchema1Manifest(
                Bytes.for_string_or_unicode(manifest.manifest_bytes), validate=False
            )
            if parsed.tag != tag_name:
                logger.error(
                    "Tried to re-target schema1 manifest with tag `%s` to tag `%s",
                    parsed.tag,
                    tag_name,
                )
                return None
        except MalformedSchema1Manifest as msme:
            logger.exception("Could not parse schema1 manifest")
            if raise_on_error:
                raise RetargetTagException(msme)

            return None

    now_ms = now_ms or get_epoch_timestamp_ms()

    with db_transaction():
        # Acquire an advisory lock keyed on the repository ID to serialize
        # tag mutations for this repo. Unlike SELECT FOR UPDATE on the
        # Repository row, advisory locks don't block unrelated reads and
        # avoid lock-queue pileups under heavy push traffic.
        lock_id = compute_advisory_lock_id("retarget_tag", manifest.repository_id)
        db_advisory_xact_lock(lock_id)

        try:
            repo = (
                Repository.select(Repository.namespace_user)
                .where(Repository.id == manifest.repository_id)
                .get()
            )
        except Repository.DoesNotExist:
            if raise_on_error:
                raise RetargetTagException("Repository no longer exists")
            return None

        existing_tag = get_tag(manifest.repository_id, tag_name)
        if existing_tag is not None:
            if features.IMMUTABLE_TAGS and existing_tag.immutable:
                if raise_on_error:
                    raise ImmutableTagException(tag_name, "overwrite", manifest.repository_id)
                return None

            delete_tag_notifications_for_tag(existing_tag)
            displaced_manifest = existing_tag.manifest
            Tag.update(lifetime_end_ms=now_ms).where(Tag.id == existing_tag.id).execute()

            # Cascade Cosign cleanup for the displaced subject digest. Autoprune
            # excludes Cosign-schema names, so orphans left by retarget would
            # otherwise persist forever.
            if (
                displaced_manifest is not None
                and not is_cosign_tag_schema(existing_tag.name)
                and displaced_manifest.id != manifest.id
            ):
                _expire_cosign_sibling_tags(
                    existing_tag.repository,
                    displaced_manifest.digest,
                    now_ms,
                    subject_manifest=displaced_manifest,
                    exclude_tag_id=existing_tag.id,
                )

                # Cascade referrer temp-tag expiry for the displaced subject:
                # overwriting its last alias must expire its referrers' $temp-*
                # tags just like an explicit delete does, or both the subject
                # and its referrers leak. Safe under the advisory lock already
                # held here (pg_advisory_xact_lock is re-entrant).
                reset_referrer_manifest_expiration(
                    existing_tag.repository, displaced_manifest, now_ms
                )

        # Check if tag should be immutable based on manifest label or policies
        immutable = False
        immutable_from_policy = False
        if features.IMMUTABLE_TAGS:
            immutable_from_policy = immutability.evaluate_immutability_policies(
                manifest.repository_id, repo.namespace_user_id, tag_name
            )
            immutable = immutable_from_label or immutable_from_policy

        # Compute lifetime_end_ms, clearing it for immutable tags when config disallows
        lifetime_end_ms = (now_ms + expiration_seconds * 1000) if expiration_seconds else None
        if (
            immutable
            and lifetime_end_ms is not None
            and not config.app_config.get("FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE", False)
        ):
            lifetime_end_ms = None

        created = Tag.create(
            name=tag_name,
            repository=manifest.repository_id,
            lifetime_start_ms=now_ms,
            lifetime_end_ms=lifetime_end_ms,
            reversion=is_reversion,
            manifest=manifest,
            tag_kind=Tag.tag_kind.get_id("tag"),
            immutable=immutable,
        )

        # The new alias makes the manifest (and its children) pullable again:
        # restore any referrer $temp-* tags expired when the subject previously
        # lost its last live reference (e.g. a time-machine restore of a
        # deleted tag), so GC does not drop signatures of re-tagged images.
        # Safe under the advisory lock already held here.
        revive_referrer_manifest_expiration(manifest.repository_id, manifest)

        # Capture values for logging and tracking outside the transaction
        namespace_name = repo.namespace_user.username
        repo_name = repo.name

    # Mark repo as modified (best-effort, outside transaction)
    try:
        from app import model_cache

        tracker = getattr(model_cache, "repo_modification_tracker", None)
        if tracker:
            tracker.mark_repo_modified(namespace_name, repo_name)
    except Exception as e:
        logger.warning("Failed to mark repo modified for %s/%s: %s", namespace_name, repo_name, e)

    # Best-effort audit log outside the transaction so a logging failure
    # does not roll back the tag creation.
    if immutable_from_policy:
        try:
            from data.logs_model import logs_model

            logs_model.log_action(
                "tag_made_immutable_by_policy",
                namespace_name=namespace_name,
                repository_name=repo_name,
                metadata={
                    "tag": tag_name,
                    "repo": repo_name,
                    "namespace": namespace_name,
                    "immutable": True,
                },
            )
        except Exception:
            logger.exception("Failed to log tag_made_immutable_by_policy for tag %s", tag_name)

    return created


def _expire_cosign_sibling_tags(
    repository_id, manifest_digest, now_ms, *, subject_manifest=None, exclude_tag_id=None
):
    """
    Expire alive, mutable Cosign tag-schema siblings for the given subject digest.

    When subject_manifest is provided, matching rows are only expired if no other
    visible, non-Cosign alive tag still references that manifest (excluding
    exclude_tag_id when set). Returns the number of Cosign tags expired.

    Must use the same ("retarget_tag", repository_id) advisory lock as retarget_tag
    so the NOT EXISTS check cannot race with a concurrent push that creates a new
    alive alias on this manifest. Re-acquiring from inside retarget_tag is safe
    (pg_advisory_xact_lock is re-entrant within a transaction).

    Each matching row gets a distinct lifetime_end_ms (<= now_ms), skipping any
    end already used by a historical same-named Cosign row, to avoid IntegrityError
    on Tag's unique (repository, name, lifetime_end_ms) index.
    """
    # Serialize with retarget_tag: same namespace+key closes the check-then-act race.
    # Call sites may pass a Repository row or a raw id; lock key must be the integer id.
    repo_id = getattr(repository_id, "id", repository_id)
    lock_id = compute_advisory_lock_id("retarget_tag", repo_id)
    db_advisory_xact_lock(lock_id)
    cosign_tag_prefix = manifest_digest.replace(":", "-")
    cosign_names = [f"{cosign_tag_prefix}.{suffix}" for suffix in COSIGN_TAG_SCHEMA_SUFFIXES]
    conditions = [
        Tag.repository == repo_id,
        Tag.name.in_(cosign_names),
        Tag.immutable == False,
        (Tag.lifetime_end_ms >> None) | (Tag.lifetime_end_ms > now_ms),
    ]
    if subject_manifest is not None:
        OtherTag = Tag.alias()
        other_alive = OtherTag.select(1).where(
            OtherTag.repository == repo_id,
            OtherTag.manifest == subject_manifest,
            OtherTag.hidden == False,
            _not_cosign_tag_schema_clause(OtherTag),
            (OtherTag.lifetime_end_ms >> None) | (OtherTag.lifetime_end_ms > now_ms),
        )
        if exclude_tag_id is not None:
            other_alive = other_alive.where(OtherTag.id != exclude_tag_id)
        conditions.append(~fn.EXISTS(other_alive))

    # Per-row distinct ends: same pattern as remove_tag_from_timemachine for the
    # unique (repository, name, lifetime_end_ms) index. Skip end values already
    # used by a historical same-named row (e.g. prior generation expired at now_ms).
    # Candidates stay <= now_ms so tags remain expired relative to alive filters.
    matching_tags = list(Tag.select(Tag.id, Tag.name).where(*conditions))
    updated = 0
    increment = 0
    for tag in matching_tags:
        while True:
            candidate_end = now_ms - increment
            occupied = (
                Tag.select(Tag.id)
                .where(
                    Tag.repository == repo_id,
                    Tag.name == tag.name,
                    Tag.lifetime_end_ms == candidate_end,
                    Tag.id != tag.id,
                )
                .exists()
            )
            if not occupied:
                break
            increment += 1
        updated += Tag.update(lifetime_end_ms=candidate_end).where(Tag.id == tag.id).execute()
        increment += 1
    if updated > 0:
        logger.info(
            "Expired %s Cosign sibling tag(s) for digest %s in repository %s",
            updated,
            manifest_digest,
            repo_id,
        )
    return updated


def delete_tag(repository_id, tag_name):
    """
    Deletes the alive tag with the given name in the specified repository and returns the deleted
    tag.
    If the tag did not exist, returns None.
    Raises ImmutableTagException if the tag is immutable.
    """
    tag = get_tag(repository_id, tag_name)
    if tag is None:
        return None

    if features.IMMUTABLE_TAGS and tag.immutable:
        raise ImmutableTagException(tag_name, "delete", repository_id)

    deleted = _delete_tag(tag, get_epoch_timestamp_ms())
    if deleted is not None:
        reset_referrer_manifest_expiration(deleted.repository, deleted.manifest)
    return deleted


def _delete_tag(tag, now_ms, expire_cosign=True):
    with db_transaction():
        # Clear pull statistics so re-pushed tags start fresh
        if features.IMAGE_PULL_STATS:
            TagPullStatistics.delete().where(
                TagPullStatistics.repository == tag.repository,
                TagPullStatistics.tag_name == tag.name,
            ).execute()

        # clean notifications for tag expiry
        delete_tag_notifications_for_tag(tag)

        updated = (
            Tag.update(lifetime_end_ms=now_ms)
            .where(Tag.id == tag.id, Tag.lifetime_end_ms == tag.lifetime_end_ms)
            .execute()
        )
        if updated != 1:
            return None

        # clean up cosign tags derived from the deleted image digest
        if expire_cosign and not is_cosign_tag_schema(tag.name) and tag.manifest is not None:
            _expire_cosign_sibling_tags(
                tag.repository,
                tag.manifest.digest,
                now_ms,
                subject_manifest=tag.manifest,
                exclude_tag_id=tag.id,
            )

        reset_child_manifest_expiration(tag.repository, tag.manifest)
        return tag


def delete_tags_for_manifest(manifest):
    """
    Deletes all tags pointing to the given manifest.

    Returns the list of tags deleted.
    Raises ImmutableTagException if any tag is immutable.
    """
    now_ms = get_epoch_timestamp_ms()

    with db_transaction():
        # Read alive tags inside the transaction so a tag retargeted/created onto
        # this manifest between an earlier read and Cosign expiry cannot be missed.
        query = filter_to_alive_tags(Tag.select().where(Tag.manifest == manifest))
        tags = list(query)

        if features.IMMUTABLE_TAGS:
            for tag in tags:
                if tag.immutable:
                    raise ImmutableTagException(tag.name, "delete", tag.repository_id)

        for tag in tags:
            _delete_tag(tag, now_ms, expire_cosign=False)

        # Expire Cosign siblings once after all aliases on this subject are removed.
        # `manifest` may be a Manifest row or a raw manifest id (registry_model passes _db_id).
        # Pass subject_manifest so the NOT EXISTS guard applies if any alive
        # non-Cosign alias remains (e.g. concurrent create visible mid-transaction).
        subject_tag = next(
            (
                tag
                for tag in tags
                if not is_cosign_tag_schema(tag.name) and tag.manifest is not None
            ),
            None,
        )
        if subject_tag is not None:
            _expire_cosign_sibling_tags(
                subject_tag.repository,
                subject_tag.manifest.digest,
                now_ms,
                subject_manifest=subject_tag.manifest,
            )

    if tags:
        reset_referrer_manifest_expiration(tags[0].repository, tags[0].manifest)

    return tags


def filter_to_visible_tags(query):
    """
    Adjusts the specified Tag query to only return those tags that are visible.
    """
    return query.where(Tag.hidden == False)


def filter_to_alive_tags(query, now_ms=None, model=Tag, allow_hidden=False):
    """
    Adjusts the specified Tag query to only return those tags alive.

    If now_ms is specified, the given timestamp (in MS) is used in place of the current timestamp
    for determining wherther a tag is alive.
    """
    if now_ms is None:
        now_ms = get_epoch_timestamp_ms()

    query = query.where((model.lifetime_end_ms >> None) | (model.lifetime_end_ms > now_ms))

    if allow_hidden:
        return query
    return filter_to_visible_tags(query)


def set_tag_expiration_sec_for_manifest(manifest_id, expiration_seconds):
    """
    Sets the tag expiration for any tags that point to the given manifest ID.
    """
    query = Tag.select().where(Tag.manifest == manifest_id)
    query = filter_to_alive_tags(query)
    tags = list(query)
    for tag in tags:
        assert not tag.hidden
        set_tag_end_ms(tag, tag.lifetime_start_ms + (expiration_seconds * 1000))

    return tags


def set_tag_expiration_for_manifest(manifest_id, expiration_datetime):
    """
    Sets the tag expiration for any tags that point to the given manifest ID.
    """
    query = Tag.select().where(Tag.manifest == manifest_id)
    query = filter_to_alive_tags(query)
    tags = list(query)
    for tag in tags:
        assert not tag.hidden
        change_tag_expiration(tag, expiration_datetime)

    return tags


def set_tags_immutability_for_manifest(manifest_id, immutable):
    """
    Sets immutability on all alive tags pointing to the manifest.

    Returns the count of updated tags.
    """
    now_ms = get_epoch_timestamp_ms()
    update_fields = {Tag.immutable: immutable}

    # Clear expiration when making immutable and config disallows coexistence
    if immutable and not config.app_config.get("FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE", False):
        update_fields[Tag.lifetime_end_ms] = None

    return (
        Tag.update(update_fields)
        .where(
            Tag.manifest == manifest_id,
            Tag.hidden == False,  # noqa: E712
            (Tag.lifetime_end_ms >> None) | (Tag.lifetime_end_ms > now_ms),
        )
        .execute()
    )


def change_tag_expiration(tag_id, expiration_datetime):
    """
    Changes the expiration of the specified tag to the given expiration datetime.

    If the expiration datetime is None, then the tag is marked as not expiring. Returns a tuple of
    the previous expiration timestamp in seconds (if any), and whether the operation succeeded.

    Raises ImmutableTagException if trying to set expiration on an immutable tag when
    FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE is False.
    """
    try:
        tag = Tag.get(id=tag_id)
    except Tag.DoesNotExist:
        return (None, False)

    # Block setting expiration on immutable tags if config disallows
    if (
        features.IMMUTABLE_TAGS
        and tag.immutable
        and expiration_datetime is not None
        and not config.app_config.get("FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE", False)
    ):
        raise ImmutableTagException(tag.name, "set expiration on", tag.repository_id)

    new_end_ms = None
    min_expire_sec = convert_to_timedelta(config.app_config.get("LABELED_EXPIRATION_MINIMUM", "1h"))
    max_expire_sec = convert_to_timedelta(
        config.app_config.get("LABELED_EXPIRATION_MAXIMUM", "104w")
    )

    if expiration_datetime is not None:
        lifetime_start_ts = int(tag.lifetime_start_ms // 1000)

        offset = timegm(expiration_datetime.utctimetuple()) - lifetime_start_ts
        offset = min(max(offset, min_expire_sec.total_seconds()), max_expire_sec.total_seconds())
        new_end_ms = tag.lifetime_start_ms + (offset * 1000)

    if new_end_ms == tag.lifetime_end_ms:
        return (None, True)

    return set_tag_end_ms(tag, new_end_ms)


def lookup_unrecoverable_tags(repo):
    """
    Returns the tags in a repository that are expired and past their time machine recovery period.
    """
    expired_clause = get_epoch_timestamp_ms() - (Namespace.removed_tag_expiration_s * 1000)
    query = (
        Tag.select()
        .join(Repository)
        .join(Namespace, on=(Repository.namespace_user == Namespace.id))
        .where(Tag.repository == repo)
        .where(~(Tag.lifetime_end_ms >> None), Tag.lifetime_end_ms <= expired_clause)
    )

    # Defense-in-depth: never GC immutable tags when they should not expire
    if features.IMMUTABLE_TAGS and not config.app_config.get(
        "FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE", False
    ):
        query = query.where(Tag.immutable == False)  # noqa: E712

    return query


def set_tag_end_ms(tag, end_ms):
    """
    Sets the end timestamp for a tag.

    Should only be called by change_tag_expiration or tests.
    """

    with db_transaction():
        # clean notifications for tag expiry
        delete_tag_notifications_for_tag(tag)

        updated = (
            Tag.update(lifetime_end_ms=end_ms)
            .where(Tag.id == tag)
            .where(Tag.lifetime_end_ms == tag.lifetime_end_ms)
            .execute()
        )
        if updated != 1:
            return (None, False)

        return (tag.lifetime_end_ms, True)


def find_repository_with_garbage(limit_to_gc_policy_s):
    """Returns a repository that has garbage (defined as an expired Tag that is past
    the repo's namespace's expiration window) or None if none.
    """
    expiration_timestamp = get_epoch_timestamp_ms() - (limit_to_gc_policy_s * 1000)

    try:
        candidates = (
            Tag.select(Tag.repository, can_use_read_replica=True)
            .join(Repository)
            .join(Namespace, on=(Repository.namespace_user == Namespace.id))
            .where(
                ~(Tag.lifetime_end_ms >> None),
                (Tag.lifetime_end_ms <= expiration_timestamp),
                (Namespace.removed_tag_expiration_s == limit_to_gc_policy_s),
                (Namespace.enabled == True),
                (Repository.state != RepositoryState.MARKED_FOR_DELETION),
            )
            .limit(GC_CANDIDATE_COUNT)
            .distinct()
        )

        # Skip repos where the only expired tags are immutable and should not expire
        if features.IMMUTABLE_TAGS and not config.app_config.get(
            "FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE", False
        ):
            candidates = candidates.where(Tag.immutable == False)  # noqa: E712

        candidates = candidates.alias("candidates")

        found = (
            Tag.select(candidates.c.repository_id, can_use_read_replica=True)
            .from_(candidates)
            .order_by(db_random_func())
            .get()
        )

        if found is None:
            return

        return Repository.get(Repository.id == found.repository_id)
    except Tag.DoesNotExist:
        return None
    except Repository.DoesNotExist:
        return None


def get_tags_within_timemachine_window(repo_id, tag_name, manifest_id, timemaching_window_ms):
    if timemaching_window_ms == 0:
        return []

    now_ms = get_epoch_timestamp_ms()
    return (
        Tag.select(Tag.id, Tag.immutable)
        .where(Tag.name == tag_name)
        .where(Tag.repository == repo_id)
        .where(Tag.manifest == manifest_id)
        .where(Tag.lifetime_end_ms <= now_ms)
        .where(Tag.lifetime_end_ms > now_ms - timemaching_window_ms)
    )


def remove_tag_from_timemachine(
    repo_id, tag_name, manifest_id, include_submanifests=False, is_alive=False
):
    try:
        namespace = (
            User.select(User.removed_tag_expiration_s)
            .join(Repository, on=(Repository.namespace_user == User.id))
            .where(Repository.id == repo_id)
            .get()
        )
    except User.DoesNotExist:
        return False

    time_machine_ms = namespace.removed_tag_expiration_s * 1000
    now_ms = get_epoch_timestamp_ms()

    # Increment used to create unique lifetime_end_ms entries because of
    # tag_repository_id_name_lifetime_end_ms index
    increment = 1
    updated = False
    if is_alive:

        # Ensure the tag is actually alive
        alive_tag = get_tag(repo_id, tag_name)
        if alive_tag is None:
            return False

        # Check if the tag is immutable - skip deletion if so
        if features.IMMUTABLE_TAGS and alive_tag.immutable:
            logger.info(
                "Skipping permanent deletion of immutable tag '%s' in repository %s",
                tag_name,
                repo_id,
            )
            return False

        with db_transaction():
            # Clear pull statistics for permanently deleted tag
            if features.IMAGE_PULL_STATS:
                TagPullStatistics.delete().where(
                    TagPullStatistics.repository == repo_id,
                    TagPullStatistics.tag_name == tag_name,
                ).execute()

            # Expire the tag past the time machine window and set hidden=true to
            # prevent it from appearing in tag history
            updated = (
                Tag.update(lifetime_end_ms=now_ms - time_machine_ms)
                .where(Tag.id == alive_tag)
                .where(Tag.lifetime_end_ms == alive_tag.lifetime_end_ms)
                .execute()
            )
            if updated != 1:
                return False
            else:
                updated = True
    else:
        # Update all tags with matching name and manifest with a expiry outside the time machine
        # window
        with db_transaction():
            # Clear pull statistics for permanently deleted tags
            if features.IMAGE_PULL_STATS:
                TagPullStatistics.delete().where(
                    TagPullStatistics.repository == repo_id,
                    TagPullStatistics.tag_name == tag_name,
                ).execute()

            # Collect all tags first to check immutability before any updates
            tags_to_update = list(
                get_tags_within_timemachine_window(repo_id, tag_name, manifest_id, time_machine_ms)
            )

            # Filter out immutable tags and log
            if features.IMMUTABLE_TAGS:
                mutable_tags = []
                for tag in tags_to_update:
                    if tag.immutable:
                        logger.info(
                            "Skipping permanent deletion of immutable tag '%s' in repository %s",
                            tag_name,
                            repo_id,
                        )
                    else:
                        mutable_tags.append(tag)
                tags_to_update = mutable_tags

            # Update all mutable tags
            for tag in tags_to_update:
                Tag.update(lifetime_end_ms=now_ms - time_machine_ms - increment).where(
                    Tag.id == tag
                ).execute()
                updated = True
                increment = increment + 1

    if updated and include_submanifests:
        reset_child_manifest_expiration(repo_id, manifest_id, now_ms - time_machine_ms)

    if updated:
        reset_referrer_manifest_expiration(repo_id, manifest_id, now_ms - time_machine_ms)

    return updated


def _manifest_has_live_reference(repo_id, manifest_id, now_ms=None):
    """
    Returns True if the manifest has a remaining live reference: an alive
    visible tag of its own, or an alive visible tag on a manifest that
    references it as a child.

    The child-of-parent check mirrors oci.manifest._lookup_manifest, which
    resolves a per-arch manifest through its tagged manifest index, so that
    referrer expiry never drops signatures of images that are still served
    (e.g. a per-arch manifest that lost its own alias but is still pulled
    through a tagged index). Hidden tags are intentionally excluded: the
    short-lived $temp-* tags created for by-digest pushes must not keep
    referrers of an otherwise untagged subject alive.
    """
    if now_ms is None:
        now_ms = get_epoch_timestamp_ms()

    alive_clause = (Tag.lifetime_end_ms >> None) | (Tag.lifetime_end_ms > now_ms)

    if (
        Tag.select(Tag.id)
        .where(
            Tag.repository == repo_id,
            Tag.manifest == manifest_id,
            Tag.hidden == False,  # noqa: E712
            alive_clause,
        )
        .exists()
    ):
        return True

    # Alive visible tag on a manifest that references this manifest as a child.
    return (
        Tag.select(Tag.id)
        .join(ManifestChild, on=(ManifestChild.manifest == Tag.manifest))
        .where(
            Tag.repository == repo_id,
            ManifestChild.repository == repo_id,
            ManifestChild.child_manifest == manifest_id,
            Tag.hidden == False,  # noqa: E712
            alive_clause,
        )
        .exists()
    )


def _collect_referrer_subject_targets(repo_id, manifest_id, manifest_digest):
    """
    Returns (manifest_id, digest) pairs for the given manifest and its
    transitive children (members of manifest lists/indexes).

    Referrers of children are expired alongside the subject itself because a
    child manifest is only pullable through a tagged parent: when the parent
    loses its last tag, the children (and their referrers, e.g. from
    `cosign sign --recursive`) become unreachable too. Each target is still
    guarded by its own liveness check, so a child that keeps another live
    reference (its own alias, or another alive parent) is not affected.
    """
    targets = [(manifest_id, manifest_digest)]
    seen = {manifest_id}
    frontier = [manifest_id]
    while frontier:
        child_rows = (
            Manifest.select(Manifest.id, Manifest.digest)
            .join(ManifestChild, on=(ManifestChild.child_manifest == Manifest.id))
            .where(ManifestChild.repository == repo_id, ManifestChild.manifest << frontier)
        )
        frontier = []
        for child in child_rows:
            if child.id in seen:
                continue
            seen.add(child.id)
            targets.append((child.id, child.digest))
            frontier.append(child.id)
    return targets


def _lookup_referrers(repo_id, subject_digest):
    """
    Returns the manifests in the repository whose subject is the given digest.

    Materialized as a list to avoid IN (SELECT ...) inside an UPDATE, which
    triggers the transitive-modification guard in GC tests and is rejected by
    MySQL (error 1093) when the subquery reads the table being updated.
    """
    return list(
        Manifest.select(Manifest.id, Manifest.digest).where(
            Manifest.repository == repo_id,
            Manifest.subject == subject_digest,
        )
    )


def _invalidate_manifest_pull_cache(repository_id, digests):
    """
    Drops cached manifest pulls for the given digests.

    lookup_cached_manifest_by_digest stores a successful pull for
    repository_manifest_cache_ttl (default 300s). Autoprune deletes tags
    through oci.tag.delete_tag, which does not invalidate that entry, so a
    referrer whose $temp-* tag was just expired stays pullable until the
    cache expires. Invalidation is best-effort and runs after the expiry
    transaction commits.
    """
    unique_digests = list(dict.fromkeys(digest for digest in digests if digest))
    if not unique_digests:
        return

    try:
        from app import model_cache
        from data.cache.cache_key import for_repository_manifest
    except Exception:
        logger.debug("model cache unavailable; skipping manifest pull cache invalidation")
        return

    if model_cache is None:
        return

    cache_config = getattr(model_cache, "cache_config", None) or {}
    for digest in unique_digests:
        try:
            model_cache.invalidate(for_repository_manifest(repository_id, digest, cache_config))
        except Exception:
            logger.warning(
                "Failed to invalidate manifest pull cache for repository %s digest %s",
                repository_id,
                digest,
            )


def _resolve_manifest_id_and_digest(manifest):
    """
    Normalizes a manifest argument that is either a Manifest row or a raw
    manifest ID into (id, digest), or None if the manifest no longer exists.
    """
    try:
        return (manifest.id, manifest.digest)
    except AttributeError:
        row = Manifest.select(Manifest.id, Manifest.digest).where(Manifest.id == manifest)
        try:
            found = row.get()
        except Manifest.DoesNotExist:
            return None
        return (found.id, found.digest)


def reset_referrer_manifest_expiration(repository_id, manifest, expiration=None):
    """
    Expires $temp-* hidden tags on referrer manifests whose subject is the
    given manifest (or one of its transitive children), allowing GC to
    reclaim them.

    A target's referrers are only expired when the target is no longer
    pullable, per _manifest_has_live_reference. Must use the same
    ("retarget_tag", repository_id) advisory lock as retarget_tag so the
    liveness check cannot race with a concurrent push that creates a new
    alive alias on this manifest. Re-acquiring from a caller that already
    holds the lock is safe (pg_advisory_xact_lock is re-entrant within a
    transaction).
    """
    now_ms = get_epoch_timestamp_ms()
    expiry_ms = now_ms if expiration is None else expiration
    repo_id = getattr(repository_id, "id", repository_id)

    resolved = _resolve_manifest_id_and_digest(manifest)
    if resolved is None:
        return

    expired_digests = []
    with db_transaction():
        # Serialize with retarget_tag: same namespace+key closes the check-then-act race.
        lock_id = compute_advisory_lock_id("retarget_tag", repo_id)
        db_advisory_xact_lock(lock_id)

        for target_id, target_digest in _collect_referrer_subject_targets(repo_id, *resolved):
            if _manifest_has_live_reference(repo_id, target_id, now_ms):
                continue

            referrers = _lookup_referrers(repo_id, target_digest)
            if not referrers:
                continue

            updated = (
                Tag.update(lifetime_end_ms=expiry_ms)
                .where(
                    Tag.repository == repo_id,
                    Tag.manifest.in_([referrer.id for referrer in referrers]),
                    Tag.name.startswith("$temp-"),
                    Tag.hidden == True,
                    (Tag.lifetime_end_ms >> None) | (Tag.lifetime_end_ms > expiry_ms),
                )
                .execute()
            )
            if updated:
                expired_digests.extend(referrer.digest for referrer in referrers)

    _invalidate_manifest_pull_cache(repo_id, expired_digests)


def revive_referrer_manifest_expiration(repository_id, manifest):
    """
    Clears the expiration of $temp-* hidden tags on referrer manifests whose
    subject is the given manifest (or one of its transitive children).

    retarget_tag calls this whenever it creates a new alive tag, so referrers
    expired when the subject previously lost its last live reference (e.g. a
    time-machine restore of a deleted tag) are kept once the subject is
    pullable again. Restoring NULL is the original state: subject-bearing
    referrers are created with non-expiring hidden temp tags
    (get_or_create_manifest passes skip_expiration for manifests with a
    subject). Expiry is re-applied whenever the subject loses its last live
    reference again.

    Uses the same ("retarget_tag", repository_id) advisory lock as
    reset_referrer_manifest_expiration to serialize against concurrent
    expiry.
    """
    repo_id = getattr(repository_id, "id", repository_id)

    resolved = _resolve_manifest_id_and_digest(manifest)
    if resolved is None:
        return

    with db_transaction():
        lock_id = compute_advisory_lock_id("retarget_tag", repo_id)
        db_advisory_xact_lock(lock_id)

        for _target_id, target_digest in _collect_referrer_subject_targets(repo_id, *resolved):
            referrers = _lookup_referrers(repo_id, target_digest)
            if not referrers:
                continue

            Tag.update(lifetime_end_ms=None).where(
                Tag.repository == repo_id,
                Tag.manifest.in_([referrer.id for referrer in referrers]),
                Tag.name.startswith("$temp-"),
                Tag.hidden == True,
                ~(Tag.lifetime_end_ms >> None),
            ).execute()


def expire_orphaned_referrer_temp_tags(repository_id):
    """
    GC-time sweep: expires $temp-* hidden tags on referrer manifests whose
    subject is no longer pullable, and returns the number of tags expired.

    This covers subjects that lose their last alias without an explicit tag
    deletion, which the eager expiry in reset_referrer_manifest_expiration
    never sees (e.g. a tag expiring on its own after a user-configured tag
    expiration).

    Uses the same ("retarget_tag", repository_id) advisory lock as
    reset_referrer_manifest_expiration so the liveness check cannot race
    with a concurrent push.
    """
    repo_id = getattr(repository_id, "id", repository_id)
    now_ms = get_epoch_timestamp_ms()
    expired = 0
    expired_digests = []

    with db_transaction():
        lock_id = compute_advisory_lock_id("retarget_tag", repo_id)
        db_advisory_xact_lock(lock_id)

        referrers_by_subject = {}
        for row in Manifest.select(Manifest.id, Manifest.digest, Manifest.subject).where(
            Manifest.repository == repo_id,
            ~(Manifest.subject >> None),
        ):
            referrers_by_subject.setdefault(row.subject, []).append(row)

        if not referrers_by_subject:
            return 0

        subject_ids = {
            row.digest: row.id
            for row in Manifest.select(Manifest.id, Manifest.digest).where(
                Manifest.repository == repo_id,
                Manifest.digest << list(referrers_by_subject.keys()),
            )
        }

        for subject_digest, referrers in referrers_by_subject.items():
            subject_id = subject_ids.get(subject_digest)
            if subject_id is not None and _manifest_has_live_reference(repo_id, subject_id, now_ms):
                continue

            updated = (
                Tag.update(lifetime_end_ms=now_ms)
                .where(
                    Tag.repository == repo_id,
                    Tag.manifest.in_([referrer.id for referrer in referrers]),
                    Tag.name.startswith("$temp-"),
                    Tag.hidden == True,
                    (Tag.lifetime_end_ms >> None) | (Tag.lifetime_end_ms > now_ms),
                )
                .execute()
            )
            expired += updated
            if updated:
                expired_digests.extend(referrer.digest for referrer in referrers)

    _invalidate_manifest_pull_cache(repo_id, expired_digests)
    return expired


def reset_child_manifest_expiration(repository_id, manifest, expiration=None):
    """
    Resets the expirations of temporary tags targeting the child manifests.
    """
    if not config.app_config.get("RESET_CHILD_MANIFEST_EXPIRATION", True):
        return

    with db_transaction():
        # pylint: disable-next=not-an-iterable
        for child_manifest in get_child_manifests(repository_id, manifest):
            expiry_ms = get_epoch_timestamp_ms() if expiration is None else expiration
            Tag.update(lifetime_end_ms=expiry_ms).where(
                Tag.repository == repository_id,
                Tag.manifest == child_manifest.child_manifest,
                Tag.lifetime_end_ms > expiry_ms,
                Tag.name.startswith("$temp-"),
                Tag.hidden == True,
            ).execute()


def fetch_paginated_autoprune_repo_tags_by_number(
    repo_id,
    max_tags_allowed: int,
    items_per_page,
    page,
    tag_pattern=None,
    tag_pattern_matches=True,
    exclude_tags=None,
):
    """
    Fetch repository's active tags sorted by creation date & are more than max_tags_allowed
    """
    try:
        tags_offset = max_tags_allowed + ((page - 1) * items_per_page)
        now_ms = get_epoch_timestamp_ms()
        query = (
            Tag.select(Tag.id, Tag.name).where(
                Tag.repository_id == repo_id,
                (Tag.lifetime_end_ms >> None) | (Tag.lifetime_end_ms > now_ms),
                Tag.hidden == False,
                Tag.immutable == False,
                _not_cosign_tag_schema_clause(),
            )
            # TODO: Ignoring type error for now, but it seems order_by doesn't
            # return anything to be modified by offset. Need to investigate
            .order_by(Tag.lifetime_start_ms.desc())  # type: ignore[func-returns-value]
        )

        if exclude_tags and len(exclude_tags) > 0:
            query = query.where(Tag.name.not_in([tag.name for tag in exclude_tags]))

        if tag_pattern is not None:
            query = db_regex_search(
                Tag.select(query.c.name).from_(query),
                query.c.name,
                tag_pattern,
                tags_offset,
                items_per_page,
                matches=tag_pattern_matches,
            )
        else:
            query = query.offset(tags_offset).limit(items_per_page)
        return list(query)
    except Exception as err:
        raise Exception(
            f"Error fetching repository tags by number for repository id: {repo_id} with error as: {str(err)}"
        )


def fetch_paginated_autoprune_repo_tags_older_than_ms(
    repo_id,
    tag_lifetime_ms: int,
    items_per_page=100,
    page: int = 1,
    tag_pattern=None,
    tag_pattern_matches=True,
):
    """
    Return repository's active tags older than tag_lifetime_ms
    """
    try:
        tags_offset = items_per_page * (page - 1)
        now_ms = get_epoch_timestamp_ms()
        query = Tag.select(Tag.id, Tag.name).where(
            Tag.repository_id == repo_id,
            (Tag.lifetime_end_ms >> None) | (Tag.lifetime_end_ms > now_ms),
            (now_ms - Tag.lifetime_start_ms) > tag_lifetime_ms,
            Tag.hidden == False,
            Tag.immutable == False,
            _not_cosign_tag_schema_clause(),
        )
        if tag_pattern is not None:
            query = db_regex_search(
                query,
                Tag.name,
                tag_pattern,
                tags_offset,
                items_per_page,
                matches=tag_pattern_matches,
            )
        else:
            query = query.offset(tags_offset).limit(items_per_page)  # type: ignore[func-returns-value]
        return list(query)
    except Exception as err:
        raise Exception(
            f"Error fetching repository tags by creation date for repository id: {repo_id} with error as: {str(err)}"
        )


def fetch_repo_tags_for_image_expiry_expiry_event(repo_id, days, notified_tags):
    """
    notified_tags refer to the tags that were already notified for the event
    Return query to fetch repository's distinct active tags that are expiring in x number days
    """
    try:
        future_ms = (datetime.datetime.now() + datetime.timedelta(days=days)).timestamp() * 1000
        now_ms = get_epoch_timestamp_ms()
        query = (
            Tag.select(Tag.id, Tag.name)
            .where(
                Tag.repository_id == repo_id,
                (~(Tag.lifetime_end_ms >> None)),  # filter for tags where expiry is set
                Tag.lifetime_end_ms > now_ms,  # filter expired tags
                Tag.lifetime_end_ms <= future_ms,
                Tag.hidden == False,
                Tag.id.not_in(notified_tags),
            )
            .distinct()
        )
        return list(query)
    except Exception as err:
        raise Exception(
            f"Error fetching repository tags repository id: {repo_id} with error as: {str(err)}"
        )


def is_tag_immutable(repository_id: int, tag_name: str) -> bool | None:
    """
    Returns whether the tag with the given name is immutable.

    Returns None if the tag does not exist.
    """
    tag = get_tag(repository_id, tag_name)
    if tag is None:
        return None
    return tag.immutable


def set_tag_immutable(
    repository_id: int, tag_name: str, immutable: bool
) -> tuple[bool | None, bool]:
    """
    Sets the immutability status of a tag.

    Returns (previous_immutable, success) tuple.

    Raises DataModelException if trying to make an expiring tag immutable when
    FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE is False.
    """
    tag = get_tag(repository_id, tag_name)
    if tag is None:
        return (None, False)

    # Block making expiring tag immutable if config disallows coexistence
    if (
        immutable
        and tag.lifetime_end_ms is not None
        and not config.app_config.get("FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE", False)
    ):
        raise DataModelException(
            f"Cannot make tag '{tag_name}' immutable: tag has expiration set. "
            "Clear expiration first or enable FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE."
        )

    previous_immutable = tag.immutable

    if previous_immutable == immutable:
        return (previous_immutable, True)

    updated = (
        Tag.update(immutable=immutable)
        .where(Tag.id == tag.id)
        .where(Tag.immutable == previous_immutable)  # optimistic locking
        .execute()
    )
    if updated != 1:
        return (None, False)

    return (previous_immutable, True)
