from test.fixtures import *  # isort: skip

import hashlib
import os
import tarfile
from contextlib import closing
from io import BytesIO

import pytest

from data.registry_model.blobuploader import (
    BlobDigestMismatchException,
    BlobTooLargeException,
    BlobUploadException,
    BlobUploadSettings,
    create_blob_upload,
    retrieve_blob_upload_manager,
    upload_blob,
)
from data.registry_model.registry_oci_model import OCIModel
from digest.digest_tools import content_path, sha256_digest
from storage.distributedstorage import DistributedStorage
from storage.fakestorage import FakeStorage
from storage.local import LocalStorage


@pytest.fixture()
def registry_model(initialized_db):
    return OCIModel()


@pytest.mark.parametrize(
    "chunk_count",
    [
        0,
        1,
        2,
        10,
    ],
)
@pytest.mark.parametrize(
    "subchunk",
    [
        True,
        False,
    ],
)
def test_basic_upload_blob(chunk_count, subchunk, registry_model):
    repository_ref = registry_model.lookup_repository("devtable", "complex")
    storage = DistributedStorage({"local_us": FakeStorage(None)}, ["local_us"])
    settings = BlobUploadSettings("2M", 3600)
    app_config = {"TESTING": True}

    data = b""
    with upload_blob(repository_ref, storage, settings) as manager:
        assert manager
        assert manager.blob_upload_id

        for index in range(0, chunk_count):
            chunk_data = os.urandom(100)
            data += chunk_data

            if subchunk:
                manager.upload_chunk(app_config, BytesIO(chunk_data))
                manager.upload_chunk(app_config, BytesIO(chunk_data), (index * 100) + 50)
            else:
                manager.upload_chunk(app_config, BytesIO(chunk_data))

        blob = manager.commit_to_blob(app_config)

    # Check the blob.
    assert blob.compressed_size == len(data)
    assert blob.digest == "sha256:" + hashlib.sha256(data).hexdigest()

    # Ensure the blob exists in storage and has the expected data.
    assert storage.get_content(["local_us"], blob.storage_path) == data


def test_cancel_upload(registry_model):
    repository_ref = registry_model.lookup_repository("devtable", "complex")
    storage = DistributedStorage({"local_us": FakeStorage(None)}, ["local_us"])
    settings = BlobUploadSettings("2M", 3600)
    app_config = {"TESTING": True}

    blob_upload_id = None
    with upload_blob(repository_ref, storage, settings) as manager:
        blob_upload_id = manager.blob_upload_id
        assert registry_model.lookup_blob_upload(repository_ref, blob_upload_id) is not None

        manager.upload_chunk(app_config, BytesIO(b"hello world"))

    # Since the blob was not comitted, the upload should be deleted.
    assert blob_upload_id
    assert registry_model.lookup_blob_upload(repository_ref, blob_upload_id) is None


def test_too_large(registry_model):
    repository_ref = registry_model.lookup_repository("devtable", "complex")
    storage = DistributedStorage({"local_us": FakeStorage(None)}, ["local_us"])
    settings = BlobUploadSettings("1K", 3600)
    app_config = {"TESTING": True}

    with upload_blob(repository_ref, storage, settings) as manager:
        with pytest.raises(BlobTooLargeException):
            manager.upload_chunk(app_config, BytesIO(os.urandom(1024 * 1024 * 2)))


def test_extra_blob_stream_handlers(registry_model):
    handler1_result = []
    handler2_result = []

    def handler1(bytes_data):
        handler1_result.append(bytes_data)

    def handler2(bytes_data):
        handler2_result.append(bytes_data)

    repository_ref = registry_model.lookup_repository("devtable", "complex")
    storage = DistributedStorage({"local_us": FakeStorage(None)}, ["local_us"])
    settings = BlobUploadSettings("1K", 3600)
    app_config = {"TESTING": True}

    with upload_blob(
        repository_ref, storage, settings, extra_blob_stream_handlers=[handler1, handler2]
    ) as manager:
        manager.upload_chunk(app_config, BytesIO(b"hello "))
        manager.upload_chunk(app_config, BytesIO(b"world"))

    assert b"".join(handler1_result) == b"hello world"
    assert b"".join(handler2_result) == b"hello world"


def valid_tar_gz(contents):
    assert isinstance(contents, bytes)
    with closing(BytesIO()) as layer_data:
        with closing(tarfile.open(fileobj=layer_data, mode="w|gz")) as tar_file:
            tar_file_info = tarfile.TarInfo(name="somefile")
            tar_file_info.type = tarfile.REGTYPE
            tar_file_info.size = len(contents)
            tar_file_info.mtime = 1
            tar_file.addfile(tar_file_info, BytesIO(contents))

        layer_bytes = layer_data.getvalue()
    return layer_bytes


def test_uncompressed_size(registry_model):
    repository_ref = registry_model.lookup_repository("devtable", "complex")
    storage = DistributedStorage({"local_us": FakeStorage(None)}, ["local_us"])
    settings = BlobUploadSettings("1K", 3600)
    app_config = {"TESTING": True}

    with upload_blob(repository_ref, storage, settings) as manager:
        manager.upload_chunk(app_config, BytesIO(valid_tar_gz(b"hello world")))

        blob = manager.commit_to_blob(app_config)

    assert blob.compressed_size is not None
    assert blob.uncompressed_size is not None


class _DisconnectingStream(object):
    """
    Returns the given data and then fails, like a client disconnecting mid-chunk.
    """

    def __init__(self, data):
        self._data = BytesIO(data)

    def read(self, size=-1):
        data = self._data.read(size)
        if not data:
            raise IOError("client disconnected")
        return data


@pytest.mark.parametrize("partial_data", [b"D", b"DEFGH"])
@pytest.mark.parametrize("retry_offset", [0, 3])
def test_retry_after_partial_chunk_on_local_storage(
    partial_data, retry_offset, registry_model, tmpdir
):
    """
    Verifies that data left over by a failed chunk doesn't end up in the blob. The digest check
    can't catch this, as it's calculated from the incoming stream and not from the stored file.
    """
    repository_ref = registry_model.lookup_repository("devtable", "complex")
    storage = DistributedStorage({"local_us": LocalStorage(None, str(tmpdir))}, ["local_us"])
    settings = BlobUploadSettings("2M", 3600)
    app_config = {"TESTING": True}

    manager = create_blob_upload(repository_ref, storage, settings)
    upload_id = manager.blob_upload_id
    manager.upload_chunk(app_config, BytesIO(b"ABC"), 0, 3)

    # Each request loads the upload from the database again.
    manager = retrieve_blob_upload_manager(repository_ref, upload_id, storage, settings)
    with pytest.raises(BlobUploadException):
        manager.upload_chunk(app_config, _DisconnectingStream(partial_data), 3, 10)

    manager = retrieve_blob_upload_manager(repository_ref, upload_id, storage, settings)
    manager.upload_chunk(app_config, BytesIO(b"DEF"), retry_offset, 3)

    # The final PUT usually has no body and no Content-Range.
    manager = retrieve_blob_upload_manager(repository_ref, upload_id, storage, settings)
    manager.upload_chunk(app_config, BytesIO(b""))

    digest = sha256_digest(b"ABCDEF")
    assert manager.commit_to_blob(app_config, digest) is not None
    assert storage.get_content(["local_us"], content_path(digest)) == b"ABCDEF"
