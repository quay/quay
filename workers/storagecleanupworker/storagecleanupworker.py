import logging
import logging.config
import time
from datetime import datetime, timedelta

from app import app, storage
from data.database import UseThenDisconnect
from storage import TYPE_LOCAL_STORAGE
from util.locking import GlobalLock, LockNotAcquiredException
from util.log import logfile_path
from workers.gunicorn_worker import GunicornWorker
from workers.storagecleanupworker.models_pre_oci import pre_oci_model as model
from workers.worker import Worker

logger = logging.getLogger(__name__)

threshold = app.config.get("BLOBUPLOAD_DELETION_DATE_THRESHOLD", 60 * 48)  # 2 days
DELETION_DATE_THRESHOLD = timedelta(minutes=threshold)
BLOBUPLOAD_CLEANUP_FREQUENCY = app.config.get("BLOBUPLOAD_CLEANUP_FREQUENCY", 60 * 60)
LOCK_TTL = 60 * 20  # 20 minutes

# Sets MPU deletion date threshold to 1 day
# The TTL is explicitly chosen not to be configurable by the client: if the threshold is set too low,
# then MPUs still in progress might be deleted causing push failures.
MPU_CLEANUP_TTL = 60 * 60 * 24  # 1 day
MPU_DELETION_DATE_THRESHOLD = timedelta(seconds=MPU_CLEANUP_TTL)
# check if there are any stale MPUs every 6 hours
MPU_CLEANUP_FREQUENCY = 6 * 60 * 60

# Cleanup goes by the modification time of the log file, but the download link is only issued once
# the upload is completed. Some storage engines set the modification time when they start assembling
# the final file, which can take a while for large exports. Keep files longer than the links are
# valid for, so that a file isn't deleted while its link still works.
EXPORTED_LOGS_DELETION_GRACE_PERIOD = timedelta(hours=1)
EXPORTED_LOGS_DELETION_DATE_THRESHOLD = (
    timedelta(seconds=app.config.get("EXPORT_ACTION_LOGS_SECONDS", 60 * 60))
    + EXPORTED_LOGS_DELETION_GRACE_PERIOD
)

EXPORT_LOGS_STORAGE_PATH = app.config.get("EXPORT_ACTION_LOGS_STORAGE_PATH", "exportedactionlogs")


def _has_local_storage():
    """
    Helper function to determine if we have local storage present.
    """
    storage_config = app.config.get("DISTRIBUTED_STORAGE_CONFIG", {})
    return any(params[0] == TYPE_LOCAL_STORAGE for params in storage_config.values())


class StorageCleanupWorker(Worker):
    def __init__(self):
        super(StorageCleanupWorker, self).__init__()
        self.add_operation(self._try_cleanup_uploads, BLOBUPLOAD_CLEANUP_FREQUENCY)
        if app.config.get("FEATURE_ENABLE_STALE_MPU_CLEANUP", False):
            self.add_operation(self._try_clean_stale_multipart_uploads, MPU_CLEANUP_FREQUENCY)
        else:
            logger.debug("Cleanup of stale multipart uploads not enabled, skipping...")

        if app.config.get("FEATURE_LOG_EXPORT", False):
            EXPORTED_LOG_CLEANUP_FREQUENCY = (
                # run every minute if we have local storage present
                60
                if _has_local_storage()
                # for other types of storage engines
                else BLOBUPLOAD_CLEANUP_FREQUENCY
            )
            self.add_operation(self._try_cleanup_exported_logs, EXPORTED_LOG_CLEANUP_FREQUENCY)
        else:
            logger.debug("Logs export disabled, skipping scheduling of cleanup...")

    def _try_cleanup_uploads(self):
        """
        Performs garbage collection on the blobupload table.
        Will also perform garbage collection on the uploads folder in the S3 bucket,
        if applicable.
        """
        try:
            with GlobalLock("BLOB_CLEANUP", lock_ttl=LOCK_TTL):
                self._cleanup_uploads()
                if app.config.get("CLEAN_BLOB_UPLOAD_FOLDER", False):
                    self._try_clean_partial_uploads()
        except LockNotAcquiredException:
            logger.debug("Could not acquire global lock for blob upload cleanup worker")

    def _try_clean_partial_uploads(self):
        """
        Uploads cancelled before completion leaves the possibility of untracked blobs being
        leftover in the uploads storage folder.
        This function cleans those blobs older than DELETION_DATE_THRESHOLD
        """
        if not storage.preferred_locations:
            logger.debug("No preferred storage locations defined, aborting cleanup of stale blobs")
            return

        try:
            storage.clean_partial_uploads(storage.preferred_locations, DELETION_DATE_THRESHOLD)
        except NotImplementedError:
            logger.debug(
                'Cleaning partial uploads not applicable to storage location "%s"',
                storage.preferred_locations[0],
            )

    def _try_clean_stale_multipart_uploads(self):
        """
        Attempts to clean up stale multipart uploads on the storage side. Stale uploads can happen if
        the upload thread was terminated prematurely and MPU was not cancelled or committed properly,
        consuming storage needlessly. This function cleans all MPUs older than MPU_DELETION_DATE_THRESHOLD.
        """
        deleted = 0
        if not storage.preferred_locations:
            logger.debug(
                "No preferred storage locations defined, aborting cleanup of stale multipart uploads"
            )
            return

        logger.debug("Performing cleanup of stale multipart uploads")
        try:
            with GlobalLock("STALE_MPU_CLEANUP", lock_ttl=LOCK_TTL):
                try:
                    deleted = storage.clean_orphaned_multipart_uploads(
                        storage.preferred_locations, MPU_DELETION_DATE_THRESHOLD
                    )
                    if deleted == 0:
                        logger.debug("No stale multipart uploads found")
                except NotImplementedError:
                    logger.debug(
                        "Deletion of stale multipart uploads is not applicable to storage location %s",
                        storage.preferred_locations[0],
                    )
        except LockNotAcquiredException:
            logger.debug(
                "Could not acquire global lock for stale multipart upload cleanup, skipping..."
            )

    def _try_cleanup_exported_logs(self):
        """
        Performs cleanup of exported logs on the designated path.
        """
        if not storage.preferred_locations:
            logger.debug(
                "No preferred storage locations defined, aborting cleanup of exported logs"
            )
            return

        # Without a directory, the cleanup would go through the whole registry storage.
        if not (EXPORT_LOGS_STORAGE_PATH or "").strip("/. "):
            logger.error("EXPORT_ACTION_LOGS_STORAGE_PATH is empty, skipping exported logs cleanup")
            return

        logger.debug("Performing cleanup of stale exported logs")

        try:
            with GlobalLock("EXPORT_LOG_CLEANUP", lock_ttl=LOCK_TTL):
                try:
                    storage.clean_exported_action_logs(
                        storage.preferred_locations,
                        EXPORTED_LOGS_DELETION_DATE_THRESHOLD,
                        EXPORT_LOGS_STORAGE_PATH,
                    )
                except NotImplementedError:
                    logger.debug(
                        "Deletion of stale exported logs is not applicable to storage location %s",
                        storage.preferred_locations[0],
                    )
        except LockNotAcquiredException:
            logger.debug(
                "Could not acquire global lock for stale exported log cleanup, skipping..."
            )

    def _cleanup_uploads(self):
        """
        Performs cleanup on the blobupload table.
        """
        logger.debug("Performing blob upload cleanup")

        while True:
            # Find all blob uploads older than the threshold (typically a week) and delete them.
            with UseThenDisconnect(app.config):
                stale_upload = model.get_stale_blob_upload(DELETION_DATE_THRESHOLD)
                if stale_upload is None:
                    logger.debug("No additional stale blob uploads found")
                    return

            # Remove the stale upload from storage.
            logger.debug("Removing stale blob upload %s", stale_upload.uuid)
            assert stale_upload.created <= (datetime.utcnow() - DELETION_DATE_THRESHOLD)

            try:
                storage.cancel_chunked_upload(
                    [stale_upload.location_name], stale_upload.uuid, stale_upload.storage_metadata
                )
            except Exception as ex:
                logger.debug(
                    "Got error when trying to cancel chunked upload %s: %s",
                    stale_upload.uuid,
                    str(ex),
                )

            # Delete the stale upload's row.
            with UseThenDisconnect(app.config):
                model.delete_blob_upload(stale_upload)

            logger.debug("Removed stale blob upload %s", stale_upload.uuid)


def create_gunicorn_worker():
    """
    follows the gunicorn application factory pattern, enabling
    a quay worker to run as a gunicorn worker thread.

    this is useful when utilizing gunicorn's hot reload in local dev.

    utilizing this method will enforce a 1:1 quay worker to gunicorn worker ratio.
    """
    worker = GunicornWorker(__name__, app, StorageCleanupWorker(), True)
    return worker


if __name__ == "__main__":
    if app.config.get("ACCOUNT_RECOVERY_MODE", False):
        logger.debug("Quay running in account recovery mode")
        while True:
            time.sleep(100000)

    logging.config.fileConfig(logfile_path(debug=False), disable_existing_loggers=False)
    GlobalLock.configure(app.config)
    worker = StorageCleanupWorker()
    worker.start()
