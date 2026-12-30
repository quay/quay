import hashlib
import json
import time
from io import BytesIO
from typing import Any
from unittest.mock import Mock, patch

import pytest
from flask import url_for
from playhouse.test_utils import count_queries

from app import app as realapp
from app import instance_keys, storage
from auth.auth_context_type import ValidatedAuthContext
from data import model
from data.cache.impl import InMemoryDataModelCache
from data.cache.test.test_cache import TEST_CACHE_CONFIG
from data.database import Manifest
from data.model.oci.tag import set_tag_immutable
from data.registry_model import registry_model
from data.registry_model.blobuploader import BlobUploadSettings, upload_blob
from digest.digest_tools import sha256_digest
from endpoints.test.shared import conduct_call, toggle_feature
from image.docker.schema2.test.test_config import (
    CONFIG_BYTES,
    CONFIG_DIGEST,
    CONFIG_SIZE,
)
from image.oci import (
    OCI_IMAGE_CONFIG_CONTENT_TYPE,
    OCI_IMAGE_INDEX_CONTENT_TYPE,
    OCI_IMAGE_MANIFEST_CONTENT_TYPE,
)
from test.fixtures import *  # noqa: F401, F403
from util.security.registry_jwt import build_context_and_subject, generate_bearer_token


def test_e2e_query_count_manifest_norewrite(client, app):
    repo_ref = registry_model.lookup_repository("devtable", "simple")
    tag = registry_model.get_repo_tag(repo_ref, "latest")
    manifest = registry_model.get_manifest_for_tag(tag)

    params = {
        "repository": "devtable/simple",
        "manifest_ref": manifest.digest,
    }

    user = model.user.get_user("devtable")
    access = [
        {
            "type": "repository",
            "name": "devtable/simple",
            "actions": ["pull", "push"],
        }
    ]

    context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
    token = generate_bearer_token(
        realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
    )

    headers = {
        "Authorization": "Bearer %s" % token,
    }

    # Conduct a call to prime the instance key and other caches.
    conduct_call(
        client,
        "v2.write_manifest_by_digest",
        url_for,
        "PUT",
        params,
        expected_code=201,
        headers=headers,
        raw_body=manifest.internal_manifest_bytes.as_encoded_str(),
    )

    timecode = time.time()

    def get_time():
        return timecode + 10

    with patch("time.time", get_time):
        # Necessary in order to have the tag updates not occur in the same second, which is the
        # granularity supported currently.
        with count_queries() as counter:
            conduct_call(
                client,
                "v2.write_manifest_by_digest",
                url_for,
                "PUT",
                params,
                expected_code=201,
                headers=headers,
                raw_body=manifest.internal_manifest_bytes.as_encoded_str(),
            )

        assert counter.count <= 27


INVALID_DOCKER_V2_MANIFEST = json.dumps(
    {
        "schemaVersion": 2,
        "mediaType": "application/vnd.docker.distribution.manifest.v2+json",
        "config": {
            "mediaType": "application/vnd.docker.container.image.v1+json",
            "size": CONFIG_SIZE,
            "digest": CONFIG_DIGEST,
        },
        "layers": [
            {
                "mediaType": "application/vnd.docker.image.rootfs.diff.tar.gzip",
                "size": 1234,
                "digest": "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
            },
            {
                "mediaType": "application/vnd.docker.image.rootfs.diff.tar.gzip",
                "size": 32654,
                "digest": "sha256:e692418e4cbaf90ca69d05a66403747baa33ee08806650b51fab815ad7fc331f",
            },
            {
                "mediaType": "application/vnd.docker.image.rootfs.diff.tar.gzip",
                "size": -1,
                "digest": "sha256:3c3a4604a545cdc127456d94e421cd355bca5b528f4a9c1905b15da2eb4a4c6b",
            },
            {
                "mediaType": "application/vnd.docker.image.rootfs.diff.tar.gzip",
                "size": 73109,
                "digest": "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
            },
        ],
    }
).encode("utf-8")


def test_push_malformed_manifest_docker_v2s2(client, app):
    repo_ref = registry_model.lookup_repository("devtable", "simple")

    params = {
        "repository": "devtable/simple",
        "manifest_ref": "sha256:" + hashlib.sha256(INVALID_DOCKER_V2_MANIFEST).hexdigest(),
    }

    user = model.user.get_user("devtable")
    access = [
        {
            "type": "repository",
            "name": "devtable/simple",
            "actions": ["pull", "push"],
        }
    ]

    context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
    token = generate_bearer_token(
        realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
    )

    headers = {
        "Authorization": "Bearer %s" % token,
    }

    # Conduct a call to prime the instance key and other caches.
    conduct_call(
        client,
        "v2.write_manifest_by_digest",
        url_for,
        "PUT",
        params,
        expected_code=400,
        headers=headers,
        raw_body=INVALID_DOCKER_V2_MANIFEST,
    )


INVALID_OCI_MANIFEST = json.dumps(
    {
        "schemaVersion": 2,
        "config": {
            "mediaType": "application/vnd.oci.image.config.v1+json",
            "size": 7023,
            "digest": "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7",
        },
        "layers": [
            {
                "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
                "size": 32654,
                "digest": "sha256:9834876dcfb05cb167a5c24953eba58c4ac89b1adf57f28f2f9d09af107ee8f0",
            },
            {
                "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
                "size": -1,
                "digest": "sha256:3c3a4604a545cdc127456d94e421cd355bca5b528f4a9c1905b15da2eb4a4c6b",
            },
            {
                "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
                "size": 73109,
                "digest": "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
            },
        ],
        "annotations": {"com.example.key1": "value1", "com.example.key2": "value2"},
    }
).encode("utf-8")


def test_push_malformed_manifest_oci_manifest(client, app):
    repo_ref = registry_model.lookup_repository("devtable", "simple")

    params = {
        "repository": "devtable/simple",
        "manifest_ref": "sha256:" + hashlib.sha256(INVALID_OCI_MANIFEST).hexdigest(),
    }

    user = model.user.get_user("devtable")
    access = [
        {
            "type": "repository",
            "name": "devtable/simple",
            "actions": ["pull", "push"],
        }
    ]

    context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
    token = generate_bearer_token(
        realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
    )

    headers = {
        "Authorization": "Bearer %s" % token,
    }

    # Conduct a call to prime the instance key and other caches.
    conduct_call(
        client,
        "v2.write_manifest_by_digest",
        url_for,
        "PUT",
        params,
        expected_code=400,
        headers=headers,
        raw_body=INVALID_OCI_MANIFEST,
    )


def test_fetch_manifest_by_digest_tracks_pull_metrics(client, app):
    """
    Test that fetching a manifest by digest calls the pull metrics tracking.

    This test verifies that PROJQUAY-9877 is fixed: "Last Pulled" and "Pull Count"
    should update when image is pulled by digest, not just by tag.
    """
    repo_ref = registry_model.lookup_repository("devtable", "simple")
    tag = registry_model.get_repo_tag(repo_ref, "latest")
    manifest = registry_model.get_manifest_for_tag(tag)

    params = {
        "repository": "devtable/simple",
        "manifest_ref": manifest.digest,
    }

    user = model.user.get_user("devtable")
    access = [
        {
            "type": "repository",
            "name": "devtable/simple",
            "actions": ["pull"],
        }
    ]

    context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
    token = generate_bearer_token(
        realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
    )

    headers = {
        "Authorization": "Bearer %s" % token,
    }

    # Mock the pullmetrics module to verify track_manifest_pull is called
    with patch("endpoints.v2.manifest.pullmetrics") as mock_pullmetrics:
        # Setup mock
        mock_event = Mock()
        mock_pullmetrics.get_event.return_value = mock_event

        # Fetch manifest by digest
        conduct_call(
            client,
            "v2.fetch_manifest_by_digest",
            url_for,
            "GET",
            params,
            expected_code=200,
            headers=headers,
        )

        # Verify that get_event was called and track_manifest_pull was invoked
        mock_pullmetrics.get_event.assert_called_once()
        mock_event.track_manifest_pull.assert_called_once()

        # Verify the call arguments
        call_args = mock_event.track_manifest_pull.call_args
        # First positional arg is repository_ref, second is manifest_digest
        assert call_args[0][1] == manifest.digest


def test_fetch_manifest_by_tagname_tracks_pull_metrics(client, app):
    """
    Test that fetching a manifest by tag name calls the pull metrics tracking.

    This is a companion test to ensure tag-based pulls are also tracked correctly.
    """
    params = {
        "repository": "devtable/simple",
        "manifest_ref": "latest",
    }

    user = model.user.get_user("devtable")
    access = [
        {
            "type": "repository",
            "name": "devtable/simple",
            "actions": ["pull"],
        }
    ]

    context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
    token = generate_bearer_token(
        realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
    )

    headers = {
        "Authorization": "Bearer %s" % token,
    }

    # Mock the pullmetrics module to verify track_tag_pull is called
    with patch("endpoints.v2.manifest.pullmetrics") as mock_pullmetrics:
        # Setup mock
        mock_event = Mock()
        mock_pullmetrics.get_event.return_value = mock_event

        # Fetch manifest by tag name
        conduct_call(
            client,
            "v2.fetch_manifest_by_tagname",
            url_for,
            "GET",
            params,
            expected_code=200,
            headers=headers,
        )

        # Verify that get_event was called and track_tag_pull was invoked
        mock_pullmetrics.get_event.assert_called_once()
        mock_event.track_tag_pull.assert_called_once()

        # Verify the call arguments
        call_args = mock_event.track_tag_pull.call_args
        # Args: repository_ref, tag_name, manifest_digest
        assert call_args[0][1] == "latest"  # tag_name


def test_delete_manifest_by_tag_immutable_returns_409(client, app):
    """Test that DELETE on an immutable tag returns 409 with TAG_IMMUTABLE error."""
    with toggle_feature("IMMUTABLE_TAGS", True):
        repo_ref = registry_model.lookup_repository("devtable", "simple")

        # Make the tag immutable
        set_tag_immutable(repo_ref.id, "latest", True)

        params = {
            "repository": "devtable/simple",
            "manifest_ref": "latest",
        }

        user = model.user.get_user("devtable")
        access = [
            {
                "type": "repository",
                "name": "devtable/simple",
                "actions": ["pull", "push"],
            }
        ]

        context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
        token = generate_bearer_token(
            realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
        )

        headers = {
            "Authorization": "Bearer %s" % token,
        }

        rv = conduct_call(
            client,
            "v2.delete_manifest_by_tag",
            url_for,
            "DELETE",
            params,
            expected_code=409,
            headers=headers,
        )

        # Verify TAG_IMMUTABLE error in response
        response_data = json.loads(rv.data)
        assert "errors" in response_data
        assert response_data["errors"][0]["code"] == "TAG_IMMUTABLE"


def test_delete_manifest_by_digest_immutable_returns_409(client, app):
    """Test that DELETE manifest by digest returns 409 when any tag is immutable."""
    with toggle_feature("IMMUTABLE_TAGS", True):
        repo_ref = registry_model.lookup_repository("devtable", "simple")
        tag = registry_model.get_repo_tag(repo_ref, "latest")
        manifest = registry_model.get_manifest_for_tag(tag)

        # Make the tag immutable
        set_tag_immutable(repo_ref.id, "latest", True)

        params = {
            "repository": "devtable/simple",
            "manifest_ref": manifest.digest,
        }

        user = model.user.get_user("devtable")
        access = [
            {
                "type": "repository",
                "name": "devtable/simple",
                "actions": ["pull", "push"],
            }
        ]

        context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
        token = generate_bearer_token(
            realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
        )

        headers = {
            "Authorization": "Bearer %s" % token,
        }

        rv = conduct_call(
            client,
            "v2.delete_manifest_by_digest",
            url_for,
            "DELETE",
            params,
            expected_code=409,
            headers=headers,
        )

        # Verify TAG_IMMUTABLE error in response
        response_data = json.loads(rv.data)
        assert "errors" in response_data
        assert len(response_data["errors"]) == 1

        error = response_data["errors"][0]
        assert error["code"] == "TAG_IMMUTABLE"
        assert "immutable" in error["message"].lower()
        assert "detail" in error
        assert "latest" in error["detail"]["message"]


def test_write_manifest_by_tagname_immutable_returns_409(client, app):
    """Test that PUT manifest on an immutable tag returns 409 with TAG_IMMUTABLE error."""
    with toggle_feature("IMMUTABLE_TAGS", True):
        repo_ref = registry_model.lookup_repository("devtable", "simple")
        tag = registry_model.get_repo_tag(repo_ref, "latest")
        manifest = registry_model.get_manifest_for_tag(tag)

        # Make the tag immutable
        set_tag_immutable(repo_ref.id, "latest", True)

        params = {
            "repository": "devtable/simple",
            "manifest_ref": "latest",
        }

        user = model.user.get_user("devtable")
        access = [
            {
                "type": "repository",
                "name": "devtable/simple",
                "actions": ["pull", "push"],
            }
        ]

        context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
        token = generate_bearer_token(
            realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
        )

        headers = {
            "Authorization": "Bearer %s" % token,
        }

        rv = conduct_call(
            client,
            "v2.write_manifest_by_tagname",
            url_for,
            "PUT",
            params,
            expected_code=409,
            headers=headers,
            raw_body=manifest.internal_manifest_bytes.as_encoded_str(),
        )

        # Verify TAG_IMMUTABLE error in response
        response_data = json.loads(rv.data)
        assert "errors" in response_data
        assert len(response_data["errors"]) == 1

        error = response_data["errors"][0]
        assert error["code"] == "TAG_IMMUTABLE"
        assert "immutable" in error["message"].lower()
        assert "detail" in error
        assert "latest" in error["detail"]["message"]


def test_tag_deletion_doesnt_return_stale_results(client, app):
    """
    Tests that deletion of a tag and subsequent pull does not return stale results for the tag
    from cache.
    """
    test_cache = InMemoryDataModelCache(TEST_CACHE_CONFIG)

    with (
        patch("endpoints.v2.tag.model_cache", test_cache),
        patch("endpoints.v2.manifest.model_cache", test_cache),
    ):
        repo_ref = registry_model.lookup_repository("devtable", "simple")
        assert repo_ref

        params_get_tags = {
            "repository": "devtable/simple",
        }

        params_delete_tag = {
            "repository": "devtable/simple",
            "manifest_ref": "latest",
        }

        # user info and access parameters
        user = model.user.get_user("devtable")
        access = [
            {
                "type": "repository",
                "name": "devtable/simple",
                "actions": ["pull", "push"],
            }
        ]

        # build context and auth
        context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
        token = generate_bearer_token(
            realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
        )

        headers = {
            "Authorization": "Bearer %s" % token,
        }

        # conduct GET tags/list to populate cache
        rv = conduct_call(
            client,
            "v2.list_all_tags",
            url_for,
            "GET",
            params_get_tags,
            expected_code=200,
            headers=headers,
        )

        # load response
        response_data = json.loads(rv.data)
        assert "latest" in response_data["tags"]

        # call delete method on the tag
        rv = conduct_call(
            client,
            "v2.delete_manifest_by_tag",
            url_for,
            "DELETE",
            params_delete_tag,
            expected_code=202,
            headers=headers,
        )

        # request another listing of tags, the tag "latest" should not be present
        rv = conduct_call(
            client,
            "v2.list_all_tags",
            url_for,
            "GET",
            params_get_tags,
            expected_code=200,
            headers=headers,
        )

        # load response
        response_data = json.loads(rv.data)
        assert "latest" not in response_data["tags"]


def test_manifest_deletion_doesnt_return_stale_results(client, app):
    """
    Tests that tag listing does not show tags associated with the deleted manifest when
    caching is enabled.
    """
    test_cache = InMemoryDataModelCache(TEST_CACHE_CONFIG)

    with (
        patch("endpoints.v2.tag.model_cache", test_cache),
        patch("endpoints.v2.manifest.model_cache", test_cache),
    ):
        repo_ref = registry_model.lookup_repository("devtable", "simple")
        assert repo_ref
        tag = registry_model.get_repo_tag(repo_ref, "latest")
        assert tag

        params_get_tags = {
            "repository": "devtable/simple",
        }

        # look up manifest digest for the "latest" tag in the repository
        manifest = registry_model.get_manifest_for_tag(tag)

        params_delete_manifest = {
            "repository": "devtable/simple",
            "manifest_ref": manifest.digest,
        }

        # user info and access parameters
        user = model.user.get_user("devtable")
        access = [
            {
                "type": "repository",
                "name": "devtable/simple",
                "actions": ["pull", "push"],
            }
        ]

        # build context and auth
        context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
        token = generate_bearer_token(
            realapp.config["SERVER_HOSTNAME"], subject, context, access, 600, instance_keys
        )

        headers = {
            "Authorization": "Bearer %s" % token,
        }

        # conduct GET tags/list to populate cache
        rv = conduct_call(
            client,
            "v2.list_all_tags",
            url_for,
            "GET",
            params_get_tags,
            expected_code=200,
            headers=headers,
        )

        # load response
        response_data = json.loads(rv.data)
        assert "latest" in response_data["tags"]

        # call delete method on the tag
        rv = conduct_call(
            client,
            "v2.delete_manifest_by_tag",
            url_for,
            "DELETE",
            params_delete_manifest,
            expected_code=202,
            headers=headers,
        )

        # request another listing of tags, the tag "latest" should not be present
        rv = conduct_call(
            client,
            "v2.list_all_tags",
            url_for,
            "GET",
            params_get_tags,
            expected_code=200,
            headers=headers,
        )

        # load response
        response_data = json.loads(rv.data)
        assert "latest" not in response_data["tags"]


NON_IMAGE_CONFIG = {"schemaVersion": "v1", "kind": "fbc-example", "entries": ["a", "b"]}
IMAGE_CONFIG: dict[str, Any] = {
    "architecture": "amd64",
    "os": "linux",
    "rootfs": {"type": "layers", "diff_ids": []},
}
IMAGE_CONFIG_WITH_NULL_LABEL = {**IMAGE_CONFIG, "config": {"Labels": {"some_label": None}}}


def _push_headers():
    user = model.user.get_user("devtable")
    access = [
        {
            "type": "repository",
            "name": "devtable/simple",
            "actions": ["pull", "push"],
        },
    ]
    context, subject = build_context_and_subject(ValidatedAuthContext(user=user))
    token = generate_bearer_token(
        realapp.config["SERVER_HOSTNAME"],
        subject,
        context,
        access,
        600,
        instance_keys,
    )
    # we cannot send it through conduct_call as it overwrites Content-type with application/json,
    # so we return header information back directly.
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": OCI_IMAGE_MANIFEST_CONTENT_TYPE,
    }
    return headers


def _upload(repo_ref, content):
    app_config = {"TESTING": True}
    with upload_blob(repo_ref, storage, BlobUploadSettings(500, 500)) as upload:
        upload.upload_chunk(app_config, BytesIO(content))
        blob = upload.commit_to_blob(app_config)
    return blob


def _oci_manifest(repo_ref, config, config_media_type, annotations=None, subject=None):
    config_blob = _upload(repo_ref, json.dumps(config).encode("utf-8"))
    layer_blob = _upload(repo_ref, b"hello\n")

    manifest = {
        "schemaVersion": 2,
        "mediaType": OCI_IMAGE_MANIFEST_CONTENT_TYPE,
        "config": {
            "mediaType": config_media_type,
            "digest": config_blob.digest,
            "size": config_blob.compressed_size,
        },
        "layers": [
            {
                "mediaType": "application/vnd.oci.image.layer.v1.tar",
                "digest": layer_blob.digest,
                "size": layer_blob.compressed_size,
            },
        ],
    }

    if annotations is not None:
        manifest["annotations"] = annotations

    if subject is not None:
        manifest["subject"] = subject

    return json.dumps(manifest).encode("utf-8")


@pytest.mark.parametrize(
    ("config", "annotations", "expected_status", "expected_message"),
    [
        pytest.param(
            NON_IMAGE_CONFIG,
            None,
            400,
            "config data does not match schema: 'rootfs' is a required property",
            id="non-image-config-labelled-as-image-config",
        ),
        pytest.param(
            IMAGE_CONFIG_WITH_NULL_LABEL,
            None,
            400,
            "config label values must be strings: some_label",
            id="null-config-label",
        ),
        pytest.param(
            IMAGE_CONFIG,
            {"com.example.count": 1},
            400,
            "annotation values must be strings: com.example.count",
            id="non-string-annotation",
        ),
        pytest.param(
            IMAGE_CONFIG_WITH_NULL_LABEL,
            {"some_label": "ok"},
            400,
            "config label values must be strings: some_label",
            id="null-config-label-overridden-by-annotation",
        ),
        pytest.param(
            IMAGE_CONFIG,
            {"proper_label": "value"},
            201,
            "Ok",
            id="manifest-properly-formatted-and-accepted-happy-path",
        ),
    ],
)
def test_validate_oci_manifest_push_with_different_config_layers(
    config, annotations, expected_status, expected_message, client, app
):
    """
    Verifies that the push of a malformed manifest is rejected during validation and before it's
    written into the database.
    """
    repo_ref = registry_model.lookup_repository("devtable", "simple")
    manifest_bytes = _oci_manifest(repo_ref, config, OCI_IMAGE_CONFIG_CONTENT_TYPE, annotations)
    manifest_digest = sha256_digest(manifest_bytes)

    rv = client.put(
        url_for(
            "v2.write_manifest_by_tagname", repository="devtable/simple", manifest_ref="rejected"
        ),
        data=manifest_bytes,
        headers=_push_headers(),
    )

    # verify that the request is rejected
    assert rv.status_code == expected_status, rv.data
    if rv.status_code != 201:
        error = json.loads(rv.data)["errors"][0]
        assert error["code"] == "MANIFEST_INVALID"
        assert expected_message in error["detail"]["message"]
        assert "Failed validating" not in error["detail"]["message"]

        # manifest was not written so we should not have a tag or a manifest row
        assert not Manifest.select().where(Manifest.digest == manifest_digest).exists()
        assert registry_model.get_repo_tag(repo_ref, "rejected") is None

    if rv.status_code == 201:
        assert rv.data == b"OK"
        assert rv.headers["Docker-Content-Digest"] == manifest_digest
        assert Manifest.select().where(Manifest.digest == manifest_digest).exists()
        tag = registry_model.get_repo_tag(repo_ref, "rejected")
        assert tag is not None
        assert tag.manifest_digest == manifest_digest


def test_push_oci_index_with_non_string_annotation_is_rejected(client, app):
    """
    Verifies that an OCI index with a non-string annotation is rejected by the registry.
    """
    repo_ref = registry_model.lookup_repository("devtable", "simple")
    index_bytes = json.dumps(
        {
            "schemaVersion": 2,
            "mediaType": OCI_IMAGE_INDEX_CONTENT_TYPE,
            "manifests": [],
            "annotations": {"x": 123},
        },
    ).encode("utf-8")

    digest = sha256_digest(index_bytes)

    headers = _push_headers()
    headers["Content-Type"] = OCI_IMAGE_INDEX_CONTENT_TYPE
    rv = client.put(
        url_for("v2.write_manifest_by_tagname", repository="devtable/simple", manifest_ref="index"),
        data=index_bytes,
        headers=headers,
    )

    assert rv.status_code == 400, rv.data
    error = json.loads(rv.data)["errors"][0]
    assert error["code"] == "MANIFEST_INVALID"
    assert "annotation values must be strings: x" in error["detail"]["message"]
    assert not Manifest.select().where(Manifest.digest == digest).exists()
    assert registry_model.get_repo_tag(repo_ref, "index") is None


def test_push_oci_manifest_with_subject_field_returns_subject_header(client, app):
    """
    Quay supports the referrers API and per OCI spec must return the OCI-Subject header
    if support for referrers is enabled.
    """
    repo_ref = registry_model.lookup_repository("devtable", "simple")
    data = b"hello world!"
    subject_digest = sha256_digest(data)
    subject = {
        "digest": subject_digest,
        "size": len(data),
        "mediaType": "application/vnd.oci.image.manifest.v1+json",
    }

    manifest_bytes = _oci_manifest(
        repo_ref, IMAGE_CONFIG, OCI_IMAGE_CONFIG_CONTENT_TYPE, None, subject
    )
    manifest_digest = sha256_digest(manifest_bytes)

    headers = _push_headers()
    headers["Content-Type"] = OCI_IMAGE_MANIFEST_CONTENT_TYPE
    rv = client.put(
        url_for(
            "v2.write_manifest_by_digest",
            repository="devtable/simple",
            manifest_ref=manifest_digest,
        ),
        data=manifest_bytes,
        headers=headers,
    )

    assert rv.status_code == 201, rv.data
    assert rv.headers.get("OCI-Subject", None) == subject_digest


def test_push_oci_manifest_with_subject_field_via_tag_returns_subject_header(client, app):
    """
    Same as the previous test except we now use a tag instead of a manifest digest during push.
    """
    repo_ref = registry_model.lookup_repository("devtable", "simple")
    data = b"hello world!"
    subject_digest = sha256_digest(data)
    subject = {
        "digest": subject_digest,
        "size": len(data),
        "mediaType": "application/vnd.oci.image.manifest.v1+json",
    }

    manifest_bytes = _oci_manifest(
        repo_ref, IMAGE_CONFIG, OCI_IMAGE_CONFIG_CONTENT_TYPE, None, subject
    )

    headers = _push_headers()
    headers["Content-Type"] = OCI_IMAGE_MANIFEST_CONTENT_TYPE
    rv = client.put(
        url_for(
            "v2.write_manifest_by_tagname",
            repository="devtable/simple",
            manifest_ref="subject-field",
        ),
        data=manifest_bytes,
        headers=headers,
    )

    assert rv.status_code == 201, rv.data
    assert rv.headers.get("OCI-Subject", None) == subject_digest


def test_push_oci_manifest_without_subject_does_not_contain_subject_field(client, app):
    repo_ref = registry_model.lookup_repository("devtable", "simple")
    manifest_bytes = _oci_manifest(
        repo_ref, IMAGE_CONFIG, OCI_IMAGE_CONFIG_CONTENT_TYPE, None, None
    )
    digest = sha256_digest(manifest_bytes)

    headers = _push_headers()
    headers["Content-Type"] = OCI_IMAGE_MANIFEST_CONTENT_TYPE

    rv = client.put(
        url_for("v2.write_manifest_by_digest", repository="devtable/simple", manifest_ref=digest),
        data=manifest_bytes,
        headers=headers,
    )

    assert rv.status_code == 201, rv.data
    assert rv.headers.get("OCI-Subject", None) is None


def test_push_oci_manifest_with_subject_field_does_not_return_subject_header_if_referrers_disabled(
    client, app
):
    """
    Header must not be returned if the referrers API is turned off.
    """
    repo_ref = registry_model.lookup_repository("devtable", "simple")
    data = b"hello world!"
    subject_digest = sha256_digest(data)
    subject = {
        "digest": subject_digest,
        "size": len(data),
        "mediaType": "application/vnd.oci.image.manifest.v1+json",
    }

    manifest_bytes = _oci_manifest(
        repo_ref, IMAGE_CONFIG, OCI_IMAGE_CONFIG_CONTENT_TYPE, None, subject
    )
    digest = sha256_digest(manifest_bytes)

    headers = _push_headers()
    headers["Content-Type"] = OCI_IMAGE_MANIFEST_CONTENT_TYPE

    with patch("features.REFERRERS_API", False):
        rv = client.put(
            url_for(
                "v2.write_manifest_by_digest", repository="devtable/simple", manifest_ref=digest
            ),
            data=manifest_bytes,
            headers=headers,
        )

    assert rv.status_code == 201, rv.data
    assert rv.headers.get("OCI-Subject", None) is None
