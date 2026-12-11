import json
import os
from datetime import datetime, timedelta
from unittest.mock import Mock

import pytest
from mock import patch

from app import proxy_cache_blob_queue
from auth.scopes import READ_REPO
from auth.test.mock_oidc_server import (
    MOCK_PRIVATE_KEY,
    MOCK_PUBLIC_KEY,
    generate_mock_oidc_token,
)
from data import model
from data.database import (
    DeletedNamespace,
    EmailConfirmation,
    FederatedLogin,
    NamespaceNotification,
    OrgMirrorConfig,
    OrgMirrorRepository,
    OrgMirrorStatus,
    QueueItem,
    QuotaNotificationState,
    Repository,
    RepositoryState,
    SourceRegistryType,
    Team,
    User,
    Visibility,
    db_for_update,
)
from data.fields import Credential
from data.model import InvalidRobotCredentialException
from data.model.notification import create_notification
from data.model.oauth import (
    assign_token_to_user,
    get_oauth_application_for_client_id,
    get_token_assignment,
)
from data.model.organization import (
    InvalidOrganizationException,
    create_organization,
    get_organization,
    get_organizations,
)
from data.model.repository import create_repository
from data.model.team import add_user_to_team, create_team
from data.model.user import (
    InvalidRobotException,
    InvalidUsernameException,
    RobotAccountToken,
    attach_federated_login,
    change_username,
    create_robot,
    create_user_noverify,
    delete_namespace_via_marker,
    delete_robot,
    delete_user,
    generate_federated_robot_jwt_token,
    get_active_namespaces,
    get_active_users,
    get_estimated_robot_count,
    get_matching_users,
    get_namespace_users_by_usernames,
    get_public_repo_count,
    get_pull_credentials,
    get_quay_user_from_federated_login_name,
    get_user,
    list_entity_robot_permission_teams,
    list_namespace_robots,
    lookup_robot,
    mark_namespace_for_deletion,
    retrieve_robot_token,
    validate_reset_code,
    verify_robot,
    verify_robot_jwt_token,
)
from data.queue import WorkQueue
from digest.digest_tools import sha256_digest
from test.fixtures import *
from test.helpers import check_transitive_modifications
from util.security.instancekeys import InstanceKeys
from util.security.registry_jwt import generate_bearer_token
from util.security.token import encode_public_private_token
from util.timedeltastring import convert_to_timedelta


def _mock_quay_instance_keys():
    """InstanceKeys stub that signs and verifies with the shared mock RSA pair."""
    keys = Mock(InstanceKeys)
    keys.service_name = "quay"
    keys.local_key_id = "mock-key-id"
    keys.local_private_key = MOCK_PRIVATE_KEY
    keys.get_service_key_public_key = Mock(return_value=MOCK_PUBLIC_KEY)
    return keys


def _robot_context(robot_username):
    return {
        "kind": "user",
        "user": robot_username,
        "entity_kind": "robot",
        "entity_reference": robot_username,
    }


def test_federated_robot_jwt_includes_binding_without_api_scopes():
    binding = {"id": "binding-id", "version": 3}

    with (
        patch("data.model.user.build_context_and_subject", return_value=("context", "subject")),
        patch("data.model.user.generate_bearer_token") as generate_bearer_token,
    ):
        generate_federated_robot_jwt_token("keys", Mock(), None, binding)

    assert generate_bearer_token.call_args.args[-1] == {
        "federation_binding_id": "binding-id",
        "federation_binding_version": 3,
    }


def test_create_user_with_expiration(initialized_db):
    with patch("data.model.config.app_config", {"DEFAULT_TAG_EXPIRATION": "1h"}):
        user = create_user_noverify("foobar", "foo@example.com", email_required=False)
        assert user.removed_tag_expiration_s == 60 * 60


def test_robot_federation_config_locks_binding_before_versioning(initialized_db):
    creator = model.user.get_user("devtable")
    robot, _ = create_robot("federated-lock", creator)
    binding = {"issuer": "https://issuer.example", "subject": "original-subject"}
    model.user.create_robot_federation_config(robot, [binding])
    binding_id = model.user.get_robot_federation_config(robot)[0]["id"]

    with patch("data.model.user.db_for_update", wraps=db_for_update) as locked_query:
        updated = model.user.create_robot_federation_config(
            robot,
            [
                {
                    "id": binding_id,
                    "issuer": "https://issuer.example",
                    "subject": "updated-subject",
                }
            ],
        )

    assert locked_query.called
    assert updated[0]["version"] == 2


LEGACY_FEDERATION_BINDINGS = [
    {
        "issuer": "https://issuer.example",
        "subject": "system:serviceaccount:ci:builder-a",
        "audiences": ["quay"],
        "api_scopes": "repo:read",
    },
    {
        "issuer": "https://issuer.example",
        "subject": "system:serviceaccount:ci:builder-b",
        "audiences": ["quay"],
    },
]


def _store_legacy_federation_config(robot, bindings):
    """Write bindings in the pre-id JSON shape (no id, no version) straight into the row."""
    federated = FederatedLogin.get(FederatedLogin.user == robot)
    federated.metadata_json = json.dumps({"federation_config": bindings})
    federated.save()


def _legacy_federated_robot(name):
    robot, _ = create_robot(name, model.user.get_user("devtable"))
    _store_legacy_federation_config(robot, [dict(b) for b in LEGACY_FEDERATION_BINDINGS])
    return robot


def test_robot_federation_config_reads_legacy_bindings_with_stable_ids(initialized_db):
    robot = _legacy_federated_robot("legacy-fed-read")

    first_read = model.user.get_robot_federation_config(robot)
    second_read = model.user.get_robot_federation_config(robot)

    assert [entry.get("version") for entry in first_read] == [1, 1]
    assert all(entry.get("id") for entry in first_read)
    assert first_read[0]["id"] != first_read[1]["id"]
    assert first_read == second_read
    assert first_read[0]["id"] == model.user.legacy_federation_binding_id(first_read[0])
    # Reading never rewrites the stored JSON.
    stored = json.loads(FederatedLogin.get(FederatedLogin.user == robot).metadata_json)
    assert stored["federation_config"] == LEGACY_FEDERATION_BINDINGS


def test_robot_federation_config_save_assigns_unique_ids_to_legacy_bindings(initialized_db):
    # PROJQUAY-13549: two stored legacy bindings must not collapse under one null id.
    robot = _legacy_federated_robot("legacy-fed-save")

    saved = model.user.create_robot_federation_config(
        robot, [dict(b) for b in LEGACY_FEDERATION_BINDINGS]
    )

    assert [entry["subject"] for entry in saved] == [
        binding["subject"] for binding in LEGACY_FEDERATION_BINDINGS
    ]
    assert all(entry["id"] for entry in saved)
    assert len({entry["id"] for entry in saved}) == 2
    assert [entry["version"] for entry in saved] == [1, 1]
    stored = json.loads(FederatedLogin.get(FederatedLogin.user == robot).metadata_json)
    assert stored["federation_config"] == saved


def test_robot_federation_config_resave_keeps_legacy_binding_ids(initialized_db):
    robot = _legacy_federated_robot("legacy-fed-resave")
    before = model.user.get_robot_federation_config(robot)

    # The UI resaves exactly what it read: the derived ids persist and nothing is versioned up.
    resaved = model.user.create_robot_federation_config(robot, before)
    assert [(entry["id"], entry["version"]) for entry in resaved] == [
        (before[0]["id"], 1),
        (before[1]["id"], 1),
    ]
    stored = json.loads(FederatedLogin.get(FederatedLogin.user == robot).metadata_json)
    assert stored["federation_config"] == resaved

    # Removing one binding by id keeps the other with its id.
    retained = model.user.create_robot_federation_config(robot, [resaved[1]])
    assert retained == [resaved[1]]
    assert model.user.get_robot_federation_config(robot) == [resaved[1]]
    assert model.user.get_robot_federation_binding(robot, before[0]["id"], 1) is None
    assert model.user.get_robot_federation_binding(robot, before[1]["id"], 1) == resaved[1]


def test_robot_federation_binding_lookup_rejects_null_identity(initialized_db):
    robot = _legacy_federated_robot("legacy-fed-null")

    # A claim pair without a binding identity must never resolve to a stored binding.
    assert model.user.get_robot_federation_binding(robot, None, None) is None
    assert model.user.get_robot_federation_binding(robot, None, 1) is None

    binding_id = model.user.get_robot_federation_config(robot)[0]["id"]
    assert model.user.get_robot_federation_binding(robot, binding_id, None) is None
    assert model.user.get_robot_federation_binding(robot, binding_id, 1) is not None


@pytest.mark.parametrize(
    "binding",
    [
        {"issuer": "https://issuer.example", "subject": "sa"},
        {"issuer": "https://issuer.example", "subject": "sa", "id": None, "version": None},
        {"issuer": "https://issuer.example", "subject": "sa", "id": "", "version": 1},
        {"issuer": "https://issuer.example", "subject": "sa", "id": "binding-id", "version": 0},
        {"issuer": "https://issuer.example", "subject": "sa", "id": "binding-id", "version": "1"},
    ],
)
def test_federated_robot_jwt_refuses_binding_without_identity(binding):
    with (
        patch("data.model.user.build_context_and_subject", return_value=("context", "subject")),
        patch("data.model.user.generate_bearer_token") as generate_bearer_token,
    ):
        with pytest.raises(model.InvalidRobotCredentialException):
            generate_federated_robot_jwt_token("keys", Mock(), "repo:read", binding)

    assert not generate_bearer_token.called


def test_federated_robot_jwt_carries_normalized_legacy_binding_identity():
    legacy = dict(LEGACY_FEDERATION_BINDINGS[0])
    binding = model.user.normalize_robot_federation_bindings([legacy])[0]

    with (
        patch("data.model.user.build_context_and_subject", return_value=("context", "subject")),
        patch("data.model.user.generate_bearer_token") as generate_bearer_token,
    ):
        generate_federated_robot_jwt_token("keys", Mock(), "repo:read", binding)

    assert generate_bearer_token.call_args.args[-1] == {
        "api_scopes": "repo:read",
        "federation_binding_id": model.user.legacy_federation_binding_id(legacy),
        "federation_binding_version": 1,
    }


@pytest.mark.parametrize(
    "token_lifetime, time_since",
    [
        ("1m", "2m"),
        ("2m", "1m"),
        ("1h", "1m"),
    ],
)
def test_validation_code(token_lifetime, time_since, initialized_db):
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)
    created = datetime.now() - convert_to_timedelta(time_since)
    verification_code, unhashed = Credential.generate()
    confirmation = EmailConfirmation.create(
        user=user, pw_reset=True, created=created, verification_code=verification_code
    )
    encoded = encode_public_private_token(confirmation.code, unhashed)

    with patch("data.model.config.app_config", {"USER_RECOVERY_TOKEN_LIFETIME": token_lifetime}):
        result = validate_reset_code(encoded)
        expect_success = convert_to_timedelta(token_lifetime) >= convert_to_timedelta(time_since)
        assert expect_success == (result is not None)


@pytest.mark.parametrize(
    "disabled",
    [
        (True),
        (False),
    ],
)
@pytest.mark.parametrize(
    "deleted",
    [
        (True),
        (False),
    ],
)
def test_get_active_users(disabled, deleted, initialized_db):
    # Delete a user.
    deleted_user = model.user.get_user("public")
    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    mark_namespace_for_deletion(deleted_user, [], queue)

    users = get_active_users(disabled=disabled, deleted=deleted)
    deleted_found = [user for user in users if user.id == deleted_user.id]
    assert bool(deleted_found) == (deleted and disabled)

    for user in users:
        if not disabled:
            assert user.enabled


def test_mark_user_for_deletion(initialized_db):
    def create_transaction(db):
        return db.transaction()

    # Create a user and then mark it for deletion.
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)

    # Add some robots.
    create_robot("foo", user)
    create_robot("bar", user)

    assert lookup_robot("foobar+foo") is not None
    assert lookup_robot("foobar+bar") is not None
    assert len(list(list_namespace_robots("foobar"))) == 2

    # Add some federated user links.
    attach_federated_login(user, "google", "someusername")
    attach_federated_login(user, "github", "someusername")
    assert FederatedLogin.select().where(FederatedLogin.user == user).count() == 2
    assert FederatedLogin.select().where(FederatedLogin.service_ident == "someusername").exists()

    # Add an oauth assigned token
    org = model.organization.get_organization("buynlarge")
    application = model.oauth.create_application(
        org, "test", "http://foo/bar", "http://foo/bar/baz"
    )
    assigned_token = assign_token_to_user(
        application, user, "http://foo/bar/baz", READ_REPO.scope, "token"
    )
    assert get_token_assignment(assigned_token.uuid, user, org) is not None

    # Mark the user for deletion.
    queue = WorkQueue("testgcnamespace", create_transaction)
    marker_id = mark_namespace_for_deletion(user, [], queue)

    # Ensure the older user is still in the DB.
    older_user = User.get(id=user.id)
    assert older_user.username != "foobar"

    # Ensure the robots are deleted.
    with pytest.raises(InvalidRobotException):
        assert lookup_robot("foobar+foo")

    with pytest.raises(InvalidRobotException):
        assert lookup_robot("foobar+bar")

    assert len(list(list_namespace_robots(older_user.username))) == 0

    # Ensure the federated logins are gone.
    assert FederatedLogin.select().where(FederatedLogin.user == user).count() == 0
    assert (
        not FederatedLogin.select().where(FederatedLogin.service_ident == "someusername").exists()
    )

    # Ensure the oauth assigned token is gone
    assert get_token_assignment(assigned_token.uuid, user, org) is None

    # Complete the GC cycle so the DeletedNamespace marker is removed.
    with check_transitive_modifications():
        delete_namespace_via_marker(marker_id, [])

    # Ensure we can create a user with the same namespace again.
    new_user = create_user_noverify("foobar", "foo@example.com", email_required=False)
    assert new_user.username == "foobar"


def test_mark_organization_for_deletion(initialized_db):
    def create_transaction(db):
        return db.transaction()

    # Create a user and then mark it for deletion.
    user = get_user("devtable")
    org = create_organization("foobar", "foobar@devtable.com", user)

    # Add some robots.
    create_robot("foo", org)
    create_robot("bar", org)

    assert lookup_robot("foobar+foo") is not None
    assert lookup_robot("foobar+bar") is not None
    assert len(list(list_namespace_robots("foobar"))) == 2

    # Add some federated user links.
    attach_federated_login(org, "google", "someusername")
    attach_federated_login(org, "github", "someusername")
    assert FederatedLogin.select().where(FederatedLogin.user == org).count() == 2
    assert FederatedLogin.select().where(FederatedLogin.service_ident == "someusername").exists()

    # Add an oauth assigned token and application
    application1 = model.oauth.create_application(
        org, "test", "http://foo/bar", "http://foo/bar/baz"
    )
    application = model.oauth.create_application(
        org, "test2", "http://foo/bar", "http://foo/bar/baz"
    )
    assigned_token = assign_token_to_user(
        application, user, "http://foo/bar/baz", READ_REPO.scope, "token"
    )
    assert get_token_assignment(assigned_token.uuid, user, org) is not None

    # Mark the org for deletion.
    queue = WorkQueue("testgcnamespace", create_transaction)
    marker_id = mark_namespace_for_deletion(org, [], queue)

    # Ensure the older org is still in the DB (renamed to UUID).
    older_org = User.get(id=org.id)
    assert older_org.username != "foobar"

    # Ensure the robots are deleted.
    with pytest.raises(InvalidRobotException):
        assert lookup_robot("foobar+foo")

    with pytest.raises(InvalidRobotException):
        assert lookup_robot("foobar+bar")

    assert len(list(list_namespace_robots(older_org.username))) == 0

    # Ensure the federated logins are gone.
    assert FederatedLogin.select().where(FederatedLogin.user == org).count() == 0
    assert (
        not FederatedLogin.select().where(FederatedLogin.service_ident == "someusername").exists()
    )

    # Ensure the oauth assigned token is gone
    assert get_oauth_application_for_client_id(application1.client_id) is None
    assert get_oauth_application_for_client_id(application.client_id) is None
    assert get_token_assignment(assigned_token.uuid, org, org) is None

    # Complete the GC cycle so the DeletedNamespace marker is removed.
    with check_transitive_modifications():
        delete_namespace_via_marker(marker_id, [])

    # Ensure we can create an org with the same namespace again.
    new_org = create_organization("foobar", "foobar@devtable.com", user)
    assert new_org.username == "foobar"


def test_mark_organization_for_deletion_with_org_mirror(initialized_db):
    def create_transaction(db):
        return db.transaction()

    user = get_user("devtable")
    org = create_organization("foobar", "foobar@devtable.com", user)
    robot, _ = create_robot("mirrorbot", org)
    repo = create_repository("foobar", "mirrored", user)
    repo.state = RepositoryState.ORG_MIRROR
    repo.save()

    config = OrgMirrorConfig.create(
        organization=org,
        external_registry_type=SourceRegistryType.HARBOR,
        external_registry_url="https://harbor.example.com",
        external_namespace="my-project",
        internal_robot=robot,
        visibility=Visibility.get(name="private"),
        sync_interval=3600,
        sync_start_date=datetime.utcnow(),
        sync_status=OrgMirrorStatus.NEVER_RUN,
    )
    OrgMirrorRepository.create(
        org_mirror_config=config,
        repository_name="mirrored",
        repository=repo,
    )

    queue = WorkQueue("testgcnamespace", create_transaction)
    mark_namespace_for_deletion(org, [], queue)

    assert (
        not OrgMirrorRepository.select()
        .where(OrgMirrorRepository.org_mirror_config == config)
        .exists()
    )
    assert not OrgMirrorConfig.select().where(OrgMirrorConfig.id == config.id).exists()
    assert Repository.get_by_id(repo.id).state == RepositoryState.NORMAL


def test_delete_namespace_via_marker(initialized_db):
    def create_transaction(db):
        return db.transaction()

    # Create a user and then mark it for deletion.
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)

    # Add some repositories.
    create_repository("foobar", "somerepo", user)
    create_repository("foobar", "anotherrepo", user)

    # Mark the user for deletion.
    queue = WorkQueue("testgcnamespace", create_transaction)
    marker_id = mark_namespace_for_deletion(user, [], queue)

    # Delete the user.
    with check_transitive_modifications():
        delete_namespace_via_marker(marker_id, [])

    # Ensure the user was actually deleted.
    with pytest.raises(User.DoesNotExist):
        User.get(id=user.id)

    with pytest.raises(DeletedNamespace.DoesNotExist):
        DeletedNamespace.get(id=marker_id)


def test_delete_namespace_cleans_up_notifications(initialized_db):
    """Namespace GC removes NamespaceNotification and QuotaNotificationState rows."""

    def create_transaction(db):
        return db.transaction()

    user = create_user_noverify("foobar", "foo@example.com", email_required=False)

    model.notification.create_namespace_notification(
        user, "quota_warning", "email", {"email": "a@b.com"}, {}
    )
    QuotaNotificationState.create(
        namespace=user,
        threshold_percent=80,
        cleared=False,
    )

    assert (
        NamespaceNotification.select().where(NamespaceNotification.namespace == user).count() == 1
    )
    assert (
        QuotaNotificationState.select().where(QuotaNotificationState.namespace == user).count() == 1
    )

    queue = WorkQueue("testgcnamespace", create_transaction)
    marker_id = mark_namespace_for_deletion(user, [], queue)

    with check_transitive_modifications():
        delete_namespace_via_marker(marker_id, [])

    with pytest.raises(User.DoesNotExist):
        User.get(id=user.id)

    assert (
        NamespaceNotification.select().where(NamespaceNotification.namespace == user.id).count()
        == 0
    )
    assert (
        QuotaNotificationState.select().where(QuotaNotificationState.namespace == user.id).count()
        == 0
    )


def _enqueue_proxy_jobs(user):
    """
    Helper that enqueues proxy jobs, returning created repos and digests to the caller.
    """
    repos = []
    for i in range(3):
        repo = model.repository.create_repository(
            user.username,
            f"repo-{i}",
            None,
        )
        repos.append(repo)

    digests = [sha256_digest(os.urandom(1024)) for _ in range(3)]

    # enqueue one digest per repository for proxying
    for i in range(3):
        assert proxy_cache_blob_queue.put(
            [
                "foobar",
                str(repos[i].id),
                digests[i],
            ],
            json.dumps(
                {
                    "digest": digests[i],
                    "repo_id": repos[i].id,
                    "username": "foobar",
                    "namespace": "foobar",
                },
            ),
        )

    return repos, digests


def test_delete_namespace_removes_all_proxy_cache_jobs(initialized_db):
    """
    Verifies that after deletion of a namespace all proxy-cache jobs for that organization
    are also deleted.
    """

    def create_transaction(db):
        return db.transaction()

    # create a user
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)

    # create some repositories and digests and enqueue jobs
    repos, digests = _enqueue_proxy_jobs(user)

    queue = WorkQueue("testgcnamespace", create_transaction)
    marker_id = mark_namespace_for_deletion(user, [proxy_cache_blob_queue], queue)

    # delete the namespace and make sure it's deleted
    with check_transitive_modifications():
        delete_namespace_via_marker(marker_id, [proxy_cache_blob_queue])

    with pytest.raises(User.DoesNotExist):
        User.get(id=user.id)

    # verify that all jobs have been removed are no longer active
    for i in range(3):
        assert not proxy_cache_blob_queue.alive(["foobar", str(repos[i].id), digests[i]])


def test_purge_proxy_cache_jobs_from_already_marked_namespace(initialized_db):
    """
    Verifies that proxy jobs get cleaned on a namespace that has already been marked to be deleted.
    """

    def create_transaction(db):
        return db.transaction()

    # create a user
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)

    # create some repositories and digests and enqueue jobs
    repos, digests = _enqueue_proxy_jobs(user)

    queue = WorkQueue("testgcnamespace", create_transaction)
    # don't pass the proxy_cache_blob_queue in the list of queues
    # jobs should live through this deletion
    marker_id = mark_namespace_for_deletion(user, [], queue)

    # assert that jobs still exist
    for i in range(3):
        assert proxy_cache_blob_queue.alive(["foobar", str(repos[i].id), digests[i]])

    # attempt to clean up via marker
    with check_transitive_modifications():
        delete_namespace_via_marker(marker_id, [])

    with pytest.raises(User.DoesNotExist):
        User.get(id=user.id)

    # verify that all jobs have been removed are no longer active
    for i in range(3):
        assert not proxy_cache_blob_queue.alive(["foobar", str(repos[i].id), digests[i]])


@patch("features.PROXY_CACHE", True)
def test_purging_of_proxy_jobs_in_one_namespace_leaves_other_namespace_jobs_untouched(
    initialized_db,
):
    """
    Verifies that purging of proxy jobs in a specific namespace does not touch other proxy jobs
    in other namespaces. Specifically, if namespace "foo" gets deleted and then immediately
    recreated after deletion, jobs enqueued under old "foo" must be deleted, but jobs under
    new "foo" must stay.
    """

    def create_transaction(db):
        return db.transaction()

    # create initial user "foobar" and enqueue some jobs
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)
    old_foobar_repos, old_foobar_digests = _enqueue_proxy_jobs(user)

    # mark initial "foobar" for deletion
    queue = WorkQueue("testgcnamespace", create_transaction)
    marker_id = mark_namespace_for_deletion(user, [], queue)

    # at this point user "foobar" is renamed to a uuid, so create a new user named
    # "foobar" and enqueue some jobs
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)
    new_foobar_repos, new_foobar_digests = _enqueue_proxy_jobs(user)

    # at this point we should have 6 items in the QueueItem table
    assert (
        QueueItem.select()
        .where(QueueItem.queue_name.contains(proxy_cache_blob_queue._queue_name))
        .count()
        == 6
    )

    # delete the first "foobar" via the marker
    with check_transitive_modifications():
        delete_namespace_via_marker(marker_id, [])

    # assert that only 3 jobs remain
    assert (
        QueueItem.select()
        .where(QueueItem.queue_name.contains(proxy_cache_blob_queue._queue_name))
        .count()
        == 3
    )

    # assert that jobs for original "foobar" do not exist
    for repo, digest in zip(old_foobar_repos, old_foobar_digests):
        assert not proxy_cache_blob_queue.alive(["foobar", str(repo.id), digest])

    # assert that jobs for the new "foobar" exist
    for repo, digest in zip(new_foobar_repos, new_foobar_digests):
        assert proxy_cache_blob_queue.alive(["foobar", str(repo.id), digest])


def test_delete_namespace_bulk_state_update(initialized_db):
    """Repos must be bulk-marked MARKED_FOR_DELETION before purge_repository is called."""
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)
    repo_ids = set()
    for name in ("repo1", "repo2", "repo3", "repo4", "repo5"):
        repo_ids.add(create_repository("foobar", name, user).id)

    seen_states = []

    real_purge = model.gc.purge_repository

    def recording_purge(repo, force=False):
        seen_states.append((repo.id, repo.state))
        return real_purge(repo, force=force)

    with patch("data.model.user.gc.purge_repository", side_effect=recording_purge):
        result = delete_user(user, [])

    assert result is True
    assert len(seen_states) == 5
    for repo_id, state in seen_states:
        assert (
            state == RepositoryState.MARKED_FOR_DELETION
        ), f"repo {repo_id} was not pre-marked; purge_repository saw state {state}"


def test_delete_namespace_with_mixed_repo_states(initialized_db):
    """delete_user succeeds when some repos are already MARKED_FOR_DELETION."""
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)
    repo_normal = create_repository("foobar", "normal", user)
    repo_already = create_repository("foobar", "already_marked", user)

    Repository.update(state=RepositoryState.MARKED_FOR_DELETION).where(
        Repository.id == repo_already.id
    ).execute()

    result = delete_user(user, [])
    assert result is True

    with pytest.raises(User.DoesNotExist):
        User.get(id=user.id)


def test_mark_namespace_for_deletion_with_grace_period(initialized_db):
    """When available_after > 0, repos are preserved for recovery during the grace window."""
    user = get_user("devtable")
    org = create_organization("graceorg", "grace@example.com", user)

    robot, _ = create_robot("bot", org)
    create_team("graceteam", org, "member")
    attach_federated_login(org, "google", "grace_oidc")

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    marker_id = mark_namespace_for_deletion(org, [], queue, available_after=86400)

    assert marker_id is not None

    marker = DeletedNamespace.get(id=marker_id)
    assert marker.original_username == "graceorg"

    org_after = User.get(id=org.id)
    assert not org_after.enabled
    assert org_after.username != "graceorg"

    # Linked data is deleted; user row preserved for repo recovery.
    assert User.select().where(User.id == robot.id).count() == 0
    assert Team.select().where(Team.organization == org_after).count() == 0
    assert FederatedLogin.select().where(FederatedLogin.user == org_after).count() == 0

    # Queue item has the grace period delay.
    qi = QueueItem.get(id=marker.queue_id)
    assert qi.available_after > datetime.utcnow()


def test_mark_namespace_grace_period_config_allowlist(initialized_db):
    """Config-driven grace period only applies to namespaces in the allowlist."""
    user = get_user("devtable")
    org = create_organization("listed_org", "listed@example.com", user)
    org2 = create_organization("unlisted_org", "unlisted@example.com", user)

    robot_listed, _ = create_robot("bot", org)
    robot_unlisted, _ = create_robot("bot", org2)

    mock_config = {
        "NAMESPACE_GC_GRACE_PERIOD_SECONDS": 86400,
        "NAMESPACE_GC_GRACE_PERIOD_ALLOWLIST": ["listed_org"],
    }
    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())

    # Listed namespace gets grace period — robot deleted.
    with patch("data.model.config.app_config", mock_config):
        mark_namespace_for_deletion(org, [], queue)

    assert User.select().where(User.id == robot_listed.id).count() == 0

    # Unlisted namespace does NOT get grace period — robot deleted.
    with patch("data.model.config.app_config", mock_config):
        mark_namespace_for_deletion(org2, [], queue)

    assert User.select().where(User.id == robot_unlisted.id).count() == 0


def test_mark_namespace_for_deletion_without_grace_period(initialized_db):
    """Without a grace period, linked data is eagerly deleted (current behavior)."""
    user = get_user("devtable")
    org = create_organization("nograceorg", "nograce@example.com", user)

    create_robot("bot", org)
    attach_federated_login(org, "google", "nograce_oidc")

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    marker_id = mark_namespace_for_deletion(org, [], queue, available_after=0)

    assert marker_id is not None
    org_after = User.get(id=org.id)

    # Linked data is eagerly deleted.
    assert len(list(list_namespace_robots(org_after.username))) == 0
    assert FederatedLogin.select().where(FederatedLogin.user == org_after).count() == 0


def test_mark_namespace_gc_worker_cleans_repos_after_grace_period(initialized_db):
    """GC worker cleans up repos and the user row after linked data was eagerly deleted."""
    user = get_user("devtable")
    org = create_organization("deferorg", "defer@example.com", user)

    robot, _ = create_robot("bot", org)
    create_team("deferteam", org, "member")
    attach_federated_login(org, "google", "defer_oidc")

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    marker_id = mark_namespace_for_deletion(org, [], queue, available_after=86400)

    # Linked data deleted at mark time.
    assert User.select().where(User.id == robot.id).count() == 0
    assert FederatedLogin.select().where(FederatedLogin.user == org).count() == 0

    # Simulate GC worker running after grace period.
    with check_transitive_modifications():
        delete_namespace_via_marker(marker_id, [])

    # User row is cleaned up.
    with pytest.raises(User.DoesNotExist):
        User.get(id=org.id)


def test_force_delete_bypasses_grace_period(initialized_db):
    """force=True skips the grace period even for allowlisted namespaces."""
    user = get_user("devtable")
    org = create_organization("forceorg", "force@example.com", user)

    robot, _ = create_robot("bot", org)

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())

    with patch(
        "data.model.config.app_config",
        {
            "NAMESPACE_GC_GRACE_PERIOD_SECONDS": 86400,
            "NAMESPACE_GC_GRACE_PERIOD_ALLOWLIST": ["forceorg"],
        },
    ):
        marker_id = mark_namespace_for_deletion(org, [], queue, force=True)

    assert marker_id is not None

    # Linked data is eagerly deleted (no grace period).
    assert User.select().where(User.id == robot.id).count() == 0

    # Queue item is immediately available.
    marker = DeletedNamespace.get(id=marker_id)
    qi = QueueItem.get(id=marker.queue_id)
    assert qi.available_after <= datetime.utcnow()


def test_grace_period_blocks_namespace_reregistration(initialized_db):
    """Re-registering a namespace name is blocked while a DeletedNamespace marker exists."""
    user = get_user("devtable")
    org = create_organization("protectedorg", "protected@example.com", user)

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    mark_namespace_for_deletion(org, [], queue, available_after=86400)

    with patch(
        "data.model.config.app_config",
        {"DEFAULT_TAG_EXPIRATION": "2w"},
    ):
        with pytest.raises(InvalidUsernameException, match="Username is not available"):
            create_user_noverify("protectedorg", "new@example.com", email_required=False)

        with pytest.raises(InvalidOrganizationException, match="Username is not available"):
            create_organization("protectedorg", "new@example.com", user)


def test_no_grace_period_allows_immediate_reregistration(initialized_db):
    """When deleted without a grace period, the name is immediately available for reuse."""
    user = get_user("devtable")
    org = create_organization("expiredorg", "expired@example.com", user)

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    mark_namespace_for_deletion(org, [], queue, available_after=0)

    mock_config = {"DEFAULT_TAG_EXPIRATION": "2w"}

    with patch("data.model.config.app_config", mock_config):
        new_user = create_user_noverify("expiredorg", "new@example.com", email_required=False)
        assert new_user.username == "expiredorg"


def test_reregistration_blocked_regardless_of_allowlist(initialized_db):
    """Re-registering is blocked while a DeletedNamespace marker exists, even if the
    namespace is not in the current allowlist."""
    user = get_user("devtable")
    org = create_organization("unlistedorg", "unlisted@example.com", user)

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    marker_id = mark_namespace_for_deletion(org, [], queue, available_after=86400)

    with patch(
        "data.model.config.app_config",
        {
            "DEFAULT_TAG_EXPIRATION": "2w",
            "NAMESPACE_GC_GRACE_PERIOD_ALLOWLIST": ["some_other_org"],
        },
    ):
        with pytest.raises(InvalidUsernameException, match="Username is not available"):
            create_user_noverify("unlistedorg", "new@example.com", email_required=False)

    # After GC completes, the name becomes available again.
    with check_transitive_modifications():
        delete_namespace_via_marker(marker_id, [])

    with patch(
        "data.model.config.app_config",
        {"DEFAULT_TAG_EXPIRATION": "2w"},
    ):
        new_user = create_user_noverify("unlistedorg", "new@example.com", email_required=False)
        assert new_user.username == "unlistedorg"


def test_exhausted_retries_allows_reregistration(initialized_db):
    """When GC exhausts retries (retries_remaining=0), the queue item is dead and the
    namespace name should be available for reuse."""
    user = get_user("devtable")
    org = create_organization("stuckorg", "stuck@example.com", user)

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    marker_id = mark_namespace_for_deletion(org, [], queue, available_after=0)

    marker = DeletedNamespace.get(id=marker_id)
    qi = QueueItem.get(id=marker.queue_id)
    qi.retries_remaining = 0
    qi.save()

    mock_config = {"DEFAULT_TAG_EXPIRATION": "2w"}
    with patch("data.model.config.app_config", mock_config):
        new_user = create_user_noverify("stuckorg", "new@example.com", email_required=False)
        assert new_user.username == "stuckorg"


def test_exhausted_retries_with_future_available_allows_reregistration(initialized_db):
    """When retries are exhausted but available_after is still in the future (grace period),
    the queue item is dead and the namespace name should be available for reuse."""
    user = get_user("devtable")
    org = create_organization("futureorg", "future@example.com", user)

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    marker_id = mark_namespace_for_deletion(org, [], queue, available_after=86400)

    marker = DeletedNamespace.get(id=marker_id)
    qi = QueueItem.get(id=marker.queue_id)
    assert qi.available_after > datetime.utcnow()
    qi.retries_remaining = 0
    qi.save()

    mock_config = {"DEFAULT_TAG_EXPIRATION": "2w"}
    with patch("data.model.config.app_config", mock_config):
        new_user = create_user_noverify("futureorg", "new@example.com", email_required=False)
        assert new_user.username == "futureorg"


def test_missing_queue_item_allows_reregistration(initialized_db):
    """When the queue item has been cleaned up but the DeletedNamespace marker
    remains (e.g. QueueCleanupWorker ran but GC never completed), the name
    should be available for reuse."""
    user = get_user("devtable")
    org = create_organization("cleanedorg", "cleaned@example.com", user)

    queue = WorkQueue("testgcnamespace", lambda db: db.transaction())
    marker_id = mark_namespace_for_deletion(org, [], queue, available_after=0)

    marker = DeletedNamespace.get(id=marker_id)
    QueueItem.delete().where(QueueItem.id == int(marker.queue_id)).execute()

    mock_config = {"DEFAULT_TAG_EXPIRATION": "2w"}
    with patch("data.model.config.app_config", mock_config):
        new_user = create_user_noverify("cleanedorg", "new@example.com", email_required=False)
        assert new_user.username == "cleanedorg"


def test_delete_robot(initialized_db):
    # Create a robot account.
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)
    robot, _ = create_robot("foo", user)

    # Add some notifications and other rows pointing to the robot.
    create_notification("repo_push", robot)

    team = create_team("someteam", get_organization("buynlarge"), "member")
    add_user_to_team(robot, team)

    # Ensure the robot exists.
    assert lookup_robot(robot.username).id == robot.id

    # Delete the robot.
    delete_robot(robot.username)

    # Ensure it is gone.
    with pytest.raises(InvalidRobotException):
        lookup_robot(robot.username)


def test_get_matching_users(initialized_db):
    # Exact match.
    for user in User.select().where(User.organization == False, User.robot == False):
        assert list(get_matching_users(user.username))[0].username == user.username

    # Prefix matching.
    for user in User.select().where(User.organization == False, User.robot == False):
        assert user.username in [r.username for r in get_matching_users(user.username[:2])]


def test_get_matching_users_with_same_prefix(initialized_db):
    # Create a bunch of users with the same prefix.
    for index in range(0, 20):
        create_user_noverify("foo%s" % index, "foo%s@example.com" % index, email_required=False)

    # For each user, ensure that lookup of the exact name is found first.
    for index in range(0, 20):
        username = "foo%s" % index
        assert list(get_matching_users(username))[0].username == username

    # Prefix matching.
    found = list(get_matching_users("foo", limit=50))
    assert len(found) == 20


def test_robot(initialized_db):
    # Create a robot account.
    user = create_user_noverify("foobar", "foo@example.com", email_required=False)
    robot, token = create_robot("foo", user)
    assert retrieve_robot_token(robot) == token

    # Ensure we can retrieve its information.
    found = lookup_robot("foobar+foo")
    assert found == robot

    creds = get_pull_credentials("foobar+foo")
    assert creds is not None
    assert creds["username"] == "foobar+foo"
    assert creds["password"] == token

    assert verify_robot("foobar+foo", token, None) == robot

    with pytest.raises(InvalidRobotException):
        assert verify_robot("foobar+foo", "someothertoken", None)

    with pytest.raises(InvalidRobotException):
        assert verify_robot("foobar+unknownbot", token, None)


def test_robot_creation_rejects_robot_parent_without_persisting_nested_robot(initialized_db):
    parent = create_user_noverify("robotparent", "robotparent@example.com", email_required=False)
    robot, _ = create_robot("parent", parent)
    nested_robot_name = "robotparent+parent+nested"

    with pytest.raises(InvalidRobotException, match="Robot accounts cannot own robot accounts"):
        create_robot("nested", robot)

    assert User.select().where(User.username == nested_robot_name).count() == 0


def test_robot_creation_allows_user_and_organization_parents(initialized_db):
    user = create_user_noverify("robotuser", "robotuser@example.com", email_required=False)
    organization = create_organization("robotorg", "robotorg@example.com", user)

    user_robot, _ = create_robot("userrobot", user)
    organization_robot, _ = create_robot("organizationrobot", organization)

    assert user_robot.username == "robotuser+userrobot"
    assert organization_robot.username == "robotorg+organizationrobot"


def test_list_namespace_robots_underscore_namespace_exact_match(initialized_db):
    user = get_user("devtable")
    create_robot("bot", create_organization("ab_c", "ab_c@devtable.com", user))
    create_robot("bot", create_organization("abxc", "abxc@devtable.com", user))

    assert [r.username for r in list_namespace_robots("ab_c")] == ["ab_c+bot"]

    tuples = list_entity_robot_permission_teams("ab_c", include_permissions=True)
    assert {t.get(User.username) for t in tuples} == {"ab_c+bot"}


def test_change_username_underscore_namespace_exact_match(initialized_db):
    user = create_user_noverify("us_r", "us_r@example.com", email_required=False)
    other = create_user_noverify("usxr", "usxr@example.com", email_required=False)
    create_robot("mine", user)
    create_robot("theirs", other)

    change_username(user.id, "renamed")

    assert lookup_robot("renamed+mine") is not None
    assert lookup_robot("usxr+theirs") is not None


def test_delete_namespace_underscore_namespace_exact_match(initialized_db):
    def create_transaction(db):
        return db.transaction()

    user = get_user("devtable")
    org = create_organization("ab_c", "ab_c@devtable.com", user)
    create_robot("bot", org)
    create_robot("bot", create_organization("abxc", "abxc@devtable.com", user))

    queue = WorkQueue("testgcnamespace", create_transaction)
    marker_id = mark_namespace_for_deletion(org, [], queue)
    delete_namespace_via_marker(marker_id, [])

    with pytest.raises(InvalidRobotException):
        lookup_robot("ab_c+bot")

    assert lookup_robot("abxc+bot") is not None


def test_jwt_robot_token(initialized_db):
    user = get_user("devtable")
    org = create_organization("foobar", "foobar@devtable.com", user)
    create_robot("foo", org)

    mock_oidc_token = generate_mock_oidc_token(
        issuer="quay", audience="quay-aud", subject="foobar+foo"
    )
    robot, token = create_robot("foo", user)

    mock_instance_keys = Mock(InstanceKeys)
    mock_instance_keys.service_name = "quay"
    mock_instance_keys.get_service_key_public_key = Mock(return_value=MOCK_PUBLIC_KEY)

    with patch("data.model.config.app_config", {"SERVER_HOSTNAME": "quay-aud"}):
        verify_robot("foobar+foo", mock_oidc_token, mock_instance_keys)


def test_expired_jwt_robot_token_is_invalid_credential(initialized_db):
    user = get_user("devtable")
    create_robot("expired", user)

    mock_instance_keys = Mock(InstanceKeys)
    mock_instance_keys.service_name = "quay"
    mock_instance_keys.get_service_key_public_key = Mock(return_value=MOCK_PUBLIC_KEY)

    expired_token = generate_mock_oidc_token(
        issuer="quay",
        audience="quay-aud",
        subject="devtable+expired",
        # generate_mock_oidc_token interprets timestamps in local time, so use now() here.
        issued_at=datetime.now() - timedelta(hours=2),
        expiry_seconds=3600,
    )

    with patch("data.model.config.app_config", {"SERVER_HOSTNAME": "quay-aud"}):
        with pytest.raises(model.InvalidRobotCredentialException):
            verify_robot("devtable+expired", expired_token, mock_instance_keys)


@pytest.mark.parametrize(
    "access",
    [
        # Typical /v2/auth pull-only registry JWT (CVE repro shape).
        [{"type": "repository", "name": "devtable/frontend", "actions": ["pull"]}],
        # Elevated push+pull registry JWT.
        [{"type": "repository", "name": "devtable/frontend", "actions": ["push", "pull"]}],
        # Multi-repo registry grant list.
        [
            {"type": "repository", "name": "devtable/a", "actions": ["pull"]},
            {"type": "repository", "name": "devtable/b", "actions": ["pull"]},
        ],
        # Empty list is still registry-shaped (federation mints access as {}).
        [],
    ],
)
def test_verify_robot_rejects_registry_jwt_as_password(access, initialized_db):
    """CVE-2026-134651: registry bearer JWTs must not authenticate as robot password."""
    user = get_user("devtable")
    robot, _ = create_robot("regjwt", user)
    keys = _mock_quay_instance_keys()
    audience = "localhost:8080"
    registry_jwt = generate_bearer_token(
        audience,
        robot.username,
        _robot_context(robot.username),
        access,
        3600,
        keys,
    )

    with patch("data.model.config.app_config", {"SERVER_HOSTNAME": audience}):
        with pytest.raises(InvalidRobotCredentialException, match="Registry token"):
            verify_robot(robot.username, registry_jwt, keys)


def test_verify_robot_rejects_jti_jwt_as_password(initialized_db):
    """Persisted API-token JWT envelopes (jti) must not use the password JWT path."""
    user = get_user("devtable")
    robot, _ = create_robot("jtijwt", user)
    keys = _mock_quay_instance_keys()
    audience = "localhost:8080"
    api_shaped_jwt = generate_bearer_token(
        audience,
        robot.username,
        _robot_context(robot.username),
        {},
        3600,
        keys,
        {"jti": "00000000-0000-4000-8000-000000000001", "api_scopes": "repo:read"},
    )

    with patch("data.model.config.app_config", {"SERVER_HOSTNAME": audience}):
        with pytest.raises(InvalidRobotCredentialException, match="API token"):
            verify_robot(robot.username, api_shaped_jwt, keys)


def test_verify_robot_accepts_federation_shaped_jwt_without_registry_access(initialized_db):
    """Federated Quay JWTs mint access={} and must still pass verify_robot_jwt_token."""
    user = get_user("devtable")
    robot, _ = create_robot("fedjwt", user)
    keys = _mock_quay_instance_keys()
    audience = "localhost:8080"
    federation_shaped = generate_bearer_token(
        audience,
        robot.username,
        _robot_context(robot.username),
        {},
        3600,
        keys,
    )

    with patch("data.model.config.app_config", {"SERVER_HOSTNAME": audience}):
        assert verify_robot(robot.username, federation_shaped, keys) == robot


def test_verify_robot_jwt_token_accepts_federation_token_with_api_scopes(initialized_db):
    """Direct callers (e.g. STS tests) still validate federation JWTs via this helper."""
    user = get_user("devtable")
    robot, _ = create_robot("fedscopes", user)
    keys = _mock_quay_instance_keys()
    audience = "localhost:8080"
    federation_jwt = generate_bearer_token(
        audience,
        robot.username,
        _robot_context(robot.username),
        {},
        3600,
        keys,
        {
            "api_scopes": "repo:read",
            "federation_binding_id": "binding-id",
            "federation_binding_version": 1,
        },
    )

    with patch("data.model.config.app_config", {"SERVER_HOSTNAME": audience}):
        # Does not raise; binding enforcement belongs to validate_robot_api_jwt.
        verify_robot_jwt_token(robot.username, federation_jwt, keys)


def test_verify_robot_jwt_token_rejects_unknown_signing_key(initialized_db):
    """Invalid/untrusted JWTs must become credential errors, not uncaught decode errors."""
    user = get_user("devtable")
    robot, _ = create_robot("badsig", user)
    keys = _mock_quay_instance_keys()
    audience = "localhost:8080"
    token = generate_bearer_token(
        audience,
        robot.username,
        _robot_context(robot.username),
        {},
        3600,
        keys,
    )
    # Simulate rotated/unknown kid: token header kid no longer resolves.
    keys.get_service_key_public_key = Mock(return_value=None)

    with patch("data.model.config.app_config", {"SERVER_HOSTNAME": audience}):
        with pytest.raises(InvalidRobotCredentialException):
            verify_robot_jwt_token(robot.username, token, keys)


def test_verify_robot_still_accepts_robot_password_after_jwt_guards(initialized_db):
    user = create_user_noverify("pwguard", "pwguard@example.com", email_required=False)
    robot, token = create_robot("bot", user)
    assert verify_robot(robot.username, token, None) == robot


def test_get_estimated_robot_count(initialized_db):
    assert get_estimated_robot_count() >= RobotAccountToken.select().count()


def test_get_quay_user_from_federated_login_name(initialized_db):
    username = "non-existant-user"
    assert get_quay_user_from_federated_login_name(username) is None

    devtable_username = "devtable"
    # When quay.io username is same as SSO username
    result = get_quay_user_from_federated_login_name(devtable_username)
    assert result.username == devtable_username

    freshuser_username = "freshuser"  # SSO username
    public_username = "public"  # quayio username
    # When quay.io username is different from SSO username
    result = get_quay_user_from_federated_login_name(freshuser_username)
    assert result.username == public_username


def test_get_public_repo_count(initialized_db):
    username = "non-existant-user"
    assert get_public_repo_count(username) == 0

    public_username = "public"
    assert get_public_repo_count(public_username) == 1


def test_get_active_namespaces(initialized_db):
    num_active_users = len(get_active_users(disabled=False))
    num_organizations = len(get_organizations())
    active_namespaces = len(get_active_namespaces())
    assert num_active_users > 0
    assert num_organizations > 0
    assert active_namespaces == num_active_users + num_organizations


def test_get_namespace_users_by_usernames(initialized_db):
    # Test with existing users
    result = get_namespace_users_by_usernames(["devtable", "public"])
    assert "devtable" in result
    assert "public" in result
    assert result["devtable"] is not None
    assert result["devtable"].username == "devtable"
    assert result["public"] is not None
    assert result["public"].username == "public"

    # Test with non-existent user
    result = get_namespace_users_by_usernames(["devtable", "nonexistent_user_xyz"])
    assert result["devtable"] is not None
    assert result["nonexistent_user_xyz"] is None

    # Test with empty list
    result = get_namespace_users_by_usernames([])
    assert result == {}

    # Test with only non-existent users
    result = get_namespace_users_by_usernames(["nonexistent1", "nonexistent2"])
    assert result["nonexistent1"] is None
    assert result["nonexistent2"] is None
