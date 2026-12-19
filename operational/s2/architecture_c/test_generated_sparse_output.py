import errno
from hashlib import file_digest
import os
from pathlib import Path
import runpy

import pytest

runner = runpy.run_path(str(Path(__file__).with_name("run_fd001_v2_generated_lifecycle.py")))
sparse_output_hash = runner["sparse_output_hash"]


@pytest.mark.parametrize("layout", ["empty", "all-hole", "mixed-extents"])
def test_sparse_digest_preserves_full_logical_identity(tmp_path, layout):
    image = tmp_path / "output.raw"
    with image.open("wb") as stream:
        if layout == "mixed-extents":
            stream.write(b"header")
            stream.seek(3 * 2**20 + 17)
            stream.write(b"journal")
            stream.seek(7 * 2**20)
            stream.write(b"tail")
        if layout != "empty":
            stream.truncate(8 * 2**20 + 3)
    with image.open("rb") as stream:
        expected = file_digest(stream, "sha256").hexdigest()
    assert sparse_output_hash(image) == expected
    assert image.stat().st_size == (0 if layout == "empty" else 8 * 2**20 + 3)


def test_unsupported_extent_query_fails_closed(tmp_path, monkeypatch):
    image = tmp_path / "output.raw"
    image.write_bytes(b"fixture")
    original = os.lseek

    def seek(fd, offset, whence):
        if whence == os.SEEK_DATA:
            raise OSError(errno.EINVAL, "extent queries unsupported")
        return original(fd, offset, whence)

    monkeypatch.setattr(os, "lseek", seek)
    with pytest.raises(OSError, match="extent queries unsupported"):
        sparse_output_hash(image)
