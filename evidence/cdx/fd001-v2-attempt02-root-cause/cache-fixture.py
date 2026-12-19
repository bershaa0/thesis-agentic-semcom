import ctypes
from hashlib import file_digest
import json
import mmap
import os
from pathlib import Path
import runpy
import tempfile

runner = runpy.run_path("operational/s2/architecture_c/run_fd001_v2_generated_lifecycle.py")
libc = ctypes.CDLL(None, use_errno=True)
pagesize = os.sysconf("SC_PAGE_SIZE")
length = 256 * 2**20

def resident(mapping):
    vector = (ctypes.c_ubyte * (length // pagesize))()
    address = ctypes.addressof(ctypes.c_ubyte.from_buffer(mapping))
    if libc.mincore(ctypes.c_void_p(address), ctypes.c_size_t(length), vector):
        raise OSError(ctypes.get_errno(), "mincore")
    return sum(bool(x & 1) for x in vector) * pagesize

with tempfile.TemporaryDirectory(dir="/workspace/work/attempt02-forensics") as dirt:
    path = Path(dirt) / "output.raw"
    with path.open("w+b", buffering=0) as stream:
        stream.write(b"generated fixture")
        stream.truncate(length)
        os.fsync(stream.fileno())
        os.posix_fadvise(stream.fileno(), 0, length, os.POSIX_FADV_DONTNEED)
        with mmap.mmap(stream.fileno(), length, access=mmap.ACCESS_COPY) as mapping:
            before = resident(mapping)
            stream.seek(0)
            buffered = file_digest(stream, "sha256").hexdigest()
            buffered_after = resident(mapping)
            os.posix_fadvise(stream.fileno(), 0, length, os.POSIX_FADV_DONTNEED)
            sparse_before = resident(mapping)
            sparse = runner["sparse_output_hash"](path)
            sparse_after = resident(mapping)
        assert buffered == sparse
        print(json.dumps(dict(scope="local generated sparse fixture, mincore residency only",
                              fixture_bytes=length, fixture_allocated=path.stat().st_blocks * 512,
                              buffered_before=before, buffered_after=buffered_after,
                              sparse_before=sparse_before, sparse_after=sparse_after,
                              sha256=sparse),indent=2))
