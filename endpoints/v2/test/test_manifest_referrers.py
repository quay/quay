import hashlib
import json

import pytest
from flask import url_for

from app import app as realapp
from app import instance_keys
from auth.auth_context_type import ValidatedAuthContext
from data import model
from data.registry_model import registry_model
from digest.digest_tools import sha256_digest
from image.oci import (
    OCI_IMAGE_CONFIG_CONTENT_TYPE,
    OCI_IMAGE_INDEX_CONTENT_TYPE,
    OCI_IMAGE_MANIFEST_CONTENT_TYPE,
)
from test.fixtures import *  # noqa: F401, F403
from util.security.registry_jwt import build_context_and_subject, generate_bearer_token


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


def test_manifest_referrers_return_empty_index_for_non_existent_subject(client, app):
    """
    Referring to a non-existent subject must not produce a 400 Manifest Invalid, but rather return an empty index back
    with a 200 set.
    """
    repo_ref = registry_model.lookup_repository("devtable", "simple")
    headers = _push_headers()
    headers["Content-Type"] = OCI_IMAGE_INDEX_CONTENT_TYPE
    non_existent_digest = "sha256:" + "a" * 64

    resp = client.get(
        url_for(
            "v2.list_manifest_referrers",
            repository="devtable/simple",
            manifest_ref=non_existent_digest,
        ),
        headers=headers,
    )

    assert resp.status_code == 200, resp.data
    assert len(json.loads(resp.data)["manifests"]) == 0
