import json
import logging
import os
import random
import string
from contextlib import contextmanager
from datetime import datetime, timedelta
from unittest.mock import patch as mock_patch

import pytest
from freezegun import freeze_time
from mock import patch
from playhouse.test_utils import assert_query_count

from app import docker_v2_signing_key, model_cache, proxy_cache_blob_queue, storage
from data import database, model
from data.database import (
    ExternalNotificationMethod,
    ImageStorage,
    ImageStorageLocation,
    ImageStoragePlacement,
    Label,
    Manifest,
    ManifestBlob,
    ManifestChild,
    ManifestLabel,
    ManifestPullStatistics,
    MediaType,
    Repository,
    Tag,
    TagNotificationSuccess,
    TagPullStatistics,
    UploadedBlob,
)
from data.model import oci, pull_statistics
from data.model import storage as storage_model
from data.model.oci.test.test_oci_manifest import create_manifest_for_testing
from data.registry_model import registry_model
from data.registry_model.datatypes import RepositoryReference
from digest.digest_tools import sha256_digest
from endpoints.api.repositorynotification_models_pre_oci import pre_oci_model
from image.docker.schema1 import DockerSchema1ManifestBuilder
from image.oci.config import OCIConfig
from image.oci.index import OCIIndexBuilder
from image.oci.manifest import OCIManifestBuilder
from image.shared.schemas import parse_manifest_from_bytes
from test.fixtures import *
from test.helpers import check_transitive_modifications
from util.bytes import Bytes
from util.locking import GlobalLock

ADMIN_ACCESS_USER = "devtable"
PUBLIC_USER = "public"

REPO = "somerepo"


def _set_tag_expiration_policy(namespace, expiration_s):
    namespace_user = model.user.get_user(namespace)
    model.user.change_user_tag_expiration(namespace_user, expiration_s)


@pytest.fixture()
def default_tag_policy(initialized_db):
    _set_tag_expiration_policy(ADMIN_ACCESS_USER, 0)
    _set_tag_expiration_policy(PUBLIC_USER, 0)


def _delete_temp_links(repo):
    """Deletes any temp links to blobs."""
    UploadedBlob.delete().where(UploadedBlob.repository == repo).execute()


def _populate_blob(repo, content):
    assert isinstance(content, bytes)
    digest = sha256_digest(content)
    location = ImageStorageLocation.get(name="local_us")
    storage.put_content(["local_us"], storage.blob_path(digest), content)
    blob = model.blob.store_blob_record_and_temp_link_in_repo(
        repo, digest, location, len(content), 120
    )
    return blob, digest


def create_repository(namespace=ADMIN_ACCESS_USER, name=REPO, **kwargs):
    user = model.user.get_user(namespace)
    repo = model.repository.create_repository(namespace, name, user)

    # Populate the repository with the tags.
    for tag_name, image_ids in kwargs.items():
        move_tag(repo, tag_name, image_ids, expect_gc=False)

    return repo


def gc_now(repository):
    return model.gc.garbage_collect_repo(repository)


def delete_tag(repository, tag, perform_gc=True, expect_gc=True):
    repo_ref = RepositoryReference.for_repo_obj(repository)
    registry_model.delete_tag(model_cache, repo_ref, tag)
    if perform_gc:
        assert gc_now(repository) == expect_gc


def move_tag(repository, tag, image_ids, expect_gc=True):
    namespace = repository.namespace_user.username
    name = repository.name

    repo_ref = RepositoryReference.for_repo_obj(repository)
    builder = DockerSchema1ManifestBuilder(namespace, name, tag)
    builder = OCIManifestBuilder()

    def history_for_image(image):
        history = {
            "created": "2018-04-03T18:37:09.284840891Z",
            "created_by": (
                ("/bin/sh -c #(nop) ENTRYPOINT %s" % image.config["Entrypoint"])
                if image.config and image.config.get("Entrypoint")
                else "/bin/sh -c #(nop) %s" % image.id
            ),
        }

        if image.is_empty:
            history["empty_layer"] = True

        return history

    config = {
        "os": "linux",
        "architecture": "amd64",
        "rootfs": {"type": "layers", "diff_ids": []},
        "history": [history_for_image(image) for image in images],
    }

    config_json = json.dumps(config, ensure_ascii=options.ensure_ascii)
    oci_config = OCIConfig(Bytes.for_string_or_unicode(config_json))
    builder.set_config(oci_config)

    # NOTE: Building root to leaf.
    parent_id = None
    for image_id in image_ids:
        config = {
            "id": image_id,
            "config": {
                "Labels": {
                    "foo": "bar",
                    "meh": "grah",
                }
            },
        }

        if parent_id:
            config["parent"] = parent_id

        # Create a storage row for the layer blob.
        _, layer_blob_digest = _populate_blob(repository, image_id.encode("ascii"))

        builder.insert_layer(layer_blob_digest, json.dumps(config))

        parent_id = image_id

    # Store the manifest.
    manifest = builder.build(docker_v2_signing_key)
    registry_model.create_manifest_and_retarget_tag(
        repo_ref, manifest, tag, storage, raise_on_error=True
    )

    tag_ref = registry_model.get_repo_tag(repo_ref, tag)
    manifest_ref = registry_model.get_manifest_for_tag(tag_ref)

    if expect_gc:
        assert gc_now(repository) == expect_gc


def _get_dangling_storage_count():
    storage_ids = set([current.id for current in ImageStorage.select()])
    referenced_by_manifest = set([blob.blob_id for blob in ManifestBlob.select()])
    referenced_by_uploaded = set([upload.blob_id for upload in UploadedBlob.select()])
    return len(storage_ids - referenced_by_manifest - referenced_by_uploaded)


def _get_dangling_label_count():
    return len(_get_dangling_labels())


def _get_dangling_labels():
    label_ids = set([current.id for current in Label.select()])
    referenced_by_manifest = set([mlabel.label_id for mlabel in ManifestLabel.select()])
    return label_ids - referenced_by_manifest


def _get_dangling_manifest_count():
    manifest_ids = set([current.id for current in Manifest.select()])
    referenced_by_tag = set([tag.manifest_id for tag in Tag.select()])
    return len(manifest_ids - referenced_by_tag)


@contextmanager
def populate_storage_for_gc():
    """
    Populate FakeStorage with dummy data for each ImageStorage row.
    """
    preferred = storage.preferred_locations[0]
    for storage_row in ImageStorage.select():
        content = b"hello world"
        storage.put_content({preferred}, storage.blob_path(storage_row.content_checksum), content)
        assert storage.exists({preferred}, storage.blob_path(storage_row.content_checksum))

    yield


@contextmanager
def assert_gc_integrity(expect_storage_removed=True):
    """
    Specialized assertion for ensuring that GC cleans up all dangling storages and labels, invokes
    the callback for images removed and doesn't invoke the callback for images *not* removed.
    """

    # Add a callback for when images are removed.
    removed_image_storages = []
    remove_callback = model.config.register_image_cleanup_callback(removed_image_storages.extend)

    # Store existing storages. We won't verify these for existence because they
    # were likely created as test data.
    existing_digests = set()
    for storage_row in ImageStorage.select():
        if storage_row.cas_path:
            existing_digests.add(storage_row.content_checksum)

    # Store the number of dangling objects.
    existing_storage_count = _get_dangling_storage_count()
    existing_label_count = _get_dangling_label_count()
    existing_manifest_count = _get_dangling_manifest_count()

    # Yield to the GC test.
    with check_transitive_modifications():
        try:
            yield
        finally:
            remove_callback()

    # Ensure the number of dangling storages, manifests and labels has not changed.
    updated_storage_count = _get_dangling_storage_count()
    assert updated_storage_count == existing_storage_count

    updated_label_count = _get_dangling_label_count()
    assert updated_label_count == existing_label_count, _get_dangling_labels()

    updated_manifest_count = _get_dangling_manifest_count()
    assert updated_manifest_count == existing_manifest_count

    # Ensure all CAS storage is in the storage engine.
    preferred = storage.preferred_locations[0]
    for storage_row in ImageStorage.select():
        if storage_row.content_checksum in existing_digests:
            continue

        if storage_row.cas_path:
            storage.get_content({preferred}, storage.blob_path(storage_row.content_checksum))

    # Ensure all tags have valid manifests.
    for manifest in {t.manifest for t in Tag.select()}:
        # Ensure that the manifest's blobs all exist.
        found_blobs = {
            b.blob.content_checksum
            for b in ManifestBlob.select().where(ManifestBlob.manifest == manifest)
        }

        parsed = parse_manifest_from_bytes(
            Bytes.for_string_or_unicode(manifest.manifest_bytes), manifest.media_type.name
        )
        assert set(parsed.local_blob_digests) == found_blobs


def test_has_garbage(default_tag_policy, initialized_db):
    """
    Create a repo with a tag, delete the tag, and verify that garbage detection
    respects the time machine setting and that GC cleans it up.
    """
    # Set a very large time machine so no existing tags appear as garbage.
    (
        database.User.update(removed_tag_expiration_s=1000000000)
        .where(database.User.username == ADMIN_ACCESS_USER)
        .execute()
    )

    # Create a repository without any garbage.
    repo = model.repository.create_repository("devtable", "newrepo", None)
    manifest, built = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )
    model.oci.tag.retarget_tag("latest", manifest)

    # Ensure that no repositories are returned by the has garbage check.
    assert model.oci.tag.find_repository_with_garbage(1000000000) is None

    # Delete a tag.
    delete_tag(repo, "latest", perform_gc=False)

    # There should still not be any repositories with garbage, due to time machine.
    assert model.oci.tag.find_repository_with_garbage(1000000000) is None

    # Change the time machine expiration on the namespace.
    (
        database.User.update(removed_tag_expiration_s=0)
        .where(database.User.username == ADMIN_ACCESS_USER)
        .execute()
    )

    # Now we should find a repository for GC.
    repository = model.oci.tag.find_repository_with_garbage(0)
    assert repository is not None

    # GC all repositories with garbage to reach a clean state.
    while repository is not None:
        gc_now(repository)
        repository = model.oci.tag.find_repository_with_garbage(0)

    # There should now be no repositories with garbage.
    assert model.oci.tag.find_repository_with_garbage(0) is None


def test_find_garbage_policy_functions(default_tag_policy, initialized_db):
    with assert_query_count(1):
        one_policy = model.repository.get_random_gc_policy()
        all_policies = model.repository._get_gc_expiration_policies()
        assert one_policy in all_policies


def test_one_tag(default_tag_policy, initialized_db):
    """
    Create a repository with a single tag, then remove that tag and verify that the repository is
    now empty.
    """
    repo1 = model.repository.create_repository("devtable", "newrepo", None)
    manifest1, built1 = create_manifest_for_testing(
        repo1, differentiation_field="1", include_shared_blob=True
    )
    model.oci.tag.retarget_tag("tag1", manifest1)

    with assert_gc_integrity(expect_storage_removed=True):
        delete_tag(repo1, "tag1", expect_gc=True)


def test_two_tags_unshared_manifests(default_tag_policy, initialized_db):
    """
    Repository has two tags with no shared manifest between them.
    """
    repo1 = model.repository.create_repository("devtable", "newrepo", None)
    manifest1, built1 = create_manifest_for_testing(
        repo1, differentiation_field="1", include_shared_blob=True
    )
    manifest2, built2 = create_manifest_for_testing(
        repo1, differentiation_field="1", include_shared_blob=False
    )

    model.oci.tag.retarget_tag("tag1", manifest1)
    model.oci.tag.retarget_tag("tag2", manifest2)

    with assert_gc_integrity(expect_storage_removed=True):
        delete_tag(repo1, "tag1", expect_gc=True)

    # Ensure the blobs for manifest2 still all exist.
    preferred = storage.preferred_locations[0]
    for blob_digest in built2.local_blob_digests:
        storage_row = ImageStorage.get(content_checksum=blob_digest)

        assert storage_row.cas_path
        storage.get_content({preferred}, storage.blob_path(storage_row.content_checksum))


def test_two_tags_shared_manifest(default_tag_policy, initialized_db):
    """
    Repository has two tags with shared manifest.

    Deleting the tag should not remove the shared manifest.
    """
    repo1 = model.repository.create_repository("devtable", "newrepo", None)
    manifest1, built1 = create_manifest_for_testing(
        repo1, differentiation_field="1", include_shared_blob=True
    )

    model.oci.tag.retarget_tag("tag1", manifest1)
    model.oci.tag.retarget_tag("tag2", manifest1)

    with assert_gc_integrity(expect_storage_removed=False):
        delete_tag(repo1, "latest", expect_gc=False)

    preferred = storage.preferred_locations[0]
    for blob_digest in built1.local_blob_digests:
        storage_row = ImageStorage.get(content_checksum=blob_digest)

        assert storage_row.cas_path
        storage.get_content({preferred}, storage.blob_path(storage_row.content_checksum))


def test_multiple_shared_manifest(default_tag_policy, initialized_db):
    """
    Repository has multiple tags with shared manifests.

    Selectively deleting the tags, and verifying at each step.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    manifest1, built1 = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )
    manifest2, built2 = create_manifest_for_testing(
        repo, differentiation_field="2", include_shared_blob=True
    )
    manifest3, built3 = create_manifest_for_testing(
        repo, differentiation_field="3", include_shared_blob=False
    )

    assert set(built1.local_blob_digests).intersection(built2.local_blob_digests)
    assert built1.config.digest == built2.config.digest

    # Create tags pointing to the manifests.
    model.oci.tag.retarget_tag("tag1", manifest1)
    model.oci.tag.retarget_tag("tag2", manifest2)
    model.oci.tag.retarget_tag("tag3", manifest3)

    with assert_gc_integrity(expect_storage_removed=True):
        delete_tag(repo, "tag3", expect_gc=True)

    with assert_gc_integrity(expect_storage_removed=False):
        delete_tag(repo, "tag1", expect_gc=True)

    with assert_gc_integrity(expect_storage_removed=True):
        delete_tag(repo, "tag2", expect_gc=True)


def test_empty_gc(default_tag_policy, initialized_db):
    with assert_gc_integrity(expect_storage_removed=False):
        repo = model.repository.create_repository("devtable", "newrepo", None)
        manifest1, built1 = create_manifest_for_testing(
            repo, differentiation_field="1", include_shared_blob=True
        )
        assert not gc_now(repo)


def test_gc_sweeps_referrer_temp_tags_for_naturally_expired_subject(
    default_tag_policy, initialized_db
):
    """
    A subject tag that expires on its own (e.g. a user-configured tag
    expiration) has no deletion event that would expire its referrers'
    $temp-* tags. garbage_collect_repo must sweep them so the referrer (and,
    once nothing references it, the subject) can be reclaimed instead of
    leaking forever.
    """
    with assert_gc_integrity():
        repo = model.repository.create_repository("devtable", "newrepo", None)
        subject_manifest, _ = create_manifest_for_testing(
            repo, differentiation_field="referrer-subject", include_shared_blob=True
        )
        subject_tag = model.oci.tag.retarget_tag("v1", subject_manifest)
        assert subject_tag is not None

        referrer_manifest, _ = create_manifest_for_testing(
            repo, differentiation_field="referrer-signature", include_shared_blob=True
        )
        Manifest.update(subject=subject_manifest.digest).where(
            Manifest.id == referrer_manifest.id
        ).execute()
        temp_tag = model.oci.tag.create_temporary_tag_if_necessary(
            referrer_manifest, 300, skip_expiration=True
        )
        assert temp_tag is not None
        assert temp_tag.lifetime_end_ms is None

        # The subject's tag expires on its own rather than being deleted.
        model.oci.tag.set_tag_end_ms(subject_tag, model.oci.tag.get_epoch_timestamp_ms() - 1000)

        assert gc_now(repo)

        # The sweep expired the referrer's hidden $temp-* tags (both the
        # non-expiring one and the short-lived one from its by-digest
        # creation), so the purge reclaimed the referrer manifest.
        assert Tag.get_or_none(Tag.id == temp_tag.id) is None
        assert Manifest.get_or_none(Manifest.id == referrer_manifest.id) is None


def test_time_machine_no_gc(default_tag_policy, initialized_db):
    """
    Repository has two tags with shared manfiest.

    Deleting the tags should not remove any images
    """
    with assert_gc_integrity(expect_storage_removed=False):
        repo = model.repository.create_repository("devtable", "newrepo", None)
        manifest1, built1 = create_manifest_for_testing(
            repo, differentiation_field="1", include_shared_blob=True
        )
        model.oci.tag.retarget_tag("tag1", manifest1)
        model.oci.tag.retarget_tag("tag2", manifest1)

        _set_tag_expiration_policy(repo.namespace_user.username, 60 * 60 * 24)

        with assert_gc_integrity():
            delete_tag(repo, "tag1", expect_gc=False)

        with assert_gc_integrity():
            delete_tag(repo, "tag2", expect_gc=False)

        # Ensure the blobs for manifest1 still all exist.
        preferred = storage.preferred_locations[0]
        for blob_digest in built1.local_blob_digests:
            storage_row = ImageStorage.get(content_checksum=blob_digest)

            assert storage_row.cas_path
            storage.get_content({preferred}, storage.blob_path(storage_row.content_checksum))


def test_time_machine_gc(default_tag_policy, initialized_db):
    """
    Repository has two tags with shared images.

    Deleting the second tag should cause the images for the first deleted tag to gc.
    """
    now = datetime.utcnow()

    with assert_gc_integrity():
        with freeze_time(now):
            repo = model.repository.create_repository("devtable", "newrepo", None)
            manifest1, built1 = create_manifest_for_testing(
                repo, differentiation_field="1", include_shared_blob=True
            )
            model.oci.tag.retarget_tag("tag1", manifest1)

            _set_tag_expiration_policy(repo.namespace_user.username, 1)

            with assert_gc_integrity(expect_storage_removed=False):
                delete_tag(repo, "tag1", expect_gc=False)

            # Ensure the blobs for manifest1 still all exist.
            preferred = storage.preferred_locations[0]
            for blob_digest in built1.local_blob_digests:
                storage_row = ImageStorage.get(content_checksum=blob_digest)

                assert storage_row.cas_path
                storage.get_content({preferred}, storage.blob_path(storage_row.content_checksum))

        with freeze_time(now + timedelta(seconds=2)):
            with assert_gc_integrity(expect_storage_removed=True):
                delete_tag(repo, "tag1", expect_gc=True)


def test_manifest_with_tags(default_tag_policy, initialized_db):
    """
    A repository with two tags pointing to a manifest.

    Deleting and GCing one of the tag should not result in the storage and its CAS data being removed.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    manifest1, built1 = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )

    # Create tags pointing to the manifests.
    model.oci.tag.retarget_tag("tag1", manifest1)
    model.oci.tag.retarget_tag("tag2", manifest1)

    with assert_gc_integrity(expect_storage_removed=False):
        # Delete tag2.
        model.oci.tag.delete_tag(repo, "tag2")
        assert gc_now(repo)

    # Ensure the blobs for manifest1 still all exist.
    preferred = storage.preferred_locations[0]
    for blob_digest in built1.local_blob_digests:
        storage_row = ImageStorage.get(content_checksum=blob_digest)

        assert storage_row.cas_path
        storage.get_content({preferred}, storage.blob_path(storage_row.content_checksum))


def test_manifest_v2_shared_config_and_blobs(app, default_tag_policy):
    """
    Test that GCing a tag that refers to a V2 manifest with the same config and some shared blobs as
    another manifest ensures that the config blob and shared blob are NOT GCed.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    manifest1, built1 = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )
    manifest2, built2 = create_manifest_for_testing(
        repo, differentiation_field="2", include_shared_blob=True
    )

    assert set(built1.local_blob_digests).intersection(built2.local_blob_digests)
    assert built1.config.digest == built2.config.digest

    # Create tags pointing to the manifests.
    model.oci.tag.retarget_tag("tag1", manifest1)
    model.oci.tag.retarget_tag("tag2", manifest2)

    with assert_gc_integrity(expect_storage_removed=True):
        # Delete tag2.
        model.oci.tag.delete_tag(repo, "tag2")
        assert gc_now(repo)

    # Ensure the blobs for manifest1 still all exist.
    preferred = storage.preferred_locations[0]
    for blob_digest in built1.local_blob_digests:
        storage_row = ImageStorage.get(content_checksum=blob_digest)

        assert storage_row.cas_path
        storage.get_content({preferred}, storage.blob_path(storage_row.content_checksum))


def test_garbage_collect_storage(default_tag_policy, initialized_db):
    with populate_storage_for_gc():
        preferred = storage.preferred_locations[0]

        # Get a random sample of storages
        uploadedblobs = list(UploadedBlob.select())
        random_uploadedblobs = random.sample(
            uploadedblobs, random.randrange(1, len(uploadedblobs) + 1)
        )
        model.storage.garbage_collect_storage([b.blob.id for b in random_uploadedblobs])
        # Ensure that the blobs' storage weren't removed, since we didn't GC anything
        for uploadedblob in random_uploadedblobs:
            assert storage.exists(
                {preferred}, storage.blob_path(uploadedblob.blob.content_checksum)
            )


def test_purge_repository_storage_blob(default_tag_policy, initialized_db):
    with populate_storage_for_gc():
        expected_blobs_removed_from_storage = set()
        preferred = storage.preferred_locations[0]

        # Check that existing uploadedblobs has an object in storage
        for repo in database.Repository.select().order_by(database.Repository.id):
            for uploadedblob in UploadedBlob.select().where(UploadedBlob.repository == repo):
                assert storage.exists(
                    {preferred}, storage.blob_path(uploadedblob.blob.content_checksum)
                )

        # Remove eveyrhing
        for repo in database.Repository.select():  # .order_by(database.Repository.id):
            for uploadedblob in UploadedBlob.select().where(UploadedBlob.repository == repo):
                # Check if only this repository is referencing the uploadedblob
                # If so, the blob should be removed from storage
                has_depedent_manifestblob = (
                    ManifestBlob.select()
                    .where(
                        ManifestBlob.blob == uploadedblob.blob,
                        ManifestBlob.repository != repo,
                    )
                    .count()
                )
                has_dependent_uploadedblobs = (
                    UploadedBlob.select()
                    .where(
                        UploadedBlob.blob == uploadedblob.blob,
                        UploadedBlob.repository != repo,
                    )
                    .count()
                )

                if not has_depedent_manifestblob and not has_dependent_uploadedblobs:
                    expected_blobs_removed_from_storage.add(uploadedblob.blob)

            assert model.gc.purge_repository(repo, force=True)

        for removed_blob_from_storage in expected_blobs_removed_from_storage:
            assert not storage.exists(
                {preferred}, storage.blob_path(removed_blob_from_storage.content_checksum)
            )


def test_delete_manifests_with_subject(initialized_db):
    def generate_random_data_for_layer():
        charset = string.ascii_uppercase + string.ascii_lowercase + string.digits
        return "".join(random.choice(charset) for _ in range(random.randrange(1, 20)))

    repository = create_repository("devtable", "newrepo")

    config1 = {
        "os": "linux",
        "architecture": "amd64",
        "rootfs": {"type": "layers", "diff_ids": []},
        "history": [],
    }
    config1_json = json.dumps(config1)
    _, config1_digest = _populate_blob(repository, config1_json.encode("ascii"))

    # Add a blob of random data.
    random_data1 = generate_random_data_for_layer()
    _, random_digest1 = _populate_blob(repository, random_data1.encode("ascii"))

    oci_builder1 = OCIManifestBuilder()
    oci_builder1.set_config_digest(config1_digest, len(config1_json.encode("utf-8")))
    oci_builder1.add_layer(random_digest1, len(random_data1.encode("utf-8")))
    oci_manifest1 = oci_builder1.build()

    # Manifest 2
    # Add a blob containing the config.
    config2 = {
        "os": "linux",
        "architecture": "amd64",
        "rootfs": {"type": "layers", "diff_ids": []},
        "history": [],
    }
    config2_json = json.dumps(config2)
    _, config2_digest = _populate_blob(repository, config2_json.encode("ascii"))

    # Add a blob of random data.
    random_data2 = generate_random_data_for_layer()
    _, random_digest2 = _populate_blob(repository, random_data1.encode("ascii"))

    oci_builder2 = OCIManifestBuilder()
    oci_builder2.set_config_digest(config2_digest, len(config2_json.encode("utf-8")))
    oci_builder2.add_layer(random_digest2, len(random_data2.encode("utf-8")))
    oci_builder2.set_subject(
        oci_manifest1.digest, len(oci_manifest1.bytes.as_encoded_str()), oci_manifest1.media_type
    )
    oci_manifest2 = oci_builder2.build()

    manifest1_created = model.oci.manifest.get_or_create_manifest(
        repository, oci_manifest1, storage
    )
    assert manifest1_created

    # Delete temp tags for GC check
    Tag.delete().where(Tag.manifest == manifest1_created.manifest.id).execute()

    # Subject does not have referrers yet
    assert not model.gc._check_manifest_used(manifest1_created.manifest.id)

    manifest2_created = model.oci.manifest.get_or_create_manifest(
        repository, oci_manifest2, storage
    )
    assert manifest2_created

    # Check that the "temp" tag won't expire for the referrer
    tag2 = Tag.select().where(Tag.manifest == manifest2_created.manifest.id).get()
    assert tag2.lifetime_end_ms is None

    assert model.gc._check_manifest_used(manifest1_created.manifest.id)

    # The referrer should also be considered in use even without a tag,
    # otherwise GC would delete a valid manifest referrer.
    # These are kept alive with a "non-temporary" hidden tag.
    # In order to clean these up, they need to be manually deleted for now.
    assert model.gc._check_manifest_used(manifest2_created.manifest.id)

    # Make sure we're able to delete the untagged manifests when deleting the repository
    # i.e There should be no manifests leftover
    assert model.gc.purge_repository(repository, force=True)


def test_check_manifest_used_scoped_to_repository(initialized_db):
    """
    A referrer in a different repository sharing the same digest should not
    prevent garbage collection of a manifest.
    """

    def generate_random_data_for_layer():
        charset = string.ascii_uppercase + string.ascii_lowercase + string.digits
        return "".join(random.choice(charset) for _ in range(random.randrange(1, 20)))

    repo1 = create_repository("devtable", "repo_scoped_1")
    repo2 = create_repository("devtable", "repo_scoped_2")

    # Create a manifest in repo1
    config1_json = json.dumps(
        {
            "os": "linux",
            "architecture": "amd64",
            "rootfs": {"type": "layers", "diff_ids": []},
            "history": [],
        }
    )
    _, config1_digest = _populate_blob(repo1, config1_json.encode("ascii"))
    random_data1 = generate_random_data_for_layer()
    _, random_digest1 = _populate_blob(repo1, random_data1.encode("ascii"))

    oci_builder1 = OCIManifestBuilder()
    oci_builder1.set_config_digest(config1_digest, len(config1_json.encode("utf-8")))
    oci_builder1.add_layer(random_digest1, len(random_data1.encode("utf-8")))
    oci_manifest1 = oci_builder1.build()

    manifest1_created = model.oci.manifest.get_or_create_manifest(repo1, oci_manifest1, storage)
    assert manifest1_created

    # Remove tags so GC check relies only on referrer logic
    Tag.delete().where(Tag.manifest == manifest1_created.manifest.id).execute()

    # Create a referrer in repo2 that points to the same digest as manifest1
    config2_json = json.dumps(
        {
            "os": "linux",
            "architecture": "amd64",
            "rootfs": {"type": "layers", "diff_ids": []},
            "history": [],
        }
    )
    _, config2_digest = _populate_blob(repo2, config2_json.encode("ascii"))
    random_data2 = generate_random_data_for_layer()
    _, random_digest2 = _populate_blob(repo2, random_data2.encode("ascii"))

    oci_builder2 = OCIManifestBuilder()
    oci_builder2.set_config_digest(config2_digest, len(config2_json.encode("utf-8")))
    oci_builder2.add_layer(random_digest2, len(random_data2.encode("utf-8")))
    oci_builder2.set_subject(
        oci_manifest1.digest, len(oci_manifest1.bytes.as_encoded_str()), oci_manifest1.media_type
    )
    oci_manifest2 = oci_builder2.build()

    manifest2_created = model.oci.manifest.get_or_create_manifest(repo2, oci_manifest2, storage)
    assert manifest2_created

    # Cross-repo referrer should not prevent GC of manifest1 in repo1
    assert not model.gc._check_manifest_used(manifest1_created.manifest.id)


def test_tag_cleanup_with_autoprune_policy(default_tag_policy, initialized_db):
    repo1 = model.repository.create_repository("devtable", "newrepo", None)
    slack = ExternalNotificationMethod.get(ExternalNotificationMethod.name == "slack")
    notification = pre_oci_model.create_repo_notification(
        namespace_name="devtable",
        repository_name="newrepo",
        event_name="repo_image_expiry",
        method_name=slack.name,
        method_config={"url": "http://example.com"},
        event_config={"days": 5},
        title="Image(s) will expire in 5 days",
    )
    notification = model.notification.get_repo_notification(notification.uuid)
    manifest1, built1 = create_manifest_for_testing(
        repo1, differentiation_field="1", include_shared_blob=True
    )
    model.oci.tag.retarget_tag("tag1", manifest1)
    tag = Tag.select().where(Tag.name == "tag1", Tag.manifest == manifest1.id).get()

    TagNotificationSuccess.create(notification=notification.id, tag=tag.id, method=slack.id)

    with assert_gc_integrity(expect_storage_removed=True):
        delete_tag(repo1, "tag1", expect_gc=True)

    tag_notification_count = (
        TagNotificationSuccess.select().where(TagNotificationSuccess.tag == tag.id).count()
    )
    assert tag_notification_count == 0


def test_gc_cleans_up_pull_statistics(default_tag_policy, initialized_db):
    """
    Verify that GC removes tag pull statistics when tags are deleted.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    manifest, built = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )

    # Create two tags pointing to the same manifest
    model.oci.tag.retarget_tag("tag1", manifest)
    model.oci.tag.retarget_tag("tag2", manifest)

    # Create pull statistics for both tags
    pull_statistics.bulk_upsert_tag_statistics(
        [
            {
                "repository_id": repo.id,
                "tag_name": "tag1",
                "pull_count": 10,
                "last_pull_timestamp": datetime.utcnow(),
                "manifest_digest": manifest.digest,
            },
            {
                "repository_id": repo.id,
                "tag_name": "tag2",
                "pull_count": 5,
                "last_pull_timestamp": datetime.utcnow(),
                "manifest_digest": manifest.digest,
            },
        ]
    )

    # Create pull statistics for the manifest
    pull_statistics.bulk_upsert_manifest_statistics(
        [
            {
                "repository_id": repo.id,
                "manifest_digest": manifest.digest,
                "pull_count": 15,
                "last_pull_timestamp": datetime.utcnow(),
            }
        ]
    )

    # Verify stats exist for both tags
    assert (
        TagPullStatistics.select()
        .where(TagPullStatistics.repository == repo, TagPullStatistics.tag_name == "tag1")
        .count()
        == 1
    )
    assert (
        TagPullStatistics.select()
        .where(TagPullStatistics.repository == repo, TagPullStatistics.tag_name == "tag2")
        .count()
        == 1
    )

    # Delete tag1 and run GC
    with assert_gc_integrity(expect_storage_removed=False):
        delete_tag(repo, "tag1", expect_gc=True)

    # Verify tag1 stats are cleaned up
    assert (
        TagPullStatistics.select()
        .where(TagPullStatistics.repository == repo, TagPullStatistics.tag_name == "tag1")
        .count()
        == 0
    )

    # Verify tag2 stats still exist
    assert (
        TagPullStatistics.select()
        .where(TagPullStatistics.repository == repo, TagPullStatistics.tag_name == "tag2")
        .count()
        == 1
    )

    # Manifest stats should still exist since manifest is still referenced by tag2
    assert (
        ManifestPullStatistics.select()
        .where(
            ManifestPullStatistics.repository == repo,
            ManifestPullStatistics.manifest_digest == manifest.digest,
        )
        .count()
        == 1
    )

    # Delete tag2 and run GC
    with assert_gc_integrity(expect_storage_removed=True):
        delete_tag(repo, "tag2", expect_gc=True)

    # Verify all tag pull statistics are cleaned up
    assert TagPullStatistics.select().where(TagPullStatistics.repository == repo).count() == 0

    # Check if manifest was GC'd
    manifest_exists = Manifest.select().where(Manifest.id == manifest.id).count() > 0
    manifest_stats_count = (
        ManifestPullStatistics.select().where(ManifestPullStatistics.repository == repo).count()
    )

    # If manifest was GC'd, its stats should be gone too
    if not manifest_exists:
        assert manifest_stats_count == 0, "Manifest was GC'd, so its stats should be cleaned up"


def test_gc_pull_statistics_with_shared_manifest(default_tag_policy, initialized_db):
    """
    Verify that tag pull statistics are deleted when tags are removed,
    and manifest pull statistics persist while the manifest is still referenced.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    manifest, built = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )

    # Create two tags pointing to the same manifest
    model.oci.tag.retarget_tag("tag1", manifest)
    model.oci.tag.retarget_tag("tag2", manifest)

    # Create pull statistics for both tags
    pull_statistics.bulk_upsert_tag_statistics(
        [
            {
                "repository_id": repo.id,
                "tag_name": "tag1",
                "pull_count": 10,
                "last_pull_timestamp": datetime.utcnow(),
                "manifest_digest": manifest.digest,
            },
            {
                "repository_id": repo.id,
                "tag_name": "tag2",
                "pull_count": 5,
                "last_pull_timestamp": datetime.utcnow(),
                "manifest_digest": manifest.digest,
            },
        ]
    )

    # Create pull statistics for the manifest
    pull_statistics.bulk_upsert_manifest_statistics(
        [
            {
                "repository_id": repo.id,
                "manifest_digest": manifest.digest,
                "pull_count": 15,
                "last_pull_timestamp": datetime.utcnow(),
            }
        ]
    )

    # Verify stats exist
    assert TagPullStatistics.select().where(TagPullStatistics.repository == repo).count() == 2
    assert (
        ManifestPullStatistics.select().where(ManifestPullStatistics.repository == repo).count()
        == 1
    )

    # Delete tag1 and run GC
    with assert_gc_integrity(expect_storage_removed=False):
        delete_tag(repo, "tag1", expect_gc=True)

    # Verify tag1 stats are cleaned up but tag2 stats remain
    assert (
        TagPullStatistics.select()
        .where(TagPullStatistics.repository == repo, TagPullStatistics.tag_name == "tag1")
        .count()
        == 0
    )
    assert (
        TagPullStatistics.select()
        .where(TagPullStatistics.repository == repo, TagPullStatistics.tag_name == "tag2")
        .count()
        == 1
    )

    # Verify manifest stats still exist (manifest still referenced by tag2)
    assert (
        ManifestPullStatistics.select()
        .where(
            ManifestPullStatistics.repository == repo,
            ManifestPullStatistics.manifest_digest == manifest.digest,
        )
        .count()
        == 1
    )

    # Delete tag2 and run GC
    with assert_gc_integrity(expect_storage_removed=True):
        delete_tag(repo, "tag2", expect_gc=True)

    # Verify all tag pull statistics are cleaned up
    assert TagPullStatistics.select().where(TagPullStatistics.repository == repo).count() == 0


def test_gc_removes_manifest_stats_when_unreferenced(default_tag_policy, initialized_db):
    """
    Verify that manifest pull statistics are only deleted when the manifest is no longer
    referenced by any tags and gets garbage collected.

    This test uses the same manifest for both tags to explicitly test that manifest stats
    persist while at least one tag references the manifest, and are only removed when
    the last tag is deleted and the manifest is GC'd.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)

    # Create a single manifest
    manifest, built = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )

    # Create two tags pointing to the SAME manifest
    model.oci.tag.retarget_tag("tag1", manifest)
    model.oci.tag.retarget_tag("tag2", manifest)

    # Create pull statistics for both tags
    pull_statistics.bulk_upsert_tag_statistics(
        [
            {
                "repository_id": repo.id,
                "tag_name": "tag1",
                "pull_count": 10,
                "last_pull_timestamp": datetime.utcnow(),
                "manifest_digest": manifest.digest,
            },
            {
                "repository_id": repo.id,
                "tag_name": "tag2",
                "pull_count": 5,
                "last_pull_timestamp": datetime.utcnow(),
                "manifest_digest": manifest.digest,
            },
        ]
    )

    # Create pull statistics for the manifest
    pull_statistics.bulk_upsert_manifest_statistics(
        [
            {
                "repository_id": repo.id,
                "manifest_digest": manifest.digest,
                "pull_count": 15,
                "last_pull_timestamp": datetime.utcnow(),
            }
        ]
    )

    # Verify stats exist
    assert TagPullStatistics.select().where(TagPullStatistics.repository == repo).count() == 2
    assert (
        ManifestPullStatistics.select()
        .where(
            ManifestPullStatistics.repository == repo,
            ManifestPullStatistics.manifest_digest == manifest.digest,
        )
        .count()
        == 1
    )

    # Delete tag1 and run GC - manifest should NOT be GC'd since tag2 still references it
    with assert_gc_integrity(expect_storage_removed=False):
        delete_tag(repo, "tag1", expect_gc=True)

    # Verify tag1 stats are cleaned up
    assert (
        TagPullStatistics.select()
        .where(TagPullStatistics.repository == repo, TagPullStatistics.tag_name == "tag1")
        .count()
        == 0
    )

    # Verify tag2 stats still exist
    assert (
        TagPullStatistics.select()
        .where(TagPullStatistics.repository == repo, TagPullStatistics.tag_name == "tag2")
        .count()
        == 1
    )

    # CRITICAL CHECK: Manifest stats should STILL exist because tag2 still references the manifest
    assert (
        ManifestPullStatistics.select()
        .where(
            ManifestPullStatistics.repository == repo,
            ManifestPullStatistics.manifest_digest == manifest.digest,
        )
        .count()
        == 1
    ), "Manifest stats should persist while tag2 still references the manifest"

    # Verify the manifest itself still exists
    assert Manifest.select().where(Manifest.id == manifest.id).count() == 1

    # Delete tag2 (the LAST tag) and run GC - now the manifest should be GC'd
    with assert_gc_integrity(expect_storage_removed=True):
        delete_tag(repo, "tag2", expect_gc=True)

    # Verify all tag stats are cleaned up
    assert TagPullStatistics.select().where(TagPullStatistics.repository == repo).count() == 0

    # Check if manifest was GC'd
    manifest_exists = Manifest.select().where(Manifest.id == manifest.id).count() > 0

    if not manifest_exists:
        # If manifest was GC'd, its pull statistics should also be deleted
        assert (
            ManifestPullStatistics.select()
            .where(
                ManifestPullStatistics.repository == repo,
                ManifestPullStatistics.manifest_digest == manifest.digest,
            )
            .count()
            == 0
        ), "Manifest was GC'd but its pull statistics were not cleaned up"


def test_gc_skips_immutable_tags(default_tag_policy, initialized_db):
    """
    Verify that GC does not delete immutable tags even if they have lifetime_end_ms set,
    when FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE is False.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    manifest, built = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )

    # Create a tag with immutable=True and an expiration in the past
    now_ms = database.get_epoch_timestamp_ms()
    tag = Tag.create(
        name="immutable-tag",
        repository=repo.id,
        manifest=manifest,
        lifetime_start_ms=now_ms - 100000,
        lifetime_end_ms=now_ms - 50000,  # expired
        hidden=False,
        immutable=True,
        reversion=False,
        tag_kind=Tag.tag_kind.get_id("tag"),
    )

    # Set time machine to 0 so expired tags are immediately eligible for GC
    _set_tag_expiration_policy(repo.namespace_user.username, 0)

    with mock_patch("features.IMMUTABLE_TAGS", True):
        with mock_patch.dict(
            "data.model.oci.tag.config.app_config", {"FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE": False}
        ):
            # GC should skip the immutable tag
            gc_now(repo)

    # Tag should still exist
    assert Tag.select().where(Tag.id == tag.id).count() == 1


def test_gc_collects_immutable_tags_when_can_expire(default_tag_policy, initialized_db):
    """
    Verify that GC collects expired immutable tags when FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE is True.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    manifest, built = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )

    # Create a tag with immutable=True and an expiration in the past
    now_ms = database.get_epoch_timestamp_ms()
    tag = Tag.create(
        name="immutable-expiring-tag",
        repository=repo.id,
        manifest=manifest,
        lifetime_start_ms=now_ms - 100000,
        lifetime_end_ms=now_ms - 50000,  # expired
        hidden=False,
        immutable=True,
        reversion=False,
        tag_kind=Tag.tag_kind.get_id("tag"),
    )

    # Set time machine to 0 so expired tags are immediately eligible for GC
    _set_tag_expiration_policy(repo.namespace_user.username, 0)

    with mock_patch("features.IMMUTABLE_TAGS", True):
        with mock_patch.dict(
            "data.model.oci.tag.config.app_config", {"FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE": True}
        ):
            gc_now(repo)

    # Tag should be deleted
    assert Tag.select().where(Tag.id == tag.id).count() == 0


def test_gc_purge_oci_tag_guard_skips_immutable(default_tag_policy, initialized_db):
    """
    Verify the defense-in-depth guard in _purge_oci_tag directly skips immutable tags
    during GC, but allows them during repository deletion (allow_non_expired=True).
    """
    from data.model.gc import _GarbageCollectorContext, _purge_oci_tag

    repo = model.repository.create_repository("devtable", "newrepo", None)
    manifest, _ = create_manifest_for_testing(
        repo, differentiation_field="1", include_shared_blob=True
    )

    now_ms = database.get_epoch_timestamp_ms()
    tag = Tag.create(
        name="guarded-tag",
        repository=repo.id,
        manifest=manifest,
        lifetime_start_ms=now_ms - 100000,
        lifetime_end_ms=now_ms - 50000,
        hidden=False,
        immutable=True,
        reversion=False,
        tag_kind=Tag.tag_kind.get_id("tag"),
    )

    context = _GarbageCollectorContext(repo)

    with mock_patch("features.IMMUTABLE_TAGS", True):
        with mock_patch.dict(
            "data.model.gc.config.app_config", {"FEATURE_IMMUTABLE_TAGS_CAN_EXPIRE": False}
        ):
            # GC path (allow_non_expired=False) should skip the tag
            result = _purge_oci_tag(tag, context, allow_non_expired=False)
            assert result is False
            assert Tag.select().where(Tag.id == tag.id).count() == 1

            # Repository deletion path (allow_non_expired=True) should proceed
            result = _purge_oci_tag(tag, context, allow_non_expired=True)
            assert result is not False


def _get_digest(content_bytes: bytes):
    """
    Helper function that creates blobs with proper digests
    """
    return sha256_digest(content_bytes)


def test_gc_skips_placeholder_blobs(default_tag_policy, initialized_db):
    """
    Tests that GC skips placeholder blobs from being garbage collected. Deleting these could cause the database
    to reference blobs that have been removed from backing storage, causing pull failures.
    """
    repo = model.repository.create_repository("devtable", "placeholder_test", None)
    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    placeholder_blob = ImageStorage.create(
        content_checksum=blob_digest,
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )

    assert (
        not ImageStoragePlacement.select()
        .where(ImageStoragePlacement.storage == placeholder_blob)
        .exists()
    )

    orphaned_ids = storage_model.garbage_collect_storage([placeholder_blob.id])
    assert placeholder_blob.id not in orphaned_ids
    assert ImageStorage.select().where(ImageStorage.id == placeholder_blob.id).exists()


def test_gc_collects_orphaned_blobs_with_placement(default_tag_policy, initialized_db):
    """
    Tests that GC DOES delete orphaned blobs that have placement set.
    """
    location = ImageStorageLocation.get(name="local_us")

    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    # We cannot use _populate_blob here because it would create an entry in UploadedBlob table which would
    # protect it from GCing because of the _is_storage_orphaned check, so we have to create it manually.
    normal_blob = ImageStorage.create(
        content_checksum=blob_digest,
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )
    ImageStoragePlacement.create(storage=normal_blob, location=location)

    storage.put_content(
        ["local_us"],
        storage.blob_path(normal_blob.content_checksum),
        blob_content,
    )

    assert (
        ImageStoragePlacement.select().where(ImageStoragePlacement.storage == normal_blob).exists()
    )

    # This blob is orphaned because no ManifestBlob or UploadedBlob entries exist so it should be picked
    # by GC.
    orphaned_ids = storage_model.garbage_collect_storage([normal_blob.id])
    assert normal_blob.id in orphaned_ids

    assert not ImageStorage.select().where(ImageStorage.id == normal_blob.id).exists()


def test_gc_storage_logs_namespace_and_repo(default_tag_policy, initialized_db):
    """
    When namespace and repo_name are provided, garbage_collect_storage emits an
    info-level log line containing both values for each removed blob.
    """
    location = ImageStorageLocation.get(name="local_us")

    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    orphan = ImageStorage.create(
        content_checksum=blob_digest,
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )
    ImageStoragePlacement.create(storage=orphan, location=location)
    storage.put_content(["local_us"], storage.blob_path(blob_digest), blob_content)

    with mock_patch("data.model.storage.logger") as mock_logger:
        mock_logger.debug = logging.getLogger().debug
        mock_logger.warning = logging.getLogger().warning

        orphaned_ids = storage_model.garbage_collect_storage(
            [orphan.id], namespace="testns", repo_name="testrepo"
        )

    assert orphan.id in orphaned_ids
    mock_logger.info.assert_called()
    log_msg = mock_logger.info.call_args[0][0] % tuple(mock_logger.info.call_args[0][1:])
    assert "testns" in log_msg
    assert "testrepo" in log_msg
    assert blob_digest in log_msg


def test_gc_storage_no_log_without_namespace(default_tag_policy, initialized_db):
    """
    When namespace is not provided, garbage_collect_storage does not emit
    the audit log line.
    """
    location = ImageStorageLocation.get(name="local_us")

    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    orphan = ImageStorage.create(
        content_checksum=blob_digest,
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )
    ImageStoragePlacement.create(storage=orphan, location=location)
    storage.put_content(["local_us"], storage.blob_path(blob_digest), blob_content)

    with mock_patch("data.model.storage.logger") as mock_logger:
        mock_logger.debug = logging.getLogger().debug
        mock_logger.warning = logging.getLogger().warning

        orphaned_ids = storage_model.garbage_collect_storage([orphan.id])

    assert orphan.id in orphaned_ids
    mock_logger.info.assert_not_called()


def test_gc_storage_returns_version_id_from_store(default_tag_policy, initialized_db):
    """
    garbage_collect_storage captures the return value of config.store.remove
    and includes a delete_marker in the log when the storage backend returns
    a version id.
    """
    location = ImageStorageLocation.get(name="local_us")

    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    orphan = ImageStorage.create(
        content_checksum=blob_digest,
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )
    ImageStoragePlacement.create(storage=orphan, location=location)
    storage.put_content(["local_us"], storage.blob_path(blob_digest), blob_content)

    fake_version_id = "v-abc123"
    original_remove = storage.remove

    def patched_remove(locations, path):
        original_remove(locations, path)
        return fake_version_id

    import logging

    with mock_patch.object(storage, "remove", side_effect=patched_remove):
        with mock_patch("data.model.storage.logger") as mock_logger:
            mock_logger.debug = logging.getLogger().debug
            mock_logger.warning = logging.getLogger().warning

            storage_model.garbage_collect_storage(
                [orphan.id], namespace="testns", repo_name="testrepo"
            )

    mock_logger.info.assert_called()
    log_msg = mock_logger.info.call_args[0][0] % tuple(mock_logger.info.call_args[0][1:])
    assert fake_version_id in log_msg
    assert "delete_marker" in log_msg


def test_gc_storage_omits_delete_marker_when_none(default_tag_policy, initialized_db):
    """
    When the storage backend returns None (non-versioned bucket), the log
    line should not include a delete_marker fragment.
    """
    location = ImageStorageLocation.get(name="local_us")

    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    orphan = ImageStorage.create(
        content_checksum=blob_digest,
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )
    ImageStoragePlacement.create(storage=orphan, location=location)
    storage.put_content(["local_us"], storage.blob_path(blob_digest), blob_content)

    with mock_patch("data.model.storage.logger") as mock_logger:
        mock_logger.debug = logging.getLogger().debug
        mock_logger.warning = logging.getLogger().warning

        storage_model.garbage_collect_storage([orphan.id], namespace="testns", repo_name="testrepo")

    mock_logger.info.assert_called()
    log_msg = mock_logger.info.call_args[0][0] % tuple(mock_logger.info.call_args[0][1:])
    assert "delete_marker" not in log_msg


def test_gc_proxy_cache_expired_temp_tag(default_tag_policy, initialized_db):
    """
    Test the proxy cache race condition scenario:
    1. Proxy cache creates manifest with placeholder blobs
    2. Temp tag gets created
    3. Tag expires and manifest is GCed
    4. Placeholder blobs should NOT be deleted
    """
    repo = model.repository.create_repository("devtable", "proxy_test", None)
    media_type, _ = MediaType.get_or_create(name="application/vnd.oci.image.manifest.v1+json")
    manifest_bytes = (
        '{"schemaVersion": 2, "mediaType": "application/vnd.oci.image.manifest.v1+json"}'
    )
    manifest = Manifest.create(
        repository=repo,
        digest=_get_digest(manifest_bytes.encode("utf-8")),
        manifest_bytes=manifest_bytes,
        media_type=media_type,
    )

    # Placeholder blobs
    blob_list = []
    for i in range(0, 3):
        blob_content = random.randbytes(1024)
        placeholder_blob = ImageStorage.create(
            content_checksum=_get_digest(blob_content),
            image_size=len(blob_content),
            uncompressed_size=len(blob_content),
        )
        ManifestBlob.create(manifest=manifest, blob=placeholder_blob, repository=repo)
        blob_list.append(placeholder_blob)

    # Create a temporary tag that's already expired
    past_time = datetime.utcnow() - timedelta(hours=1)
    with freeze_time(past_time):
        now_ms = oci.tag.get_epoch_timestamp_ms()
        temp_tag = Tag.create(
            name=f"$temp-{manifest.digest}",
            repository=repo,
            manifest=manifest,
            lifetime_start_ms=now_ms,
            lifetime_end_ms=now_ms + 300000,  # 5 minutes from frozen time
            hidden=True,
            reversion=False,
            tag_kind=Tag.tag_kind.get_id("tag"),
        )

    # Run GC and check if entries in tables exist
    model.gc.garbage_collect_repo(repo)
    assert not Manifest.select().where(Manifest.id == manifest.id).exists()
    assert not ManifestBlob.select().where(ManifestBlob.manifest == manifest.id).exists()
    # Placeholder blobs should still exist
    for blob in blob_list:
        assert ImageStorage.select().where(ImageStorage.id == blob.id).exists()


def test_is_storage_orphaned_returns_false_for_placeholders(default_tag_policy, initialized_db):
    """
    Tests whether _is_storage_orphaned returns a negative result (not orphaned) for each placeholder blob
    even if these do not have a ManifestBlob in place.
    """
    blob_content = random.randbytes(1024)
    placeholder_blob = ImageStorage.create(
        content_checksum=_get_digest(blob_content),
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )

    # Blob has no ManifestBlob, UploadedBlob or placement entry but should not be considered orphaned
    assert not storage_model._is_storage_orphaned(placeholder_blob.id)

    # Add placement, should be considered orphaned
    location = ImageStorageLocation.get(name="local_us")
    ImageStoragePlacement.create(storage=placeholder_blob, location=location)
    assert storage_model._is_storage_orphaned(placeholder_blob.id)


def test_gc_placeholder_blob_eventually_collected(default_tag_policy, initialized_db):
    """
    Tests if placeholder blobs are eventually collected once they get get a placement and their manifest
    is deleted.
    This ensures that placeholder blobs are not leaked indefinitely.
    """
    repo = model.repository.create_repository("devtable", "placeholder_cleanup", None)
    media_type, _ = MediaType.get_or_create(name="application/vnd.oci.image.manifest.v1+json")

    # Create placeholder blobs
    media_type, _ = MediaType.get_or_create(name="application/vnd.oci.image.manifest.v1+json")
    manifest_bytes = (
        '{"schemaVersion": 2, "mediaType": "application/vnd.oci.image.manifest.v1+json"}'
    )
    manifest = Manifest.create(
        repository=repo,
        digest=_get_digest(manifest_bytes.encode("utf-8")),
        manifest_bytes=manifest_bytes,
        media_type=media_type,
    )

    blob_list = []
    for i in range(0, 3):
        blob_content = random.randbytes(1024)
        placeholder_blob = ImageStorage.create(
            content_checksum=_get_digest(blob_content),
            image_size=len(blob_content),
            uncompressed_size=len(blob_content),
        )
        ManifestBlob.create(manifest=manifest, blob=placeholder_blob, repository=repo)

        # Download worker adds placement
        location = ImageStorageLocation.get(name="local_us")
        ImageStoragePlacement.create(storage=placeholder_blob, location=location)
        storage.put_content(
            ["local_us"],
            storage.blob_path(placeholder_blob.content_checksum),
            blob_content,
        )
        blob_list.append(placeholder_blob)

    # Delete manifest simulating manifest GC
    ManifestBlob.delete().where(ManifestBlob.manifest == manifest.id).execute()
    manifest.delete_instance()

    # Blob has placement but not references, should be GCed
    orphaned_ids = storage_model.garbage_collect_storage([blob.id for blob in blob_list])
    for blob in blob_list:
        assert blob.id in orphaned_ids
        assert not ImageStorage.select().where(ImageStorage.id == blob.id).exists()


def test_get_or_create_blob_with_lock_gets_existing(default_tag_policy, initialized_db):
    """
    Tests that get_or_create_blob_with_lock returns an existing blob without creating a duplicate.
    """
    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    # create initial blob
    existing_blob = ImageStorage.create(
        content_checksum=blob_digest,
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )

    # call the function
    result_blob = storage_model.get_or_create_blob_with_lock(
        digest=blob_digest,
        image_size=999,
    )

    assert result_blob.id == existing_blob.id
    assert result_blob.image_size == len(blob_content)

    assert ImageStorage.select().where(ImageStorage.content_checksum == blob_digest).count() == 1


def test_get_or_create_blob_with_lock_creates_new(default_tag_policy, initialized_db):
    """
    Verifies that the function creates a new blob if the blob doesn't exist.
    """
    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    # Verify blob doesn't exist in storage
    assert not ImageStorage.select().where(ImageStorage.content_checksum == blob_digest).exists()

    # create blob
    result_blob = storage_model.get_or_create_blob_with_lock(
        digest=blob_digest,
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )

    assert result_blob.content_checksum == blob_digest
    assert result_blob.image_size == len(blob_content)

    # verify that it was created in the database
    assert ImageStorage.select().where(ImageStorage.content_checksum == blob_digest).exists()


def test_get_or_create_blob_with_lock_fallback_gets_existing(default_tag_policy, initialized_db):
    """
    Verifies that when the lock cannot be acquired, the function falls back to
    getting an existing blob after a short delay.
    """
    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    # Create the blob first
    existing_blob = ImageStorage.create(
        content_checksum=blob_digest,
        image_size=len(blob_content),
    )

    # Patch GlobalLock to always raise LockNotAcquiredException
    from util.locking import LockNotAcquiredException

    class FailingLock:
        lock_factory = object()

        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            raise LockNotAcquiredException()

        def __exit__(self, *args):
            pass

    original_lock = storage_model.GlobalLock
    storage_model.GlobalLock = FailingLock
    try:
        result_blob = storage_model.get_or_create_blob_with_lock(
            digest=blob_digest,
            image_size=999,
        )
        assert result_blob.id == existing_blob.id
        assert (
            ImageStorage.select().where(ImageStorage.content_checksum == blob_digest).count() == 1
        )
    finally:
        storage_model.GlobalLock = original_lock


def test_get_or_create_blob_with_lock_fallback_creates_new(default_tag_policy, initialized_db):
    """
    Verifies that when the lock cannot be acquired and the blob doesn't exist,
    the function falls back to creating the blob without the lock.
    """
    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    assert not ImageStorage.select().where(ImageStorage.content_checksum == blob_digest).exists()

    from util.locking import LockNotAcquiredException

    class FailingLock:
        lock_factory = object()

        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            raise LockNotAcquiredException()

        def __exit__(self, *args):
            pass

    original_lock = storage_model.GlobalLock
    storage_model.GlobalLock = FailingLock
    try:
        result_blob = storage_model.get_or_create_blob_with_lock(
            digest=blob_digest,
            image_size=len(blob_content),
        )
        assert result_blob.content_checksum == blob_digest
        assert ImageStorage.select().where(ImageStorage.content_checksum == blob_digest).exists()
    finally:
        storage_model.GlobalLock = original_lock


def test_gc_manifest_list_with_children(default_tag_policy, initialized_db):
    """
    Tests that purging of a repository with a manifest list correctly removes all
    manifests and their children.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)

    # create three child manifests
    _, build1 = create_manifest_for_testing(repo, differentiation_field="amd64")
    _, build2 = create_manifest_for_testing(repo, differentiation_field="ppc64le")
    _, build3 = create_manifest_for_testing(repo, differentiation_field="arm64")

    # create index
    index_builder = OCIIndexBuilder()
    index_builder.add_manifest(build1, architecture="amd64", os="Linux")
    index_builder.add_manifest(build2, architecture="ppc64le", os="Linux")
    index_builder.add_manifest(build3, architecture="arm64", os="Linux")
    manifest_list = index_builder.build()

    created = model.oci.manifest.get_or_create_manifest(repo, manifest_list, storage)
    assert created

    # tag the manifest list
    model.oci.tag.retarget_tag("latest", created.manifest)

    # verify manifest child rows exist
    assert ManifestChild.select().where(ManifestChild.repository == repo).count() == 3

    # purge repo
    assert model.gc.purge_repository(repo, force=True)

    # verify eveything's cleaned up
    assert Manifest.select().where(Manifest.repository == repo).count() == 0
    assert ManifestChild.select().where(ManifestChild.repository == repo).count() == 0
    assert ManifestBlob.select().where(ManifestBlob.repository == repo).count() == 0


def test_gc_manifest_with_labels(default_tag_policy, initialized_db):
    """
    Tests that purging of a repository correctly GCs all labels associated with the manifests.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    assert repo
    manifest, _ = create_manifest_for_testing(repo, differentiation_field="labeled")

    # add labels to the manifest
    model.oci.label.create_manifest_label(
        manifest.id, "maintainer", "devtable@devtable.com", "manifest"
    )
    model.oci.label.create_manifest_label(manifest.id, "tester", "test@devtable.com", "manifest")
    model.oci.label.create_manifest_label(manifest.id, "version", "0.0.1", "manifest")

    assert ManifestLabel.select().where(ManifestLabel.repository == repo).count() == 3
    pre_gc_label_count = Label.select().count()

    # Purge repo
    assert model.gc.purge_repository(repo, force=True)

    assert Manifest.select().where(Manifest.repository == repo).count() == 0
    assert ManifestLabel.select().where(ManifestLabel.repository == repo).count() == 0
    assert Label.select().count() < pre_gc_label_count


def test_purge_manifest_list_no_infinite_loop(default_tag_policy, initialized_db):
    """
    Tests that purging a repository with manifest lists does not end in an infinite loop when
    child manifests have lower ID than their parent.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    assert repo

    built_manifests = []
    child_manifests = []

    # create a massive manifest list that contains 15 child image
    # Quay's batching process uses up to 10 manifests in a batch
    test_architectures = [
        "amd64",
        "386",
        "arm64",
        "arm",
        "ppc64le",
        "ppc64",
        "s390x",
        "mips64le",
        "mips64",
        "mipsle",
        "mips",
        "riscv64",
        "loong64",
        "sparc64",
        "wasm",
    ]
    for arch in test_architectures:
        child, build = create_manifest_for_testing(repo, differentiation_field=arch)
        built_manifests.append(build)
        child_manifests.append(child)

    index_builder = OCIIndexBuilder()
    for i, build in enumerate(built_manifests):
        index_builder.add_manifest(build, architecture=test_architectures[i], os="Linux")

    manifest_list = index_builder.build()

    created = model.oci.manifest.get_or_create_manifest(repo, manifest_list, storage)
    assert created
    model.oci.tag.retarget_tag("latest", created.manifest)

    # check if children have lower IDs than the parent
    for child in child_manifests:
        assert child.id < created.manifest.id

    assert model.gc.purge_repository(repo, force=True)
    assert Manifest.select().where(Manifest.repository == repo).count() == 0


def test_gc_shared_label_survives_partial_gc(default_tag_policy, initialized_db):
    """
    Tests that labels shared across multiple images survive the GC process and are not
    deleted during garbage collection.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)

    manifest1, _ = create_manifest_for_testing(repo, differentiation_field="shared1")
    manifest2, _ = create_manifest_for_testing(repo, differentiation_field="shared2")

    model.oci.tag.retarget_tag("tag1", manifest1)
    model.oci.tag.retarget_tag("tag2", manifest2)

    # add same label to both manifests
    label = Label.create(
        key="shared-key",
        value="shared-value",
        source_type=Label.source_type.get_id("manifest"),
        media_type=Label.media_type.get_id("text/plain"),
    )
    ManifestLabel.create(manifest=manifest1.id, label=label, repository=repo)
    ManifestLabel.create(manifest=manifest2.id, label=label, repository=repo)

    # delete tag1, GC manifest1
    now = datetime.utcnow()
    with freeze_time(now + timedelta(minutes=5)):
        delete_tag(repo, "tag1", expect_gc=True)

    # verify that label survived
    assert Label.select().where(Label.id == label.id).exists()
    assert not ManifestLabel.select().where(ManifestLabel.manifest == manifest1.id).exists()
    assert ManifestLabel.select().where(ManifestLabel.manifest == manifest2.id).exists()


def test_gc_manifest_list_partial_gc_child_in_use(default_tag_policy, initialized_db):
    """
    Tests that child images still in use by other manifests are not deleted when one of the
    parent's manifest list gets GCed.
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)

    # create child manifests
    child_shared, build_shared = create_manifest_for_testing(repo, differentiation_field="shared")
    child_only1, build_only1 = create_manifest_for_testing(repo, differentiation_field="only1")
    child_only2, build_only2 = create_manifest_for_testing(repo, differentiation_field="only2")

    # create two different manifest lists that share the child image
    index_builder1 = OCIIndexBuilder()
    index_builder1.add_manifest(build_shared, architecture="amd64", os="linux")
    index_builder1.add_manifest(build_only1, architecture="arm64", os="linux")
    list1 = index_builder1.build()

    index_builder2 = OCIIndexBuilder()
    index_builder2.add_manifest(build_shared, architecture="amd64", os="linux")
    index_builder2.add_manifest(build_only2, architecture="s390x", os="linux")
    list2 = index_builder2.build()

    created1 = model.oci.manifest.get_or_create_manifest(repo, list1, storage)
    created2 = model.oci.manifest.get_or_create_manifest(repo, list2, storage)
    assert created1
    assert created2

    model.oci.tag.retarget_tag("tag1", created1.manifest)
    model.oci.tag.retarget_tag("tag2", created2.manifest)

    # delete tag 1, GC manifest 1
    now = datetime.utcnow()
    with freeze_time(now + timedelta(minutes=5)):
        delete_tag(repo, "tag1", perform_gc=True, expect_gc=True)

    # shared child must survive
    assert Manifest.select().where(Manifest.id == child_shared.id).exists()

    # child_only1 should be deleted
    assert not Manifest.select().where(Manifest.id == child_only1.id).exists()

    # child_only2 must survive
    assert Manifest.select().where(Manifest.id == child_only2.id).exists()


def test_garbage_collect_storage_acquires_blob_delete_lock_with_gc_role(
    default_tag_policy, initialized_db, monkeypatch
):
    # End-to-end integration test for the lock-role feature.
    #
    # When repositorygcworker calls GlobalLock.configure(config, lock_role=
    # "repositorygcworker") at startup, _process_lock_role is set on the class.
    # Every subsequent GlobalLock("BLOB_DELETE_<digest>") instance must embed
    # that role as the first segment of _holder_id so that waiting registry
    # workers can distinguish a GC holder (must 503) from a registry holder
    # (safe to proceed).
    #
    # This test verifies the full path:
    #   configure(lock_role=...) → GlobalLock.__init__ → _holder_id prefix →
    #   observed by a spy before the lock is released.
    import functools

    import fakeredis
    import redis_lock

    # initialized_db permanently replaces data.model.storage.GlobalLock with a
    # no-op MockGlobalLock (see test/fixtures.py) the first time any test uses
    # it.  Restore the real GlobalLock on the storage module so that
    # garbage_collect_storage actually calls GlobalLock.__init__ and our spy
    # fires.  We also give it a fakeredis backend so the lock acquisition
    # succeeds (without real Redis the LockNotAcquiredException path fires and
    # GC silently skips deletion, giving a false-negative).
    server = fakeredis.FakeServer()
    conn = fakeredis.FakeStrictRedis(server=server)
    monkeypatch.setattr(GlobalLock, "lock_factory", functools.partial(redis_lock.Lock, conn))
    monkeypatch.setattr(storage_model, "GlobalLock", GlobalLock)

    # Simulate repositorygcworker startup: configure sets the process role.
    monkeypatch.setattr(GlobalLock, "_process_lock_role", "repositorygcworker")

    # Spy on GlobalLock.__init__ to capture _holder_id for every BLOB_DELETE
    # lock that GC creates during garbage_collect_storage.
    holder_ids_seen = []
    original_init = GlobalLock.__init__

    def spy_init(self, name, *args, **kwargs):
        original_init(self, name, *args, **kwargs)
        if name.startswith("BLOB_DELETE_"):
            holder_ids_seen.append(self._holder_id)

    monkeypatch.setattr(GlobalLock, "__init__", spy_init)

    # Create an orphaned blob with placement — the same pattern used by
    # test_gc_collects_orphaned_blobs_with_placement.  No ManifestBlob or
    # UploadedBlob rows reference it, so _is_storage_orphaned returns True and
    # garbage_collect_storage will attempt to acquire the BLOB_DELETE lock.
    location = ImageStorageLocation.get(name="local_us")
    blob_content = random.randbytes(1024)
    blob_digest = _get_digest(blob_content)

    orphan = ImageStorage.create(
        content_checksum=blob_digest,
        image_size=len(blob_content),
        uncompressed_size=len(blob_content),
    )
    ImageStoragePlacement.create(storage=orphan, location=location)
    storage.put_content(["local_us"], storage.blob_path(blob_digest), blob_content)

    storage_model.garbage_collect_storage([orphan.id])

    assert holder_ids_seen, (
        "No BLOB_DELETE lock was acquired — either the blob was not recognised as "
        "orphaned or GlobalLock.lock_factory was not properly patched."
    )
    assert all(h.startswith("repositorygcworker:") for h in holder_ids_seen), (
        f"Expected every BLOB_DELETE holder to start with 'repositorygcworker:', "
        f"got: {holder_ids_seen}"
    )


def test_purge_repository_removes_proxy_cache_queue_items(initialized_db):
    """
    Verifies that purging of repository content removes jobs
    """
    repo = model.repository.create_repository("devtable", "newrepo", None)
    digests = [sha256_digest(os.urandom(1024)) for _ in range(3)]

    # enqueue all for proxying under the repository
    for digest in digests:
        queue_id = proxy_cache_blob_queue.put(
            [
                "devtable",
                str(repo.id),
                digest,
            ],
            json.dumps(
                {
                    "digest": digest,
                    "repo_id": repo.id,
                    "username": "devtable",
                    "namespace": "devtable",
                }
            ),
        )
        assert queue_id is not None

    # purge the repository from database
    assert model.gc.purge_repository(repo, force=True)

    # assert that all jobs are returning False
    for digest in digests:
        assert not proxy_cache_blob_queue.alive(["devtable", str(repo.id), digest])


def test_purge_repository_keeps_other_repos_queue_items(initialized_db):
    """
    Verifies that only jobs part of a specific repository are deleted, while others
    are left where they are.
    """
    repo1 = model.repository.create_repository("devtable", "repo1", None)
    repo2 = model.repository.create_repository("devtable", "repo2", None)

    # enqueue 3 blobs for proxying under first and 1 job under the 2nd repo
    digests = [sha256_digest(os.urandom(1024)) for _ in range(3)]
    for digest in digests:
        assert proxy_cache_blob_queue.put(
            [
                "devtable",
                str(repo1.id),
                digest,
            ],
            json.dumps(
                {
                    "digest": digest,
                    "repo_id": repo1.id,
                    "username": "devtable",
                    "namespace": "devtable",
                }
            ),
        )

    repo2_digest = sha256_digest(os.urandom(1024))
    assert proxy_cache_blob_queue.put(
        ["devtable", str(repo2.id), repo2_digest],
        json.dumps(
            {
                "digest": repo2_digest,
                "repo_id": repo2.id,
                "username": "devtable",
                "namespace": "devtable",
            }
        ),
    )

    # purge repository 1 from the db
    assert model.gc.purge_repository(repo1, force=True)

    # verify that all jobs for repo1 were deleted and that the job for repo2 still exists
    for digest in digests:
        assert not proxy_cache_blob_queue.alive(["devtable", str(repo1.id), digest])

    assert proxy_cache_blob_queue.alive(["devtable", str(repo2.id), repo2_digest])


def test_purge_repository_without_queue_items_succeeds(initialized_db):
    """
    Verifies that purging of a repository with no proxy cache items does not raise
    an exception.
    """
    repo = model.repository.create_repository("devtable", "repo", None)

    # empty repository, GCing must succeed
    assert model.gc.purge_repository(repo, force=True)

    # explicitly verify that the repo doesn't exist
    assert not Repository.select().where(Repository.id == repo.id).exists()


def test_job_purge_doesnt_happen_if_feature_flag_is_turned_off(initialized_db):
    repo = model.repository.create_repository("devtable", "repo", None)

    with patch("features.PROXY_CACHE", False):
        with patch("data.model.gc._purge_proxy_cache_queued_jobs") as mock_purge:
            model.gc.purge_repository(repo, force=True)

        # assert that the _purge_proxy_cache_queued_jobs is not called
        mock_purge.assert_not_called()


def test_job_purge_does_happen_if_feature_flag_is_turned_on(initialized_db):
    """
    Same as the previous test, except it tests the positive outcome.
    """
    repo = model.repository.create_repository("devtable", "repo", None)

    with patch("features.PROXY_CACHE", True):
        with patch("data.model.gc._purge_proxy_cache_queued_jobs") as mock_purge:
            model.gc.purge_repository(repo, force=True)

        mock_purge.assert_called_once()
