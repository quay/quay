import json
import unittest
from io import BytesIO
from types import SimpleNamespace
from unittest.mock import patch

from registry import application as app

import endpoints.decorated
from app import storage
from data.registry_model import registry_model
from data.registry_model.blobuploader import BlobUploadSettings, upload_blob
from image.docker.schema2.manifest import DockerSchema2ManifestBuilder
from .specs import IndexV1TestSpec, build_v1_index_specs
from initdb import finished_database_for_testing, setup_database_for_testing
from util.names import parse_namespace_repository

NO_ACCESS_USER = "freshuser"
READ_ACCESS_USER = "reader"
CREATOR_ACCESS_USER = "creator"
ADMIN_ACCESS_USER = "devtable"


class EndpointTestCase(unittest.TestCase):
    def setUp(self):
        setup_database_for_testing(self)

    def tearDown(self):
        finished_database_for_testing(self)


class _SpecTestBuilder(type):
    @staticmethod
    def _test_generator(url, expected_status, open_kwargs, session_var_list):
        def test(self):
            with app.test_client() as c:
                if session_var_list:
                    # Temporarily remove the teardown functions
                    teardown_funcs = []
                    if None in app.teardown_request_funcs:
                        teardown_funcs = app.teardown_request_funcs[None]
                        app.teardown_request_funcs[None] = []

                    with c.session_transaction() as sess:
                        for sess_key, sess_val in session_var_list:
                            sess[sess_key] = sess_val

                    # Restore the teardown functions
                    app.teardown_request_funcs[None] = teardown_funcs

                rv = c.open(url, **open_kwargs)
                msg = "%s %s: %s expected: %s" % (
                    open_kwargs["method"],
                    url,
                    rv.status_code,
                    expected_status,
                )
                self.assertEqual(rv.status_code, expected_status, msg)

        return test

    def __new__(cls, name, bases, attrs):
        with app.test_request_context() as ctx:
            specs = attrs["spec_func"]()
            for test_spec in specs:
                url, open_kwargs = test_spec.get_client_args()

                if attrs["auth_username"]:
                    basic_auth = test_spec.gen_basic_auth(attrs["auth_username"], "password")
                    open_kwargs["headers"] = [("authorization", "%s" % basic_auth)]

                session_vars = []
                if test_spec.sess_repo:
                    ns, repo = parse_namespace_repository(test_spec.sess_repo, "library")
                    session_vars.append(("namespace", ns))
                    session_vars.append(("repository", repo))

                expected_status = getattr(test_spec, attrs["result_attr"])
                test = _SpecTestBuilder._test_generator(
                    url, expected_status, open_kwargs, session_vars
                )

                test_name_url = url.replace("/", "_").replace("-", "_")
                sess_repo = str(test_spec.sess_repo).replace("/", "_")
                test_name = "test_%s%s_%s_%s" % (
                    open_kwargs["method"].lower(),
                    test_name_url,
                    sess_repo,
                    attrs["result_attr"],
                )
                attrs[test_name] = test

        return type(name, bases, attrs)


class TestAnonymousAccess(EndpointTestCase, metaclass=_SpecTestBuilder):
    spec_func = build_v1_index_specs
    result_attr = "anon_code"
    auth_username = None


class TestNoAccess(EndpointTestCase, metaclass=_SpecTestBuilder):
    spec_func = build_v1_index_specs
    result_attr = "no_access_code"
    auth_username = NO_ACCESS_USER


class TestReadAccess(EndpointTestCase, metaclass=_SpecTestBuilder):
    spec_func = build_v1_index_specs
    result_attr = "read_code"
    auth_username = READ_ACCESS_USER


class TestCreatorAccess(EndpointTestCase, metaclass=_SpecTestBuilder):
    spec_func = build_v1_index_specs
    result_attr = "creator_code"
    auth_username = CREATOR_ACCESS_USER


class TestAdminAccess(EndpointTestCase, metaclass=_SpecTestBuilder):
    spec_func = build_v1_index_specs
    result_attr = "admin_code"
    auth_username = ADMIN_ACCESS_USER


class TestLegacyV1CrossRepositoryImageID(EndpointTestCase):
    @staticmethod
    def _cross_repository_test_data():
        authorized_repository_ref = registry_model.lookup_repository("devtable", "shared")
        other_repository_ref = registry_model.lookup_repository("buynlarge", "orgrepo")
        other_image_id = registry_model.get_tag_legacy_image_id(
            other_repository_ref, "latest", storage
        )

        assert authorized_repository_ref is not None
        assert other_repository_ref is not None
        assert other_image_id is not None

        return authorized_repository_ref, other_repository_ref, other_image_id

    @staticmethod
    def _create_schema2_test_image(repository_ref, source_tag):
        app_config = {"TESTING": True}
        layer_data = b"schema2-cross-repository-layer"
        with upload_blob(repository_ref, storage, BlobUploadSettings(500, 500)) as upload:
            upload.upload_chunk(app_config, BytesIO(layer_data))
            layer_blob = upload.commit_to_blob(app_config)

        config_json = json.dumps(
            {
                "architecture": "amd64",
                "os": "linux",
                "config": {},
                "rootfs": {"type": "layers", "diff_ids": [layer_blob.digest]},
                "history": [{"created_by": "/bin/sh -c test layer"}],
            }
        )
        with upload_blob(repository_ref, storage, BlobUploadSettings(500, 500)) as upload:
            upload.upload_chunk(app_config, BytesIO(config_json.encode("utf-8")))
            config_blob = upload.commit_to_blob(app_config)

        builder = DockerSchema2ManifestBuilder()
        builder.set_config_digest(config_blob.digest, config_blob.compressed_size)
        builder.add_layer(layer_blob.digest, layer_blob.compressed_size)
        manifest = builder.build()
        created_manifest, created_tag = registry_model.create_manifest_and_retarget_tag(
            repository_ref, manifest, source_tag, storage
        )
        assert created_manifest is not None
        assert created_tag is not None

        return registry_model.get_tag_legacy_image_id(repository_ref, source_tag, storage)

    @patch("endpoints.v1.tag.track_and_log")
    def test_put_tag_rejects_cross_repository_image_id(self, track_and_log):
        authorized_repository_ref = registry_model.lookup_repository("devtable", "shared")
        other_repository_ref = registry_model.lookup_repository("buynlarge", "orgrepo")
        source_tag = "schema2-source"
        requested_tag = "unauthorized-new-tag"

        assert authorized_repository_ref is not None
        assert other_repository_ref is not None

        other_image_id = self._create_schema2_test_image(other_repository_ref, source_tag)
        assert other_image_id is not None
        assert registry_model.get_repo_tag(other_repository_ref, requested_tag) is None
        assert registry_model.get_repo_tag(authorized_repository_ref, requested_tag) is None

        basic_auth = IndexV1TestSpec("/").gen_basic_auth("public", "password")
        with app.test_client() as c:
            rv = c.put(
                "/v1/repositories/devtable/shared/tags/%s" % requested_tag,
                data=json.dumps(other_image_id),
                content_type="application/json",
                headers=[("authorization", basic_auth)],
            )

        self.assertEqual(rv.status_code, 400)
        track_and_log.assert_not_called()

        # A vulnerable schema 2 retarget would create this tag in the manifest's repository.
        assert registry_model.get_repo_tag(other_repository_ref, requested_tag) is None
        assert registry_model.get_repo_tag(authorized_repository_ref, requested_tag) is None

    @patch("endpoints.v1.tag.track_and_log")
    def test_put_tag_logs_existing_image_retarget(self, track_and_log):
        repository_ref = registry_model.lookup_repository("devtable", "shared")
        image_id = registry_model.get_tag_legacy_image_id(repository_ref, "latest", storage)
        existing_tag = registry_model.get_repo_tag(repository_ref, "latest")

        assert repository_ref is not None
        assert image_id is not None
        assert existing_tag is not None

        basic_auth = IndexV1TestSpec("/").gen_basic_auth("public", "password")
        with app.test_client() as c:
            rv = c.put(
                "/v1/repositories/devtable/shared/tags/latest",
                data=json.dumps(image_id),
                content_type="application/json",
                headers=[("authorization", basic_auth)],
            )

        self.assertEqual(rv.status_code, 200)
        updated_tag = registry_model.get_repo_tag(repository_ref, "latest")
        assert updated_tag is not None

        track_and_log.assert_called_once()
        event_name, logged_repository = track_and_log.call_args.args
        self.assertEqual(event_name, "move_tag")
        self.assertEqual(logged_repository.id, repository_ref.id)
        self.assertEqual(
            track_and_log.call_args.kwargs,
            {
                "tag": "latest",
                "manifest_digest": updated_tag.manifest_digest,
                "original_manifest_digest": existing_tag.manifest_digest,
            },
        )

    @patch("endpoints.v1.tag.track_and_log")
    @patch("endpoints.v1.tag.lookup_manifest_builder")
    def test_put_tag_logs_manifest_builder_commit(self, lookup_manifest_builder, track_and_log):
        repository_ref = registry_model.lookup_repository("devtable", "shared")
        assert repository_ref is not None

        builder = lookup_manifest_builder.return_value
        builder.lookup_layer.return_value = object()
        builder.commit_tag_and_manifest.return_value = SimpleNamespace(
            manifest_digest="sha256:committed-manifest"
        )

        basic_auth = IndexV1TestSpec("/").gen_basic_auth("public", "password")
        with app.test_client() as c:
            rv = c.put(
                "/v1/repositories/devtable/shared/tags/audit-new-tag",
                data=json.dumps("legacy-image-id"),
                content_type="application/json",
                headers=[("authorization", basic_auth)],
            )

        self.assertEqual(rv.status_code, 200)
        track_and_log.assert_called_once()
        event_name, logged_repository = track_and_log.call_args.args
        self.assertEqual(event_name, "create_tag")
        self.assertEqual(logged_repository.id, repository_ref.id)
        self.assertEqual(
            track_and_log.call_args.kwargs,
            {
                "tag": "audit-new-tag",
                "manifest_digest": "sha256:committed-manifest",
                "original_manifest_digest": None,
            },
        )

    def test_image_reads_reject_cross_repository_image_id(self):
        _, _, other_image_id = self._cross_repository_test_data()
        basic_auth = IndexV1TestSpec("/").gen_basic_auth("public", "password")
        requests = [
            ("GET", "/v1/images/%s/json" % other_image_id),
            ("GET", "/v1/images/%s/ancestry" % other_image_id),
            ("GET", "/v1/images/%s/layer" % other_image_id),
            ("HEAD", "/v1/images/%s/layer" % other_image_id),
        ]

        with app.test_client() as c:
            with c.session_transaction() as sess:
                sess["namespace"] = "devtable"
                sess["repository"] = "shared"

            for method, url in requests:
                with self.subTest(method=method, url=url):
                    rv = c.open(
                        url,
                        method=method,
                        headers=[("authorization", basic_auth)],
                    )
                    self.assertEqual(rv.status_code, 404)


if __name__ == "__main__":
    unittest.main()
