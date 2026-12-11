#!/usr/bin/env python3
"""Short-lived TASKSTATS listener. It cannot run commands or collect arbitrary PIDs."""

import hashlib
import json
import os
from pathlib import Path
import re
import select
import socket
import stat
import struct
import sys
import time

HEADER = struct.Struct("=IHHII")
GENL = struct.Struct("=BBH")
ATTR = struct.Struct("=HH")
CAP = 1 << 12  # CAP_NET_ADMIN
MAX_PACKET = 1024 * 1024
DRAIN_SECONDS = 1.0


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def lines(raw):
    return dict(line.split(":", 1) for line in raw.splitlines() if ":" in line)


def namespaces():
    return {name: os.readlink(f"/proc/self/ns/{name}") for name in ("user", "pid", "pid_for_children", "net", "cgroup")}


def send(peer, **record):
    raw = json.dumps(record, sort_keys=True, separators=(",", ":")).encode()
    require(len(raw) < 65536 and peer.send(raw) == len(raw), "short control send")


def message(peer):
    raw, _, flags, _ = peer.recvmsg(65536)
    require(raw and not flags & (socket.MSG_TRUNC | socket.MSG_CTRUNC), "control peer lost or truncated")
    value = json.loads(raw)
    require(type(value) is dict, "malformed control record")
    return value


def attr(kind, value):
    size = ATTR.size + len(value)
    return ATTR.pack(size, kind) + value + bytes((-size) % 4)


def attrs(data):
    offset = 0
    while offset < len(data):
        require(len(data) - offset >= ATTR.size, "short netlink attribute")
        size, kind = ATTR.unpack_from(data, offset)
        require(ATTR.size <= size <= len(data) - offset, "invalid attribute extent")
        yield kind & 0x3fff, data[offset+ATTR.size:offset+size], data[offset:offset+size]
        offset += (size + 3) & ~3
    require(offset <= len(data) + 3, "invalid attribute alignment")


def unique(data):
    items = list(attrs(data))
    result = {kind: value for kind, value, _ in items}
    require(len(result) == len(items), "duplicate netlink attribute")
    return result


class Listener:
    def __init__(self, peer, deadline, abi, coordinator, fixture):
        self.peer = peer
        self.end = deadline
        self.abi = abi
        self.coordinator = coordinator
        self.fixture = fixture
        self.family = None
        self.case = None
        self.ids = ()
        self.pending = []
        self.last = None
        self.mask = Path("/sys/devices/system/cpu/online").read_text().strip()
        require(re.fullmatch(r"[0-9,-]{1,2048}", self.mask), "unsupported online CPU mask")
        self.nl = socket.socket(socket.AF_NETLINK, socket.SOCK_RAW | socket.SOCK_CLOEXEC, 16)  # NETLINK_GENERIC
        self.nl.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, MAX_PACKET)
        self.nl.bind((0, 0))
        self.port = self.nl.getsockname()[0]
        self.inode = os.fstat(self.nl.fileno()).st_ino

    def audit_queue(self, phase, *, gone=False):
        rows = [line.split() for line in Path("/proc/self/net/netlink").read_text().splitlines()]
        require(rows and {"Eth", "Pid", "Drops", "Inode"} <= set(rows[0]), "unsupported kernel netlink accounting table")
        matched = [item for row in rows[1:] if
                   (item := dict(zip(rows[0], row))).get("Inode") == str(self.inode)]
        if gone:
            require(not matched, "TASKSTATS socket still appears after close")
            send(self.peer, event="socket_removed", phase=phase, inode=self.inode)
            return
        require(len(matched) == 1, "kernel accounting lacks exact TASKSTATS socket")
        row, = matched
        require(row["Eth"] == "16" and int(row["Pid"]) == self.port and int(row["Drops"]) == 0,
                "TASKSTATS socket identity changed or kernel reported drops")
        send(self.peer, event="netlink_queue", phase=phase, counters=row)

    def remaining(self):
        delay = self.end - time.monotonic()
        require(delay > 0, "collector whole-probe deadline")
        return delay

    def request(self, typ, command, version, seq, kind, value):
        body = GENL.pack(command, version, 0) + attr(kind, value)
        raw = HEADER.pack(HEADER.size + len(body), typ, 5, seq, self.port) + body  # REQUEST | ACK
        self.nl.sendto(raw, (0, 0))
        send(self.peer, event="netlink_request", sequence=seq, raw_hex=raw.hex())

    def packets(self):
        raw, _, flags, address = self.nl.recvmsg(MAX_PACKET)
        require(address[0] == 0 and not flags & (socket.MSG_TRUNC | socket.MSG_CTRUNC),
                "foreign or truncated kernel datagram")
        offset = 0
        while offset < len(raw):
            require(len(raw) - offset >= HEADER.size, "truncated netlink header")
            size, kind, flags, seq, port = HEADER.unpack_from(raw, offset)
            require(HEADER.size <= size <= len(raw) - offset, "invalid netlink extent")
            item = raw[offset:offset+size]
            require(kind != 4 and not flags & 0x10, "netlink overrun or interrupted delivery")
            yield kind, seq, port, item
            offset += (size + 3) & ~3

    def wait_ack(self, seq, request_type, *, discovery=False):
        ack = False
        reply = None
        while not ack or (discovery and reply is None):
            readable, _, _ = select.select([self.nl], [], [], min(5, self.remaining()))
            require(readable, f"netlink request {seq} timed out")
            for kind, sequence, port, raw in self.packets():
                payload = raw[HEADER.size:]
                if sequence == seq and port in (0, self.port) and kind == 2:
                    require(not ack and len(payload) >= 4 + HEADER.size, "duplicate or incomplete ACK")
                    error = struct.unpack_from("=i", payload)[0]
                    _, inner_type, _, inner_seq, inner_port = HEADER.unpack_from(payload, 4)
                    require((inner_type, inner_seq, inner_port) == (request_type, seq, self.port),
                            "ACK does not bind the exact request")
                    send(self.peer, event="netlink_ack", sequence=seq, errno=-error, raw_hex=raw.hex())
                    if error:
                        raise OSError(-error, f"TASKSTATS sequence {seq}: {os.strerror(-error)}")
                    ack = True
                elif discovery and kind == 16 and sequence == seq:
                    require(reply is None and len(payload) >= GENL.size and payload[0] == 1,
                            "bad generic-netlink family discovery reply")
                    values = unique(payload[GENL.size:])
                    require(values.get(2) == b"TASKSTATS\0" and len(values.get(1, b"")) == 2,
                            "different generic-netlink family")
                    reply = struct.unpack("=H", values[1])[0]
                    send(self.peer, event="family_reply", sequence=seq, family=reply, raw_hex=raw.hex())
                else:
                    # Exit multicast can arrive during an ACK. Ordinary events use
                    # their own sequence stream, even if a numeric sequence collides.
                    self.exit_event(kind, sequence, port, raw)
        return reply

    def exit_event(self, kind, seq, port, raw):
        require(kind == self.family and len(raw) >= HEADER.size + GENL.size,
                "unexpected asynchronous netlink message")
        require(raw[HEADER.size] == 2, "unexpected TASKSTATS command")  # TASKSTATS_CMD_NEW
        if not self.ids:
            return
        for aggregate, payload, wire in attrs(raw[HEADER.size+GENL.size:]):
            if aggregate not in (4, 5):
                continue
            values = unique(payload)
            id_type = 1 if aggregate == 4 else 2
            require(len(values.get(id_type, b"")) == 4 and 3 in values, "incomplete TASKSTATS aggregate")
            ident = struct.unpack("=I", values[id_type])[0]
            stats = values[3]
            record = {"event": "exit", "case": self.case, "id": ident,
                      "kind": "pid" if aggregate == 4 else "tgid",
                      "sequence": seq, "port": port, "family": kind, "received_ns": time.monotonic_ns(),
                      "header_hex": raw[:HEADER.size+GENL.size].hex(), "attribute_hex": wire.hex()}
            if ident in self.ids and (aggregate == 4 or ident == self.ids[0]):
                send(self.peer, **record)
            elif aggregate == 4 and len(self.ids) == 1 and len(stats) >= self.abi["ac_tgid"] + 4:
                # The worker may exit before the second identity can be submitted.
                # Buffer only candidate events belonging to the nominated group.
                if struct.unpack_from("=I", stats, self.abi["ac_tgid"])[0] == self.ids[0]:
                    require(len(self.pending) < 4, "ambiguous early thread events")
                    self.pending.append(record)

    def serve(self):
        self.request(16, 3, 1, 1, 2, b"TASKSTATS\0")  # CTRL_CMD_GETFAMILY
        self.family = self.wait_ack(1, 16, discovery=True)
        self.request(self.family, 1, 1, 2, 3, self.mask.encode() + b"\0")
        self.wait_ack(2, self.family)
        self.audit_queue("registered")
        send(self.peer, event="registered", online_mask=self.mask, family=self.family,
             receive_buffer_bytes=self.nl.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF), loss=0)
        while True:
            delay = self.remaining()
            if self.last is not None:
                delay = min(delay, max(0, self.last - time.monotonic()))
            readable, _, _ = select.select([self.nl, self.peer], [], [], delay)
            if self.nl in readable:
                for packet in self.packets():
                    self.exit_event(*packet)
            if self.peer in readable:
                control = message(self.peer)
                operation = control.get("operation")
                if operation == "track":
                    require(set(control) == {"operation", "case", "ids"} and self.last is None,
                            "invalid track command")
                    ids = tuple(control["ids"])
                    case = control["case"]
                    require(case in ("normal", "leader-first") and len(ids) in (1, 2)
                            and len(set(ids)) == len(ids)
                            and all(type(pid) is int and 1 < pid < 2**31 for pid in ids)
                            and (self.case, self.ids) in ((None, ()), (case, ids[:1])),
                            "invalid or overlapping identity")
                    for pid in ids:
                        live = Path(f"/proc/{pid}")
                        status = lines((live/"status").read_text())
                        info = (live/"exe").stat()
                        require(int(status["Tgid"]) == ids[0] and int(status["PPid"]) == self.coordinator
                                and int(status["Uid"].split()[0]) == os.getuid()
                                and {"device": info.st_dev, "inode": info.st_ino} == self.fixture,
                                "nominated PID is not the coordinator's exact fixture")
                    self.case, self.ids = case, ids
                    if len(ids) == 2:
                        for item in self.pending:
                            if item["id"] == ids[1]:
                                send(self.peer, **item)
                        self.pending.clear()
                    send(self.peer, event="tracked", case=case, ids=ids)
                elif operation == "drain":
                    require(set(control) == {"operation"} and len(self.ids) == 2 and self.last is None,
                            "unexpected drain")
                    self.last = time.monotonic() + DRAIN_SECONDS
                elif operation == "stop":
                    require(set(control) == {"operation"} and self.last is None and not self.ids,
                            "stop before finalized case")
                    break
                else:
                    raise RuntimeError("unexpected control operation")
            if self.last is not None and time.monotonic() >= self.last:
                require(Path("/sys/devices/system/cpu/online").read_text().strip() == self.mask,
                        "online CPU mask changed during observation")
                self.audit_queue(self.case + "-drained")
                send(self.peer, event="drained", case=self.case, online_mask=self.mask, loss=0)
                self.case, self.ids, self.last = None, (), None
        self.request(self.family, 1, 1, 3, 4, self.mask.encode() + b"\0")
        self.wait_ack(3, self.family)
        self.audit_queue("deregistered")
        self.nl.close()
        self.audit_queue("closed", gone=True)
        send(self.peer, event="closed", loss=0)


def main():
    require(len(sys.argv) == 2 and sys.flags.isolated and sys.flags.no_site,
            "invoke with pinned Python -I -S and one private rendezvous socket")
    path = Path(sys.argv[1])
    require(path.is_absolute() and path.name == "collector.sock" and path.parent.resolve() == path.parent,
            "wrong rendezvous path")
    directory, rendezvous = path.parent.stat(), path.lstat()
    uid = os.geteuid()
    require(uid != 0 and uid == os.getuid() == directory.st_uid == rendezvous.st_uid
            and stat.S_IMODE(directory.st_mode) == 0o700 and stat.S_ISSOCK(rendezvous.st_mode),
            "collector requires same ordinary UID and private socket")
    raw = Path("/proc/self/status").read_text()
    status = lines(raw)
    for field in ("CapEff", "CapPrm", "CapBnd"):
        require(int(status[field], 16) == CAP, f"collector {field} must be exactly CAP_NET_ADMIN")
    for field in ("CapInh", "CapAmb"):
        require(int(status[field], 16) & ~CAP == 0, f"foreign {field}")
    require(status["NoNewPrivs"].strip() == "1", "collector must have no_new_privs")
    with socket.socket(socket.AF_UNIX, socket.SOCK_SEQPACKET) as peer:
        peer.settimeout(5)
        peer.connect(str(path))
        coordinator, other_uid, _ = struct.unpack("=3i", peer.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))
        require(other_uid == uid, "wrong coordinator UID")
        hello = message(peer)
        require(set(hello) == {"deadline", "namespaces", "boot_id", "abi", "coordinator", "fixture"}
                and hello["coordinator"] == coordinator and namespaces() == hello["namespaces"]
                and Path("/proc/sys/kernel/random/boot_id").read_text().strip() == hello["boot_id"],
                "wrong host namespaces, boot or coordinator")
        deadline = hello["deadline"]
        require(type(deadline) in (int, float) and 0 < deadline - time.monotonic() <= 120, "invalid deadline")
        send(peer, event="collector_identity", pid=os.getpid(), status=raw,
             namespaces=namespaces(), boot_id=hello["boot_id"],
             uid_map=Path("/proc/self/uid_map").read_text(), argv=sys.argv,
             python_sha256=hashlib.sha256(Path("/proc/self/exe").read_bytes()).hexdigest(),
             script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        observer = None
        try:
            observer = Listener(peer, deadline, hello["abi"], coordinator, hello["fixture"])
            observer.serve()
        except BaseException as exc:
            if observer is not None:
                observer.nl.close()  # releases the listener, even if orderly deregistration is impossible
            send(peer, event="collector_failed", error=repr(exc), closed=True)
            raise


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        sys.exit(f"collector HOLD: {exc}")
