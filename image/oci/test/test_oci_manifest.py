import hashlib
import json
import re

import pytest

from image.docker.schema1 import DOCKER_SCHEMA1_MANIFEST_CONTENT_TYPE
from image.oci import (
    OCI_IMAGE_CONFIG_CONTENT_TYPE,
    OCI_IMAGE_MANIFEST_CONTENT_TYPE,
    register_artifact_type,
)
from image.oci.config import MalformedConfig
from image.oci.manifest import MalformedOCIManifest, OCIManifest
from image.shared.interfaces import ContentRetriever
from image.shared.schemautil import ContentRetrieverForTesting
from util.bytes import Bytes

SAMPLE_MANIFEST = """{
  "schemaVersion": 2,
  "config": {
    "mediaType": "application/vnd.oci.image.config.v1+json",
    "size": 7023,
    "digest": "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7"
  },
  "layers": [
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 32654,
      "digest": "sha256:9834876dcfb05cb167a5c24953eba58c4ac89b1adf57f28f2f9d09af107ee8f0"
    },
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 16724,
      "digest": "sha256:3c3a4604a545cdc127456d94e421cd355bca5b528f4a9c1905b15da2eb4a4c6b"
    },
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 73109,
      "digest": "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736"
    }
  ],
  "annotations": {
    "com.example.key1": "value1",
    "com.example.key2": "value2"
  }
}"""

SAMPLE_MANIFEST2 = """{
  "schemaVersion": 2,
  "config": {
    "mediaType": "application/vnd.oci.image.config.v1+json",
    "size": 7023,
    "digest": "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7"
  },
  "layers": [
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 32654,
      "digest": "sha256:9834876dcfb05cb167a5c24953eba58c4ac89b1adf57f28f2f9d09af107ee8f0"
    },
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 16724,
      "digest": "sha256:3c3a4604a545cdc127456d94e421cd355bca5b528f4a9c1905b15da2eb4a4c6b"
    },
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 73109,
      "digest": "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
      "annotations": {
        "com.example.layerkey1": "value1",
        "com.example.layerkey2": "value2"
      }
    }
  ],
  "annotations": {
    "com.example.key1": "value1",
    "com.example.key2": "value2"
  }
}"""
SAMPLE_MANIFEST2 = """{
  "schemaVersion": 2,
  "config": {
    "mediaType": "application/vnd.oci.image.config.v1+json",
    "size": 7023,
    "digest": "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7"
  },
  "layers": [
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 32654,
      "digest": "sha256:9834876dcfb05cb167a5c24953eba58c4ac89b1adf57f28f2f9d09af107ee8f0"
    },
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 16724,
      "digest": "sha256:3c3a4604a545cdc127456d94e421cd355bca5b528f4a9c1905b15da2eb4a4c6b"
    },
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 73109,
      "digest": "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
      "annotations": {
        "com.example.layerkey1": "value1",
        "com.example.layerkey2": "value2"
      }
    }
  ],
  "annotations": {
    "com.example.key1": "value1",
    "com.example.key2": "value2"
  }
}"""

SAMPLE_REMOTE_MANIFEST = """{
  "schemaVersion": 2,
  "config": {
    "mediaType": "application/vnd.oci.image.config.v1+json",
    "size": 7023,
    "digest": "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7"
  },
  "layers": [
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 32654,
      "digest": "sha256:9834876dcfb05cb167a5c24953eba58c4ac89b1adf57f28f2f9d09af107ee8f0"
    },
    {
      "mediaType": "application/vnd.oci.image.layer.nondistributable.v1.tar+gzip",
      "size": 16724,
      "digest": "sha256:3c3a4604a545cdc127456d94e421cd355bca5b528f4a9c1905b15da2eb4a4c6b",
      "urls": ["https://foo/bar"]
    },
    {
      "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
      "size": 73109,
      "digest": "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736"
    }
  ],
  "annotations": {
    "com.example.key1": "value1",
    "com.example.key2": "value2"
  }
}"""


def test_parse_basic_manifest():
    manifest = OCIManifest(Bytes.for_string_or_unicode(SAMPLE_MANIFEST))
    assert not manifest.is_manifest_list
    assert (
        manifest.digest == "sha256:855b4e9ce4a4e5121dbc51a4f7ebfe7c2d6bcd16b159e754224f44573cfed5c2"
    )

    assert manifest.blob_digests == [
        "sha256:9834876dcfb05cb167a5c24953eba58c4ac89b1adf57f28f2f9d09af107ee8f0",
        "sha256:3c3a4604a545cdc127456d94e421cd355bca5b528f4a9c1905b15da2eb4a4c6b",
        "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
        "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7",
    ]

    assert manifest.local_blob_digests == manifest.blob_digests

    assert len(manifest.filesystem_layers) == 3
    assert (
        str(manifest.leaf_filesystem_layer.digest)
        == "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736"
    )

    assert not manifest.has_remote_layer
    assert manifest.has_legacy_image
    assert manifest.annotations == {"com.example.key1": "value1", "com.example.key2": "value2"}


def test_parse_basic_remote_manifest():
    manifest = OCIManifest(Bytes.for_string_or_unicode(SAMPLE_REMOTE_MANIFEST))
    assert not manifest.is_manifest_list
    assert (
        manifest.digest == "sha256:dd18ed87a00474aff683cee7160771e043f1f0eadd780232715bc0678a984a5e"
    )

    assert manifest.blob_digests == [
        "sha256:9834876dcfb05cb167a5c24953eba58c4ac89b1adf57f28f2f9d09af107ee8f0",
        "sha256:3c3a4604a545cdc127456d94e421cd355bca5b528f4a9c1905b15da2eb4a4c6b",
        "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
        "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7",
    ]

    assert manifest.local_blob_digests == [
        "sha256:9834876dcfb05cb167a5c24953eba58c4ac89b1adf57f28f2f9d09af107ee8f0",
        "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
        "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7",
    ]

    assert len(manifest.filesystem_layers) == 3
    assert (
        str(manifest.leaf_filesystem_layer.digest)
        == "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736"
    )

    assert manifest.has_remote_layer

    assert not manifest.has_legacy_image
    assert not manifest.get_legacy_image_ids(None)


def test_get_schema1_manifest():
    retriever = ContentRetrieverForTesting.for_config(
        {
            "config": {
                "Labels": {
                    "foo": "bar",
                },
            },
            "rootfs": {"type": "layers", "diff_ids": []},
            "history": [
                {"created": "2018-04-03T18:37:09.284840891Z", "created_by": "foo"},
                {"created": "2018-04-12T18:37:09.284840891Z", "created_by": "bar"},
                {"created": "2018-04-03T18:37:09.284840891Z", "created_by": "foo"},
            ],
            "architecture": "amd64",
            "os": "linux",
        },
        "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7",
        7023,
    )

    manifest = OCIManifest(Bytes.for_string_or_unicode(SAMPLE_MANIFEST))
    assert manifest.get_manifest_labels(retriever) == {
        "com.example.key1": "value1",
        "com.example.key2": "value2",
        "foo": "bar",
    }

    schema1 = manifest.get_schema1_manifest("somenamespace", "somename", "sometag", retriever)
    assert schema1 is not None
    assert schema1.media_type == DOCKER_SCHEMA1_MANIFEST_CONTENT_TYPE
    assert set(schema1.local_blob_digests) == (
        set(manifest.local_blob_digests)
        - {"sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7"}
    )
    assert len(schema1.layers) == 3

    via_convert = manifest.convert_manifest(
        [schema1.media_type], "somenamespace", "somename", "sometag", retriever
    )
    assert via_convert.digest == schema1.digest


def test_get_schema1_manifest_missing_history():
    retriever = ContentRetrieverForTesting.for_config(
        {
            "config": {
                "Labels": {
                    "foo": "bar",
                },
                "Cmd": ["dosomething"],
            },
            "rootfs": {"type": "layers", "diff_ids": []},
            "architecture": "amd64",
            "os": "linux",
        },
        "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7",
        7023,
    )

    manifest = OCIManifest(Bytes.for_string_or_unicode(SAMPLE_MANIFEST))
    assert manifest.get_manifest_labels(retriever) == {
        "com.example.key1": "value1",
        "com.example.key2": "value2",
        "foo": "bar",
    }

    schema1 = manifest.get_schema1_manifest("somenamespace", "somename", "sometag", retriever)
    assert schema1 is not None
    assert schema1.media_type == DOCKER_SCHEMA1_MANIFEST_CONTENT_TYPE
    assert set(schema1.local_blob_digests) == (
        set(manifest.local_blob_digests)
        - {"sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7"}
    )
    assert len(schema1.layers) == 3

    via_convert = manifest.convert_manifest(
        [schema1.media_type], "somenamespace", "somename", "sometag", retriever
    )
    assert via_convert.digest == schema1.digest

    final_layer = schema1.leaf_layer
    assert final_layer.v1_metadata.command == '[["dosomething"]]'


def test_get_schema1_manifest_incorrect_history():
    retriever = ContentRetrieverForTesting.for_config(
        {
            "config": {
                "Labels": {
                    "foo": "bar",
                },
            },
            "rootfs": {"type": "layers", "diff_ids": []},
            "history": [
                {"created": "2018-04-03T18:37:09.284840891Z", "created_by": "foo"},
                {"created": "2018-04-03T18:37:09.284840891Z", "created_by": "foo"},
            ],
            "architecture": "amd64",
            "os": "linux",
        },
        "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7",
        7023,
    )

    manifest = OCIManifest(Bytes.for_string_or_unicode(SAMPLE_MANIFEST))
    assert manifest.get_manifest_labels(retriever) == {
        "com.example.key1": "value1",
        "com.example.key2": "value2",
        "foo": "bar",
    }

    with pytest.raises(MalformedOCIManifest):
        manifest.get_schema1_manifest("somenamespace", "somename", "sometag", retriever)


def test_validate_helm_oci_manifest():
    manifest_bytes = """{
      "schemaVersion":2,
      "config":{
        "mediaType":"application/vnd.cncf.helm.config.v1+json",
        "digest":"sha256:65a07b841ece031e6d0ec5eb948eacb17aa6d7294cdeb01d5348e86242951487",
        "size":141
      },
    "layers": [
      {
        "mediaType":"application/tar+gzip",
        "digest":"sha256:d84c9c29e0899862a0fa0f73da4d9f8c8c38e2da5d3258764aa7ba74bb914718",
        "size":3562
       }
      ]
    }"""

    HELM_CHART_CONFIG_TYPE = "application/vnd.cncf.helm.config.v1+json"
    HELM_CHART_LAYER_TYPES = ["application/tar+gzip"]
    register_artifact_type(HELM_CHART_CONFIG_TYPE, HELM_CHART_LAYER_TYPES)
    manifest = OCIManifest(Bytes.for_string_or_unicode(manifest_bytes))


def test_get_layers_for_custom_artifact():
    HELM_CHART_CONFIG_TYPE = "application/vnd.cncf.helm.config.v1+json"
    HELM_CHART_LAYER_TYPES = ["application/tar+gzip"]
    register_artifact_type(HELM_CHART_CONFIG_TYPE, HELM_CHART_LAYER_TYPES)

    helm_manifest_bytes = json.dumps(
        {
            "schemaVersion": 2,
            "config": {
                "mediaType": "application/vnd.cncf.helm.config.v1+json",
                "digest": "sha256:65a07b841ece031e6d0ec5eb948eacb17aa6d7294cdeb01d5348e86242951487",
                "size": 141,
            },
            "layers": [
                {
                    "mediaType": "application/tar+gzip",
                    "digest": "sha256:d84c9c29e0899862a0fa0f73da4d9f8c8c38e2da5d3258764aa7ba74bb914718",
                    "size": 3562,
                }
            ],
        }
    )

    manifest = OCIManifest(Bytes.for_string_or_unicode(helm_manifest_bytes))
    assert not manifest.is_image_manifest

    retriever = ContentRetrieverForTesting()
    layers = list(manifest.get_layers(retriever))
    assert len(layers) == 1

    layer = layers[0]
    assert (
        layer.blob_digest
        == "sha256:d84c9c29e0899862a0fa0f73da4d9f8c8c38e2da5d3258764aa7ba74bb914718"
    )
    assert layer.compressed_size == 3562
    assert layer.is_remote is False
    assert layer.command is None
    assert layer.created_datetime is None
    assert layer.author is None
    assert layer.comment is None
    assert layer.urls is None


def test_get_layers_for_multi_layer_artifact():
    CUSTOM_CONFIG = "application/vnd.example.config.v1+json"
    CUSTOM_LAYER = "application/vnd.example.data.v1+tar"
    register_artifact_type(CUSTOM_CONFIG, [CUSTOM_LAYER])

    manifest_bytes = json.dumps(
        {
            "schemaVersion": 2,
            "config": {
                "mediaType": CUSTOM_CONFIG,
                "digest": "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
                "size": 100,
            },
            "layers": [
                {
                    "mediaType": CUSTOM_LAYER,
                    "digest": "sha256:1111111111111111111111111111111111111111111111111111111111111111",
                    "size": 1000,
                },
                {
                    "mediaType": CUSTOM_LAYER,
                    "digest": "sha256:2222222222222222222222222222222222222222222222222222222222222222",
                    "size": 2000,
                },
            ],
        }
    )

    manifest = OCIManifest(Bytes.for_string_or_unicode(manifest_bytes))
    retriever = ContentRetrieverForTesting()
    layers = list(manifest.get_layers(retriever))

    assert len(layers) == 2
    assert (
        layers[0].blob_digest
        == "sha256:1111111111111111111111111111111111111111111111111111111111111111"
    )
    assert layers[0].compressed_size == 1000
    assert (
        layers[1].blob_digest
        == "sha256:2222222222222222222222222222222222222222222222222222222222222222"
    )
    assert layers[1].compressed_size == 2000


def test_get_layers_still_works_for_image_manifest():
    retriever = ContentRetrieverForTesting.for_config(
        {
            "config": {},
            "rootfs": {"type": "layers", "diff_ids": []},
            "history": [
                {"created": "2018-04-03T18:37:09.284840891Z", "created_by": "foo"},
                {"created": "2018-04-12T18:37:09.284840891Z", "created_by": "bar"},
                {"created": "2018-04-03T18:37:09.284840891Z", "created_by": "baz"},
            ],
            "architecture": "amd64",
            "os": "linux",
        },
        "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7",
        7023,
    )

    manifest = OCIManifest(Bytes.for_string_or_unicode(SAMPLE_MANIFEST))
    assert manifest.is_image_manifest

    layers = list(manifest.get_layers(retriever))
    assert len(layers) == 3
    assert layers[0].command is not None


INVALID_LAYER_SIZE_MANIFEST = json.dumps(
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


def test_invalid_layer_size_manifest():
    with pytest.raises(MalformedOCIManifest, match="invalid layer size"):
        OCIManifest(Bytes.for_string_or_unicode(INVALID_LAYER_SIZE_MANIFEST))


MANIFEST_WITH_LAYER_SIZE_0 = json.dumps(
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
                "size": 0,
                "digest": "sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            },
            {
                "mediaType": "application/vnd.oci.image.layer.v1.tar+gzip",
                "size": 73109,
                "digest": "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
            },
        ],
        "annotations": {"com.example.key1": "value1", "com.example.key2": "value2"},
    }
).encode()


def test_manifest_with_layer_size_0():
    digest = "sha256:" + hashlib.sha256(MANIFEST_WITH_LAYER_SIZE_0).hexdigest()
    manifest = OCIManifest(Bytes.for_string_or_unicode(MANIFEST_WITH_LAYER_SIZE_0))
    assert manifest.digest == digest
    assert manifest.blob_digests == [
        "sha256:9834876dcfb05cb167a5c24953eba58c4ac89b1adf57f28f2f9d09af107ee8f0",
        "sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "sha256:ec4b8955958665577945c89419d1af06b5f7636b4ac3da7f12184802ad867736",
        "sha256:b5b2b2c507a0944348e0303114d8d93aaaa081732b86451d9bce1f432a537bc7",
    ]


def test_manifest_layer_annotations():
    manifest = OCIManifest(Bytes.for_string_or_unicode(SAMPLE_MANIFEST2))
    assert manifest.annotations == {"com.example.key1": "value1", "com.example.key2": "value2"}

    for layer in manifest.filesystem_layers:
        assert hasattr(layer, "annotations")
        if layer.annotations:
            assert layer.annotations == {
                "com.example.layerkey1": "value1",
                "com.example.layerkey2": "value2",
            }


# a non image config, as pushed by
# oras push --config cfg.json:application/vnd.oci.image.config.v1+json
NON_IMAGE_CONFIG = {
    "schemaVersion": "v1",
    "kind": "fbc-example",
    "entries": ["a", "b"],
}
CONFIG_DIGEST = "sha256:" + "c" * 64
CONFIG_SIZE = 200
LAYER_DIGEST = "sha256:" + "d" * 64


def _manifest_with_config_type(config_media_type):
    """
    Constructs a manifest with the specified config media type.
    """
    manifest = json.dumps(
        {
            "schemaVersion": 2,
            "mediaType": OCI_IMAGE_MANIFEST_CONTENT_TYPE,
            "config": {
                "mediaType": config_media_type,
                "digest": CONFIG_DIGEST,
                "size": CONFIG_SIZE,
            },
            "layers": [
                {
                    "mediaType": "application/vnd.oci.image.layer.v1.tar",
                    "digest": LAYER_DIGEST,
                    "size": 6,
                },
            ],
        },
    )
    return OCIManifest(Bytes.for_string_or_unicode(manifest))


def test_validate_rejects_non_image_config_labelled_as_image_config():
    """
    Verifies that a container image manifest with a malformed config layer (missing required properties)
    is properly rejected.
    """
    manifest = _manifest_with_config_type(OCI_IMAGE_CONFIG_CONTENT_TYPE)
    retriever = ContentRetrieverForTesting.for_config(NON_IMAGE_CONFIG, CONFIG_DIGEST, CONFIG_SIZE)

    with pytest.raises(MalformedConfig) as excinfo:
        manifest.validate(retriever)

    # verify returned message
    message = str(excinfo.value)
    assert "'rootfs' is a required property" in message
    assert "Failed validating" not in message


class _RetrieverThatMustNotBeCalled(ContentRetriever):
    def get_manifest_bytes_with_digest(self, digest):
        pytest.fail(f"manifest {digest} must not be loaded")

    def get_blob_bytes_with_digest(self, digest):
        pytest.fail(f"blob {digest} must not be loaded")


def test_validate_does_not_parse_artifact_config():
    """
    Verifies that artifact configs are not parsed by the validator.
    """
    manifest = _manifest_with_config_type("application/vnd.example.fbc.config.v1+json")

    # Artifacts are not container images, they carry their own config layer: validate() must
    # not load their config at all.
    manifest.validate(_RetrieverThatMustNotBeCalled())


def test_layers_falls_back_to_manifest_layers_for_invalid_image_config():
    """
    Verifies that for invalid image configs we fall back to reading manifest layers
    directly from the manifest object.
    """
    manifest = _manifest_with_config_type(OCI_IMAGE_CONFIG_CONTENT_TYPE)
    retriever = ContentRetrieverForTesting.for_config(NON_IMAGE_CONFIG, CONFIG_DIGEST, CONFIG_SIZE)

    # list layers
    layers = list(manifest.get_layers(retriever))

    # verify that layers have been read
    assert [layer.blob_digest for layer in layers] == [LAYER_DIGEST]
    assert layers[0].layer_id == LAYER_DIGEST
    assert manifest.get_requires_empty_layer_blob(retriever) is False


def test_get_layers_still_raises_when_config_blob_is_missing():
    manifest = _manifest_with_config_type(OCI_IMAGE_CONFIG_CONTENT_TYPE)

    # a missing blob is a storage problem and not a legacy invalid config: we must raise
    with pytest.raises(MalformedOCIManifest):
        list(manifest.get_layers(ContentRetrieverForTesting()))


@pytest.mark.parametrize(
    ("location", "expected"),
    [("config", "config"), ("layers", "layers[0]"), ("subject", "subject")],
)
def test_validate_rejects_non_string_descriptor_annotations(location, expected):
    """
    Verifies that validation rejects non-string descriptors and annotations on manifests.
    """
    manifest_dict = {
        "schemaVersion": 2,
        "mediaType": OCI_IMAGE_MANIFEST_CONTENT_TYPE,
        "config": {
            "mediaType": "application/vnd.example.config.v1+json",
            "digest": CONFIG_DIGEST,
            "size": CONFIG_SIZE,
        },
        "layers": [
            {
                "mediaType": "application/vnd.oci.image.layer.v1.tar",
                "digest": LAYER_DIGEST,
                "size": 10,
            },
        ],
        "subject": {
            "mediaType": OCI_IMAGE_MANIFEST_CONTENT_TYPE,
            "digest": "sha256:" + "e" * 64,
            "size": 100,
        },
    }
    descriptor = manifest_dict["layers"][0] if location == "layers" else manifest_dict[location]
    descriptor["annotations"] = {"x": 123}

    # verify manifest
    manifest = OCIManifest(Bytes.for_string_or_unicode(json.dumps(manifest_dict)))
    with pytest.raises(MalformedOCIManifest, match=rf"{re.escape(expected)} annotation values"):
        manifest.validate(_RetrieverThatMustNotBeCalled())
