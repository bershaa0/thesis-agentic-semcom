"""Generated detached-output counters and receipt checks. No guest or stage dispatch."""

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
import sys

import pytest

from thesis_lab import s2_trusted as trusted

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import s2_trusted_controller as host

BLOCK = 4096
CAPACITY = 32 * 2**30
BLOCKS = CAPACITY // BLOCK
MIN_FREE_BLOCKS = (BLOCKS + 4) // 5


@pytest.fixture
def media(tmp_path):
    path = tmp_path / "generated-counter-probe.raw"
    with path.open("xb") as stream:
        stream.write(b"x")
        stream.truncate(CAPACITY)
    return dict(output=str(path), output_bytes=CAPACITY)


def counters(free, reserved):
    return (f"Filesystem state: clean\nFilesystem volume name: S1_OUTPUT\n"
            f"Filesystem features: has_journal\nBlock size: {BLOCK}\n"
            f"Block count: {BLOCKS-1}\nFree blocks: {free}\n{reserved}").encode()


@pytest.mark.parametrize(("free", "reserved", "accepted"), [
    (MIN_FREE_BLOCKS, "Reserved block count: 0", True),
    (MIN_FREE_BLOCKS-1, "Reserved block count: 0", False),
    (MIN_FREE_BLOCKS, "Reserved block count: 1", False),
    (MIN_FREE_BLOCKS+1, "Reserved block count: 1", True),
    (MIN_FREE_BLOCKS+1, "", False),
    (MIN_FREE_BLOCKS+1, "Reserved block count: 0\nReserved block count: 0", False),
    (MIN_FREE_BLOCKS+1, "Reserved block count: -1", False),
])
def test_v2_usable_reserve(media, free, reserved, accepted):
    tools = SimpleNamespace(call=Mock(return_value=counters(free, reserved)))
    if accepted:
        disk = host.detached_disk(media, tools, require_v2_reserve=True)
        assert disk["usable_free_bytes"] == MIN_FREE_BLOCKS * BLOCK
        assert disk["free_bytes"] == free * BLOCK
    else:
        with pytest.raises(ValueError, match="V2 output-disk"):
            host.detached_disk(media, tools, require_v2_reserve=True)
    assert tools.call.call_count == 1


def test_historical_counter_contract_preserved(media):
    disk = host.detached_disk(media, SimpleNamespace(call=lambda *args: counters(1, "")))
    assert disk["free_bytes"] == BLOCK
    assert "usable_free_bytes" not in disk and "reserved_bytes" not in disk


def test_v2_harvest_rejects_before_output_download(media, tmp_path, monkeypatch):
    # Use an invented dispatch label and stub shutdown/cleanup. No ledger or VM.
    monkeypatch.setattr(host, "PROTECTED_STAGES", {"fixture": None})
    monkeypatch.setattr(host, "INVENTORIES", {"fixture": ("artifact",)})
    monkeypatch.setattr(host.media, "verify_shutdown", Mock())
    restore = Mock()
    monkeypatch.setattr(host.media, "restore_media", restore)
    downloads = Mock(side_effect=AssertionError("output downloaded before reserve check"))
    monkeypatch.setattr(host, "read_outputs", downloads)
    consumed = SimpleNamespace(scope="fixture", request=SimpleNamespace(
        stage="fixture", mode=trusted.EMPIRICAL_PROTECTED))
    ledger = SimpleNamespace(require_live=Mock())
    tools = SimpleNamespace(call=lambda *args: counters(MIN_FREE_BLOCKS-1, "Reserved block count: 0"))
    with pytest.raises(ValueError, match="insufficient V2 output-disk reserve"):
        host.harvest(ledger, consumed, media, tmp_path, tools, None, {})
    restore.assert_called_once()
    downloads.assert_not_called()


@pytest.mark.parametrize("disk", [
    {},
    {"reserved_bytes": 0, "usable_free_bytes": True},
    {"reserved_bytes": 1, "usable_free_bytes": MIN_FREE_BLOCKS*BLOCK},
    {"reserved_bytes": 0, "usable_free_bytes": 1, "free_bytes": 1},
])
def test_v2_receipt_rejects_missing_or_inconsistent_reserve(disk, monkeypatch):
    fields = {"logical_bytes": CAPACITY, "capacity_bytes": CAPACITY-BLOCK,
              "free_bytes": MIN_FREE_BLOCKS*BLOCK, **disk}
    monkeypatch.setattr(trusted, "check_physical", Mock())
    accept_worker = Mock()
    monkeypatch.setattr(trusted, "check_worker", accept_worker)
    consumed = SimpleNamespace(request=SimpleNamespace(
        mode=trusted.EMPIRICAL_PROTECTED, scope="fixture"))
    with pytest.raises(ValueError, match="V2 output-disk reserve"):
        trusted.telemetry_index(consumed, "fixture", {}, {}, 0, {"disk": fields}, b"")
    accept_worker.assert_not_called()
