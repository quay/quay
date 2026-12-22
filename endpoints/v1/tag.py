import json
import logging

from flask import abort, jsonify, make_response, request, session

from util.metrics.otel import trace

tracer = trace.get_tracer("quay.v1.tag")

from app import docker_v2_signing_key, model_cache, storage
from auth.decorators import process_auth
from auth.permissions import ModifyRepositoryPermission, ReadRepositoryPermission
from data.registry_model import registry_model
from data.registry_model.manifestbuilder import lookup_manifest_builder
from endpoints.decorators import (
    anon_protect,
    check_readonly,
    check_repository_state,
    parse_repository_name,
)
from endpoints.v1 import check_v1_push_enabled, v1_bp
from util.audit import track_and_log
from util.names import TAG_ERROR, TAG_REGEX

logger = logging.getLogger(__name__)


@v1_bp.route("/repositories/<repopath:repository>/tags", methods=["GET"])
@process_auth
@anon_protect
@parse_repository_name()
@tracer.start_as_current_span(
    "quay.endpoints.v1.tag.get_tags", record_exception=True, set_status_on_exception=True
)
def get_tags(namespace_name, repo_name):
    permission = ReadRepositoryPermission(namespace_name, repo_name)
    repository_ref = registry_model.lookup_repository(
        namespace_name, repo_name, kind_filter="image"
    )
    if permission.can() or (repository_ref is not None and repository_ref.is_public):
        if repository_ref is None:
            abort(404)

        tag_map = registry_model.get_legacy_tags_map(repository_ref, storage)
        return jsonify(tag_map)

    abort(403)


@v1_bp.route("/repositories/<repopath:repository>/tags/<tag>", methods=["GET"])
@process_auth
@anon_protect
@parse_repository_name()
@tracer.start_as_current_span(
    "quay.endpoints.v1.tag.get_tag", record_exception=True, set_status_on_exception=True
)
def get_tag(namespace_name, repo_name, tag):
    permission = ReadRepositoryPermission(namespace_name, repo_name)
    repository_ref = registry_model.lookup_repository(
        namespace_name, repo_name, kind_filter="image"
    )
    if permission.can() or (repository_ref is not None and repository_ref.is_public):
        if repository_ref is None:
            abort(404)

        image_id = registry_model.get_tag_legacy_image_id(repository_ref, tag, storage)
        if image_id is None:
            abort(404)

        resp = make_response('"%s"' % image_id)
        resp.headers["Content-Type"] = "application/json"
        return resp

    abort(403)


@v1_bp.route("/repositories/<repopath:repository>/tags/<tag>", methods=["PUT"])
@process_auth
@anon_protect
@parse_repository_name()
@check_repository_state
@check_v1_push_enabled()
@check_readonly
@tracer.start_as_current_span(
    "quay.endpoints.v1.tag.put_tag", record_exception=True, set_status_on_exception=True
)
def put_tag(namespace_name, repo_name, tag):
    permission = ModifyRepositoryPermission(namespace_name, repo_name)
    repository_ref = registry_model.lookup_repository(
        namespace_name, repo_name, kind_filter="image"
    )

    if permission.can() and repository_ref is not None:
        if not TAG_REGEX.match(tag):
            abort(400, TAG_ERROR)

        image_id = json.loads(request.data)
        existing_tag = registry_model.get_repo_tag(repository_ref, tag)
        original_manifest_digest = (
            existing_tag.manifest_digest if existing_tag is not None else None
        )
        audit_event = "move_tag" if existing_tag is not None else "create_tag"

        # Check for the image ID first in a builder (for an in-progress push).
        builder = lookup_manifest_builder(
            repository_ref, session.get("manifest_builder"), storage, docker_v2_signing_key
        )
        if builder is not None:
            layer = builder.lookup_layer(image_id)
            if layer is not None:
                committed_tag = builder.commit_tag_and_manifest(tag, layer)
                if committed_tag is None:
                    abort(400)

                track_and_log(
                    audit_event,
                    repository_ref,
                    tag=tag,
                    manifest_digest=committed_tag.manifest_digest,
                    original_manifest_digest=original_manifest_digest,
                )
                return make_response("Created", 200)

        # Check if there is an existing image we should use (for PUT calls outside of a normal push
        # operation).
        legacy_image = registry_model.get_legacy_image(repository_ref, image_id, storage)
        if legacy_image is None:
            abort(400)

        updated_tag = registry_model.retarget_tag(
            repository_ref, tag, legacy_image, storage, docker_v2_signing_key
        )
        if updated_tag is None:
            abort(400)

        track_and_log(
            audit_event,
            repository_ref,
            tag=tag,
            manifest_digest=updated_tag.manifest_digest,
            original_manifest_digest=original_manifest_digest,
        )
        return make_response("Created", 200)

    abort(403)


@v1_bp.route("/repositories/<repopath:repository>/tags/<tag>", methods=["DELETE"])
@process_auth
@anon_protect
@parse_repository_name()
@check_repository_state
@check_v1_push_enabled()
@check_readonly
@tracer.start_as_current_span(
    "quay.endpoints.v1.tag.delete_tag", record_exception=True, set_status_on_exception=True
)
def delete_tag(namespace_name, repo_name, tag):
    permission = ModifyRepositoryPermission(namespace_name, repo_name)
    repository_ref = registry_model.lookup_repository(
        namespace_name, repo_name, kind_filter="image"
    )

    if permission.can() and repository_ref is not None:
        if not registry_model.delete_tag(model_cache, repository_ref, tag):
            abort(404)

        track_and_log("delete_tag", repository_ref, tag=tag)
        return make_response("Deleted", 200)

    abort(403)
