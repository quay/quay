from __future__ import annotations

import json
import logging
import os
from collections import namedtuple
from typing import Literal, Optional, overload

from peewee import IntegrityError

import features
from data.database import (
    ExternalNotificationEvent,
    IndexerVersion,
    IndexStatus,
    Manifest,
    ManifestBlob,
    ManifestChild,
    ManifestSecurityStatus,
    Repository,
    RepositoryNotification,
    RepositoryState,
    Tag,
    db_transaction,
    get_epoch_timestamp_ms,
)
from data.model import BlobDoesNotExist, config
from data.model.blob import get_or_create_shared_blob, get_shared_blob
from data.model.oci.label import create_manifest_label
from data.model.oci.retriever import RepositoryContentRetriever
from data.model.oci.tag import (
    create_temporary_tag_if_necessary,
    filter_to_alive_tags,
    get_child_manifests,
)
from data.model.quota import QuotaOperation, update_quota
from data.model.storage import lookup_repo_storages_by_content_checksum
from image.docker.schema1 import ManifestException
from image.docker.schema2 import EMPTY_LAYER_BLOB_DIGEST, EMPTY_LAYER_BYTES
from image.docker.schema2.list import MalformedSchema2ManifestList
from image.shared.interfaces import ManifestInterface, ManifestListInterface
from image.shared.schemautil import non_string_value_keys
from util.validation import is_json

TEMP_TAG_EXPIRATION_SEC = 300  # 5 minutes


logger = logging.getLogger(__name__)


def is_manifest_present(manifest) -> bool:
    """
    Check if manifest content is available (not sparse).

    A manifest is considered "sparse" when it exists in the database but
    has empty manifest_bytes. This typically happens with pull-through proxy
    where child manifests of a manifest list may not be fetched until accessed.

    Args:
        manifest: A Manifest database row or object with manifest_bytes attribute.

    Returns:
        True if the manifest has content, False if it's sparse (empty/missing content).
    """
    manifest_bytes = manifest.manifest_bytes
    return manifest_bytes is not None and manifest_bytes != ""


CreatedManifest = namedtuple("CreatedManifest", ["manifest", "newly_created", "labels_to_apply"])

# Cosign / Sigstore signature artifact types stored as OCI referrers (cosign v3+).
COSIGN_SIGNATURE_ARTIFACT_TYPES = frozenset(
    {
        "application/vnd.dev.sigstore.bundle.v0.3+json",
        "application/vnd.dev.sigstore.bundle.v0.2+json",
        "application/vnd.dev.sigstore.bundle.v0.1+json",
        "application/vnd.dev.sigstore.bundle+json",
        "application/vnd.dev.cosign.simplesigning.v1+json",
    }
)
COSIGN_SIMPLESIGNING_ARTIFACT_TYPE = "application/vnd.dev.cosign.simplesigning.v1+json"
SIGSTORE_BUNDLE_PREDICATE_TYPE_ANNOTATION = "dev.sigstore.bundle.predicateType"
SIGSTORE_BUNDLE_CONTENT_ANNOTATION = "dev.sigstore.bundle.content"
SIGSTORE_BUNDLE_CONTENT_DSSE_ENVELOPE = "dsse-envelope"
SIGSTORE_BUNDLE_CONTENT_MESSAGE_SIGNATURE = "message-signature"
# Cosign v3.0.x ``cosign sign --new-bundle-format`` writes a DSSE-wrapped
# in-toto statement with this predicate, not content=message-signature.
COSIGN_SIGN_PREDICATE_TYPE = "https://sigstore.dev/cosign/sign/v1"

CosignSignature = namedtuple(
    "CosignSignature",
    ["manifest_digest", "artifact_type", "tag_name"],
)


def _is_cosign_signature_artifact_type(artifact_type):
    if not artifact_type:
        return False
    if artifact_type in COSIGN_SIGNATURE_ARTIFACT_TYPES:
        return True
    # Forward-compatible with newer sigstore bundle media types.
    return artifact_type.startswith("application/vnd.dev.sigstore.bundle")


def _manifest_annotations(manifest_bytes):
    if not manifest_bytes:
        return {}
    try:
        parsed = json.loads(manifest_bytes)
    except (TypeError, ValueError):
        return {}
    if not isinstance(parsed, dict):
        return {}
    annotations = parsed.get("annotations") or {}
    if not isinstance(annotations, dict):
        return {}
    return annotations


def _referrer_is_image_signature(artifact_type, manifest_bytes):
    """
    True when a Cosign/Sigstore referrer is an image signature, not an attestation.

    Cosign v3 uses the same Sigstore bundle artifact type for ``cosign sign`` and
    ``cosign attest``. Distinguish using bundle annotations:

    - ``content=message-signature``: image signature (BUNDLE_SPEC)
    - ``predicateType=https://sigstore.dev/cosign/sign/v1``: Cosign 3.0.x
      ``cosign sign`` (DSSE-wrapped sign statement)
    - other ``predicateType`` / ``content=dsse-envelope``: attestations
    """
    if artifact_type == COSIGN_SIMPLESIGNING_ARTIFACT_TYPE:
        return True
    if not _is_cosign_signature_artifact_type(artifact_type):
        return False

    annotations = _manifest_annotations(manifest_bytes)
    predicate_type = annotations.get(SIGSTORE_BUNDLE_PREDICATE_TYPE_ANNOTATION)
    content = annotations.get(SIGSTORE_BUNDLE_CONTENT_ANNOTATION)

    if predicate_type == COSIGN_SIGN_PREDICATE_TYPE:
        return True
    if content == SIGSTORE_BUNDLE_CONTENT_MESSAGE_SIGNATURE:
        return True
    if predicate_type or content == SIGSTORE_BUNDLE_CONTENT_DSSE_ENVELOPE:
        return False
    return True


class CreateManifestException(Exception):
    """
    Exception raised when creating a manifest fails and explicit exception raising is requested.
    """


class _ManifestAlreadyExists(Exception):
    """
    Exception raised to break out of manifest creation due to the manifest already existing.
    """

    def __init__(self, internal_exception):
        self.internal_exception = internal_exception


def find_manifests_for_sec_notification(manifest_digest):
    """
    Finds all manifests matching the given digest that live in a repository with a registered
    notification event for security scan results.
    """

    return (
        Manifest.select(Manifest, Repository)
        .join(Repository)
        .join(RepositoryNotification)
        .where(
            Manifest.digest == manifest_digest,
            RepositoryNotification.event
            == ExternalNotificationEvent.get(name="vulnerability_found"),
        )
    )


def lookup_manifest(
    repository_id,
    manifest_digest,
    allow_dead=False,
    allow_hidden=False,
    require_available=False,
    temp_tag_expiration_sec=TEMP_TAG_EXPIRATION_SEC,
):
    """
    Returns the manifest with the specified digest under the specified repository or None if none.

    If allow_dead is True, then manifests referenced by only dead tags will also be returned. If
    require_available is True, the manifest will be marked with a temporary tag to ensure it remains
    available.
    """
    if not require_available:
        return _lookup_manifest(
            repository_id, manifest_digest, allow_dead=allow_dead, allow_hidden=allow_hidden
        )

    with db_transaction():
        found = _lookup_manifest(
            repository_id, manifest_digest, allow_dead=allow_dead, allow_hidden=allow_hidden
        )
        if found is None:
            return None

        create_temporary_tag_if_necessary(found, temp_tag_expiration_sec)
        return found


def _lookup_manifest(repository_id, manifest_digest, allow_dead=False, allow_hidden=False):
    query = (
        Manifest.select()
        .where(Manifest.repository == repository_id)
        .where(Manifest.digest == manifest_digest)
    )

    if allow_dead:
        try:
            return query.get()
        except Manifest.DoesNotExist:
            return None

    # Try first to filter to those manifests referenced by an alive tag,
    try:
        return filter_to_alive_tags(query.join(Tag), allow_hidden=allow_hidden).get()
    except Manifest.DoesNotExist:
        pass

    # Try referenced as the child of a manifest that has an alive tag.
    query = query.join(ManifestChild, on=(ManifestChild.child_manifest == Manifest.id)).join(
        Tag, on=(Tag.manifest == ManifestChild.manifest)
    )

    query = filter_to_alive_tags(query, allow_hidden=allow_hidden)

    try:
        return query.get()
    except Manifest.DoesNotExist:
        return None


def lookup_manifest_referrers(repository_id, manifest_digest, artifact_type=None):
    query = (
        Manifest.select()
        .where(Manifest.repository == repository_id)
        .where(Manifest.subject == manifest_digest)
    )
    if artifact_type is not None:
        query = query.where(Manifest.artifact_type == artifact_type)

    return query


def lookup_cosign_signatures_for_digests(repository_id, digests):
    """
    Batch-lookup Cosign signatures for the given image manifest digests.

    Returns a dict mapping each signed image digest to a CosignSignature.

    Covers:
      - Cosign v3+: OCI referrers where Manifest.subject matches the digest and
        artifact_type is a known Sigstore/Cosign signature type (no visible .sig tag).
      - Cosign v2 tag schema: alive tags named ``sha256-<hex>.sig``.

    Digests with no matching signature are omitted from the result. When multiple
    signature artifacts exist for one digest, the first found is returned (referrers
    take precedence over classic .sig tags).
    """
    if not digests:
        return {}

    digests = list({digest for digest in digests if digest})
    if not digests:
        return {}

    result = {}

    # Cosign v3+ / OCI 1.1 referrers (subject-based, typically hidden $temp-* tags).
    referrers = Manifest.select(
        Manifest.digest,
        Manifest.subject,
        Manifest.artifact_type,
        Manifest.manifest_bytes,
    ).where(
        Manifest.repository == repository_id,
        Manifest.subject << digests,
    )

    for referrer in referrers:
        if not _referrer_is_image_signature(referrer.artifact_type, referrer.manifest_bytes):
            continue
        if referrer.subject in result:
            continue
        result[referrer.subject] = CosignSignature(
            manifest_digest=referrer.digest,
            artifact_type=referrer.artifact_type,
            tag_name=None,
        )

    # Cosign v2 classic tag schema: sha256-<hex>.sig
    missing = [digest for digest in digests if digest not in result]
    if not missing:
        return result

    sig_tag_name_to_digest = {}
    for digest in missing:
        if not digest.startswith("sha256:"):
            continue
        hex_digest = digest.split(":", 1)[1]
        sig_tag_name_to_digest["sha256-%s.sig" % hex_digest] = digest

    if not sig_tag_name_to_digest:
        return result

    query = (
        Tag.select(Tag, Manifest)
        .join(Manifest)
        .where(
            Tag.repository == repository_id,
            Tag.name << list(sig_tag_name_to_digest.keys()),
        )
    )
    query = filter_to_alive_tags(query)

    for tag in query:
        subject_digest = sig_tag_name_to_digest.get(tag.name)
        if subject_digest is None or subject_digest in result:
            continue
        result[subject_digest] = CosignSignature(
            manifest_digest=tag.manifest.digest,
            artifact_type=tag.manifest.artifact_type,
            tag_name=tag.name,
        )

    return result


@overload
def create_manifest(
    repository_id: int,
    manifest: ManifestInterface | ManifestListInterface,
    raise_on_error: Literal[True] = ...,
) -> Manifest: ...


@overload
def create_manifest(
    repository_id: int,
    manifest: ManifestInterface | ManifestListInterface,
    raise_on_error: Literal[False],
) -> Optional[Manifest]: ...


def create_manifest(
    repository_id: int,
    manifest: ManifestInterface | ManifestListInterface,
    raise_on_error: bool = True,
) -> Optional[Manifest]:
    """
    Creates a manifest in the database.
    Does not handle sub manifests in a manifest list/index.
    Raises a _ManifestAlreadyExists exception if the manifest has already been created.
    """
    media_type = Manifest.media_type.get_id(manifest.media_type)
    created_manifest = None
    try:
        created_manifest = Manifest.create(
            repository=repository_id,
            digest=manifest.digest,
            media_type=media_type,
            manifest_bytes=manifest.bytes.as_encoded_str(),  # TODO(kleesc): Remove once fully on JSONB only
            config_media_type=manifest.config_media_type,
            layers_compressed_size=manifest.layers_compressed_size,
            subject_backfilled=True,  # TODO(kleesc): Remove once backfill is done
            subject=(
                manifest.subject.digest if manifest.subject else None
            ),  # TODO(kleesc): Remove once fully on JSONB only
            artifact_type_backfilled=True,  # TODO(kleesc): Remove once backfill is done
            artifact_type=(
                manifest.artifact_type if manifest.artifact_type else None
            ),  # TODO(kleesc): Remove once fully on JSONB only
        )
    except IntegrityError as e:
        # NOTE: An IntegrityError means (barring a bug) that the manifest was created by
        # another caller while we were attempting to create it. Since we need to return
        # the manifest, we raise a specialized exception here to break out of the
        # transaction so we can retrieve it.
        if raise_on_error:
            raise _ManifestAlreadyExists(e)

    return created_manifest


def connect_manifests(manifests: list[Manifest], parent: Manifest, repository_id: int):
    """
    Connects manifests to a manifest list.
    Raises a _ManifestAlreadyExists if any of the manifest children already exist.
    """

    # proxy code will send us a raw list of children, if we have multiple identical entries in the list,
    # the insert will fail with a unique constraint violation.
    # we need to make sure that duplicates are removed from the list

    children = []
    deduped_list = set()
    for manifest in manifests:
        if manifest.id not in deduped_list:
            deduped_list.add(manifest.id)
            children.append(
                dict(manifest=parent, child_manifest=manifest, repository=repository_id)
            )
    if not children:
        return

    try:
        ManifestChild.insert_many(children).execute()
    except IntegrityError as e:
        raise _ManifestAlreadyExists(e)


def is_child_manifest(manifest_id: int):
    return ManifestChild.select().where(ManifestChild.child_manifest == manifest_id).exists()


def connect_blobs(manifest: Manifest, blob_ids: set[int], repository_id: int):
    manifest_blobs = [
        dict(manifest=manifest, repository=repository_id, blob=blob_id) for blob_id in blob_ids
    ]
    try:
        ManifestBlob.insert_many(manifest_blobs).execute()
    except IntegrityError as e:
        raise _ManifestAlreadyExists(e)


def _link_mirrored_children(parent, digests):
    """Link newly pushed children when a mirror reuses a previously sparse index."""
    # A child that's only protected by a temporary upload tag would otherwise
    # become unreachable after that tag expires. Keep duplicate pushes idempotent.
    for offset in range(0, len(digests), 250):
        children = Manifest.select(Manifest.id).where(
            Manifest.repository == parent.repository_id,
            Manifest.digest.in_(digests[offset : offset + 250]),
            Manifest.manifest_bytes != "",
            Manifest.id.not_in(get_child_manifests(parent.repository_id, parent.id)),
        )
        links = [
            dict(repository=parent.repository_id, manifest=parent.id, child_manifest=child.id)
            for child in children
        ]
        if links:
            ManifestChild.insert_many(links).on_conflict_ignore().execute()


def get_or_create_manifest(
    repository_id,
    manifest_interface_instance,
    storage,
    temp_tag_expiration_sec=TEMP_TAG_EXPIRATION_SEC,
    for_tagging=False,
    raise_on_error=False,
    retriever=None,
):
    """
    Returns a CreatedManifest for the manifest in the specified repository with the matching digest
    (if it already exists) or, if not yet created, creates and returns the manifest.

    Returns None if there was an error creating the manifest, unless raise_on_error is specified,
    in which case a CreateManifestException exception will be raised instead to provide more
    context to the error.

    Note that *all* blobs referenced by the manifest must exist already in the repository or this
    method will fail with a None.
    """
    existing = lookup_manifest(
        repository_id,
        manifest_interface_instance.digest,
        allow_dead=True,
        require_available=True,
        temp_tag_expiration_sec=temp_tag_expiration_sec,
    )
    if existing is not None:
        if (
            for_tagging
            and isinstance(manifest_interface_instance, ManifestListInterface)
            and existing.repository.state in (RepositoryState.MIRROR, RepositoryState.ORG_MIRROR)
        ):
            _link_mirrored_children(existing, manifest_interface_instance.child_manifest_digests())
        return CreatedManifest(manifest=existing, newly_created=False, labels_to_apply=None)

    return _create_manifest(
        repository_id,
        manifest_interface_instance,
        storage,
        temp_tag_expiration_sec,
        for_tagging=for_tagging,
        raise_on_error=raise_on_error,
        retriever=retriever,
    )


def _create_manifest(
    repository_id,
    manifest_interface_instance,
    storage,
    temp_tag_expiration_sec=TEMP_TAG_EXPIRATION_SEC,
    for_tagging=False,
    raise_on_error=False,
    retriever=None,
):
    # Validate the manifest.
    retriever = retriever or RepositoryContentRetriever.for_repository(repository_id, storage)
    try:
        manifest_interface_instance.validate(retriever)
    except (ManifestException, MalformedSchema2ManifestList, BlobDoesNotExist, IOError) as ex:
        logger.exception("Could not validate manifest `%s`", manifest_interface_instance.digest)
        if raise_on_error:
            raise CreateManifestException(str(ex))

        return None

    # read the manifest's labels before anything is written: a failure here must reject the manifest
    # rather than leave it stored without its labels.
    try:
        manifest_labels = manifest_interface_instance.get_manifest_labels(retriever)
    except ManifestException as ex:
        logger.exception(
            "Could not load labels for manifest `%s`",
            manifest_interface_instance.digest,
        )
        if raise_on_error:
            raise CreateManifestException(str(ex))

        return None

    non_string_keys = non_string_value_keys(manifest_labels)

    if non_string_keys:
        msg = f"label values must be strings: {', '.join(non_string_keys)}"
        if raise_on_error:
            raise CreateManifestException(msg)

        return None

    # Load, parse and get/create the child manifests, if any.
    child_manifest_refs = manifest_interface_instance.child_manifests(retriever)
    child_manifest_rows = {}
    child_manifest_label_dicts = []

    if child_manifest_refs is not None:
        for child_manifest_ref in child_manifest_refs:
            # Load and parse the child manifest.
            try:
                child_manifest = child_manifest_ref.manifest_obj
            except (
                ManifestException,
                MalformedSchema2ManifestList,
                BlobDoesNotExist,
                IOError,
            ) as ex:
                logger.exception(
                    "Could not load manifest list for manifest `%s`",
                    manifest_interface_instance.digest,
                )
                if raise_on_error:
                    raise CreateManifestException(str(ex))

                return None

            # Skip manifests that were not loaded (e.g., due to sparse index configuration).
            if child_manifest is None:
                continue

            # Retrieve its labels. A child that is already stored but cannot be parsed (it was written
            # before manifests were validated ahead of the commit) must not block the push;
            # a new child is validated when it's created below.
            try:
                labels = child_manifest.get_manifest_labels(retriever)
            except ManifestException as me:
                logger.warning(
                    "Could not load labels for child manifest `%s` of `%s`; ignoring: `%s`",
                    child_manifest.digest,
                    manifest_interface_instance.digest,
                    me,
                )
                labels = {}

            if labels is None and not isinstance(child_manifest, ManifestListInterface):
                if raise_on_error:
                    raise CreateManifestException("Unable to retrieve manifest labels")

                logger.exception("Could not load manifest labels for child manifest")
                return None

            # Get/create the child manifest in the database.
            child_manifest_info = get_or_create_manifest(
                repository_id, child_manifest, storage, raise_on_error=raise_on_error
            )
            if child_manifest_info is None:
                if raise_on_error:
                    raise CreateManifestException("Unable to retrieve child manifest")

                logger.error("Could not get/create child manifest")
                return None

            child_manifest_rows[child_manifest_info.manifest.digest] = child_manifest_info.manifest
            child_manifest_label_dicts.append(labels or {})

    # Build the map from required blob digests to the blob objects.
    blob_map = _build_blob_map(
        repository_id,
        manifest_interface_instance,
        retriever,
        storage,
        raise_on_error,
        require_empty_layer=False,
    )
    if blob_map is None:
        return None

    # Create the manifest and its blobs.
    storage_ids = {storage.id for storage in list(blob_map.values())}

    # Get the storage sizes
    blob_sizes = {}
    if features.QUOTA_MANAGEMENT:
        for storage in list(blob_map.values()):
            blob_sizes[storage.id] = storage.image_size

    # Check for the manifest, in case it was created since we checked earlier.
    try:
        manifest = Manifest.get(repository=repository_id, digest=manifest_interface_instance.digest)
        return CreatedManifest(manifest=manifest, newly_created=False, labels_to_apply=None)
    except Manifest.DoesNotExist:
        pass

    try:
        with db_transaction():
            manifest = create_manifest(repository_id, manifest_interface_instance)

            if storage_ids:
                connect_blobs(manifest, storage_ids, repository_id)

            # Add blob sizes if quota management is enabled
            update_quota(repository_id, manifest.id, blob_sizes, QuotaOperation.ADD)

            if child_manifest_rows:
                connect_manifests(child_manifest_rows.values(), manifest, repository_id)

            ManifestSecurityStatus.create(
                manifest=manifest.id,
                repository=repository_id,
                index_status=IndexStatus.PENDING,
                indexer_hash="",
                indexer_version=IndexerVersion.V4,
                error_json={},
                metadata_json={},
            )

            # If this manifest is being created not for immediate tagging, add a temporary tag to the
            # manifest to ensure it isn't being GCed. If the manifest *is* for tagging, then since we're
            # creating a new one here, it cannot be GCed (since it isn't referenced by anything yet), so
            # its safe to elide the temp tag operation. If we ever change GC code to collect *all* manifests
            # in a repository for GC, then we will have to reevaluate this optimization at that time.
            if not for_tagging:
                create_temporary_tag_if_necessary(
                    manifest,
                    temp_tag_expiration_sec,
                    skip_expiration=manifest_interface_instance.subject is not None,
                )

        # Define the labels for the manifest (if any).
        # TODO: Once the old data model is gone, turn this into a batch operation and make the label
        # application to the manifest occur under the transaction.
        if manifest_labels:
            for key, value in manifest_labels.items():
                # NOTE: There can technically be empty label keys via Dockerfile's. We ignore any
                # such `labels`, as they don't really mean anything.
                if not key:
                    continue

                media_type = "application/json" if is_json(value) else "text/plain"
                create_manifest_label(manifest, key, value, "manifest", media_type)

        # Return the dictionary of labels to apply (i.e. those labels that cause an action to be taken
        # on the manifest or its resulting tags). We only return those labels either defined on
        # the manifest or shared amongst all the child manifests. We intersect amongst all child manifests
        # to ensure that any action performed is defined in all manifests.
        labels_to_apply = manifest_labels or {}
        if child_manifest_label_dicts:
            labels_to_apply = child_manifest_label_dicts[0].items()
            for child_manifest_label_dict in child_manifest_label_dicts[1:]:
                # Intersect the key+values of the labels to ensure we get the exact same result
                # for all the child manifests.
                labels_to_apply = labels_to_apply & child_manifest_label_dict.items()

            labels_to_apply = dict(labels_to_apply)

        return CreatedManifest(
            manifest=manifest, newly_created=True, labels_to_apply=labels_to_apply
        )
    except _ManifestAlreadyExists as mae:
        try:
            manifest = Manifest.get(
                repository=repository_id, digest=manifest_interface_instance.digest
            )
        except Manifest.DoesNotExist:
            # NOTE: If we've reached this point, then somehow we had an IntegrityError without it
            # being due to a duplicate manifest. We therefore log the error.
            logger.error(
                "Got integrity error when trying to create manifest: %s", mae.internal_exception
            )
            if raise_on_error:
                raise CreateManifestException(
                    "Attempt to create an invalid manifest. Please report this issue."
                )

            return None

        return CreatedManifest(manifest=manifest, newly_created=False, labels_to_apply=None)


def _build_blob_map(
    repository_id,
    manifest_interface_instance,
    retriever,
    storage,
    raise_on_error=False,
    require_empty_layer=True,
):
    """Builds a map containing the digest of each blob referenced by the given manifest,
    to its associated Blob row in the database. This method also verifies that the blob
    is accessible under the given repository. Returns None on error (unless raise_on_error
    is specified). If require_empty_layer is set to True, the method will check if the manifest
    references the special shared empty layer blob and, if so, add it to the map. Otherwise,
    the empty layer blob is only returned if it was *explicitly* referenced in the manifest.
    This is necessary because Docker V2_2/OCI manifests can implicitly reference an empty blob
    layer for image layers that only change metadata.
    """

    # Ensure all the blobs in the manifest exist.
    digests = set(manifest_interface_instance.local_blob_digests)
    blob_map = {}

    # If the special empty layer is required, simply load it directly. This is much faster
    # than trying to load it on a per repository basis, and that is unnecessary anyway since
    # this layer is predefined.
    if EMPTY_LAYER_BLOB_DIGEST in digests:
        digests.remove(EMPTY_LAYER_BLOB_DIGEST)
        blob_map[EMPTY_LAYER_BLOB_DIGEST] = get_shared_blob(EMPTY_LAYER_BLOB_DIGEST)
        if not blob_map[EMPTY_LAYER_BLOB_DIGEST]:
            if raise_on_error:
                raise CreateManifestException("Unable to retrieve specialized empty blob")

            logger.warning("Could not find the special empty blob in storage")
            return None

    if digests:
        query = lookup_repo_storages_by_content_checksum(repository_id, digests, with_uploads=True)
        blob_map.update({s.content_checksum: s for s in query})
        for digest_str in digests:
            if digest_str not in blob_map:
                logger.warning(
                    "Unknown blob `%s` under manifest `%s` for repository `%s`",
                    digest_str,
                    manifest_interface_instance.digest,
                    repository_id,
                )

                if raise_on_error:
                    raise CreateManifestException("Unknown blob `%s`" % digest_str)

                return None

    # Special check: If the empty layer blob is needed for this manifest, add it to the
    # blob map. This is necessary because Docker decided to elide sending of this special
    # empty layer in schema version 2, but we need to have it referenced for schema version 1.
    if require_empty_layer and EMPTY_LAYER_BLOB_DIGEST not in blob_map:
        try:
            requires_empty_layer = manifest_interface_instance.get_requires_empty_layer_blob(
                retriever
            )
        except ManifestException as ex:
            if raise_on_error:
                raise CreateManifestException(str(ex))

            return None

        if requires_empty_layer is None:
            if raise_on_error:
                raise CreateManifestException("Could not load configuration blob")

            return None

        if requires_empty_layer:
            shared_blob = get_or_create_shared_blob(
                EMPTY_LAYER_BLOB_DIGEST, EMPTY_LAYER_BYTES, storage
            )
            assert shared_blob.content_checksum == EMPTY_LAYER_BLOB_DIGEST
            blob_map[EMPTY_LAYER_BLOB_DIGEST] = shared_blob

    return blob_map
