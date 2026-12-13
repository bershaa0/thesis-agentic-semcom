"""Private host only. Extract once, or propose a registry from completed custody."""
import argparse
from hashlib import sha256
from io import BytesIO
import os
from pathlib import Path
import stat
from time import time_ns
from uuid import uuid4

import s2_trusted_controller as controller
from thesis_lab.data import _parse_cmapss, failure_cycles
from thesis_lab.s1_scope import canonical, encode_rows, identity, parse, sha, validate_rows
from thesis_lab.s1_trusted import sync_directory, write_private
from thesis_lab.s2_predictor import MODELS
from thesis_lab.s2_protected import (HISTORICAL_FOLDS, HISTORICAL_RUNTIME, HISTORICAL_SOURCE,
                                     TUNE_PROJECTION, admit_historical_projections, admit_fold)
from thesis_lab.s2_scope import (EMPIRICAL_PROTECTED, EMPIRICAL_STUDY, PROTECTED_STAGES, CONFIRMATION_HASH,
                                 EmpiricalRequest, ProtectedPlan, artifact_index, certificate, empirical_header,
                                 private_bytes, protected_payload, roster_digest)
from thesis_lab.s2_trusted import (CONTROL, EMPIRICAL_CONTROL, ROOTS, Registry, StageLedger, custody_permission,
                                   custody_receipt, historical_admission, historical_closure, namespace)

HISTORY = Path("/home/iot/thesis-s1-c-empirical")


def role_plans(history, role):
    plans = []
    for fold, ((_, manifest), pins) in enumerate(zip(history, HISTORICAL_FOLDS, strict=True)):
        partition = [manifest[k] for k in ("predictor", "tune", "shift", "test")]
        ids = tuple(sorted(manifest[role]))
        if (manifest["fold"] != fold or list(map(len, partition)) != [40, 20, 20, 20]
                or set().union(*partition) != set(range(1, 101))
                or identity((manifest["shift_plan"], manifest["test"])) != pins[4]):
            raise PermissionError("wrong historical role partition")
        assignment = tuple(i % 2 for i in range(20)) if role == "shift" else ()
        plans.append(ProtectedPlan(fold, role, ids, pins[4], pins[0], assignment, 1280 if assignment else 640))
    return plans


def extract_stream(stream, expected, plans):
    """Single read of ordered train bytes. Only retain authorized trajectories."""
    digest = sha256()
    wanted = {e for plan in plans for e in plan.role_engines}
    selected = {}
    engine = 0
    block = BytesIO()

    def finish():
        block.seek(0)
        frame = _parse_cmapss(block)
        if not frame["unit"].eq(engine).all():
            raise ValueError("invalid trajectory")
        if engine in wanted:
            selected[engine] = frame

    for line in stream:
        digest.update(line)
        parts = line.split()
        if not parts:
            continue
        key = int(parts[0])
        if key != engine:
            if key != engine + 1:
                raise ValueError("invalid source order")
            if engine:
                finish()
            engine, block = key, BytesIO()
        block.write(line)
    if engine != 100 or digest.hexdigest() != expected:
        raise PermissionError("source authentication failed")
    finish()
    if set(selected) != wanted:
        raise PermissionError("missing trajectory")
    import pandas as pd
    packages = []
    for plan in plans:
        frame = pd.concat([selected[e] for e in plan.role_engines], ignore_index=True)
        rows = encode_rows(frame)
        ends = canonical(sorted(failure_cycles(frame).to_dict().items()))
        validate_rows(rows, ends, plan.role_engines)
        packages.append((rows, ends))
    return packages


def read_source(source, plans):
    path = Path(source["path"])
    if path.resolve() != path:
        raise PermissionError("aliased source")
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_mode & 0o222:
            raise PermissionError("immutable regular source required")
        result = extract_stream(stream, source["sha256"], plans)
        if not os.path.samestat(info, path.lstat()) or info.st_ctime_ns != os.fstat(stream.fileno()).st_ctime_ns:
            raise PermissionError("changed source")
        return result


def historical_files(settings):
    _, pred, tune = historical_closure()
    projections = []
    for p, t in zip(pred.requests, tune.requests, strict=True):
        folder = ROOTS[p.stage]/f"fold{p.fold}"
        sealed = folder/"sealed"
        pred_seal = parse(private_bytes(sealed/"sealed.json"))
        files = {name: private_bytes(sealed/name) for name in MODELS}
        if (identity(pred_seal) != t.upstream_manifest or pred_seal["scope"] != p.scope
                or any(pred_seal["artifacts"][k] != v for k, v in artifact_index(files).items())):
            raise PermissionError("wrong sealed PRED models")
        files.update({"pred-request.json": canonical(p), "pred-plan.json": private_bytes(folder/"plan.json")})
        sealed = ROOTS[t.stage]/f"fold{t.fold}"/"sealed"
        files.update({name: private_bytes(sealed/name) for name in TUNE_PROJECTION})
        if parse(files["sealed.json"])["scope"] != t.scope:
            raise PermissionError("foreign TUNE seal")
        projections.append(files)
    admit_historical_projections(private_bytes(CONTROL/"scientific-freeze-acceptance.json"), projections, settings)
    return projections


def publish(folder, name, raw):
    # Exclusive publication on the same filesystem under the common control lock.
    temp = folder/("."+name+".pending")
    write_private(temp, raw, mode=0o600)
    os.link(temp, folder/name, follow_symlinks=False)
    temp.unlink()
    sync_directory(folder)


def consume_custody(control, stage, approval, prerequisite, operation):
    role = PROTECTED_STAGES[stage][0]
    if any(os.path.lexists(control/(role+suffix)) for suffix in (".complete", ".failed", ".sqlite", ".claims")):
        raise PermissionError("prior stage evidence blocks extraction")
    claim = dict(stage=stage, approval=identity(approval), prerequisite=prerequisite, started_ns=time_ns())
    # O_EXCL is the burn. Even a torn write or killed process permanently blocks retry.
    write_private(control/(role+".custody"), canonical(claim), mode=0o600)
    sync_directory(control)
    try:
        entries = operation()
        if len(entries) != 5:
            raise PermissionError("incomplete extraction")
        publish(control, role+".complete", canonical(dict(claim=identity(claim), entries=entries, completed_ns=time_ns())))
    except BaseException:
        publish(control, role+".failed", canonical(dict(claim=identity(claim), stopped_ns=time_ns())))
        raise


def extract(control, stage, root, settings, policy, approval, resources):
    role = PROTECTED_STAGES[stage][0]
    if sha(private_bytes(HISTORY/"custody/DECISION_B_RESULT.json")) != policy["source"]["decision_b"]:
        raise PermissionError("changed historical source certification")
    history = historical_admission(HISTORY, HISTORY/"custody/a1b-confirmed",
                                   CONTROL/"accepted-s1-terminal.json", settings.inherited)
    plans = role_plans(history, role)
    projections = historical_files(settings)
    packages = read_source(policy["source"], plans)
    entries = []
    for plan, files, (rows, ends) in zip(plans, projections, packages, strict=True):
        folder = root/f"fold{plan.fold}"
        controller.media._private_directory(folder)
        if any(folder.iterdir()):
            raise PermissionError("nonempty private preparation")
        payload = {"rows.csv": rows, "endpoints.json": ends}
        for name, members in (("package", payload), ("upstream", files)):
            (folder/name).mkdir(mode=0o700)
            for item, raw in members.items():
                publish(folder/name, item, raw)
        cert = certificate(plan, rows, ends, policy["source"]["sha256"], identity(policy["source"]),
                           policy["extraction_code"], identity(approval))
        spec = dict(schema=controller.SCHEMA, study=EMPIRICAL_STUDY, mode=EMPIRICAL_PROTECTED, fold=plan.fold,
                    data=cert["data"], run=approval["run"]+"-"+str(plan.fold), uuid=str(uuid4()),
                    **{k: resources[k] for k in ("vcpus", "memory", "output_bytes")})
        for name, value in (("plan.json", plan), ("certificate.json", cert), ("prepare.json", spec)):
            publish(folder, name, canonical(value))
        entries.append(dict(certificate=identity(cert), roster=roster_digest(plan), plan=identity(plan),
                            upstream=identity(artifact_index(files)), parent=parse(files["sealed.json"])["scope"],
                            payload=artifact_index(payload), spec=identity(spec)))
    sync_directory(root)
    return entries


def propose(control, stage, root, runtime, settings):
    lock, policy, resources, approval, prerequisite, receipt = custody_receipt(control, stage)
    role, purpose = PROTECTED_STAGES[stage]
    requests = []
    for i, entry in enumerate(receipt["entries"]):
        folder = root/f"fold{i}"
        cert = parse(private_bytes(folder/"certificate.json"))
        plan = ProtectedPlan.from_bytes(private_bytes(folder/"plan.json"))
        descriptor = parse(private_bytes(folder/"descriptor.json"))
        if (identity(cert) != entry["certificate"] or identity(plan) != entry["plan"]
                or descriptor["base_hash"] != resources["base"] or cert["approval"] != identity(approval)
                or cert["extraction_code"] != policy["extraction_code"]):
            raise PermissionError("unauthenticated preparation")
        r = EmpiricalRequest(EMPIRICAL_STUDY, i, approval["run"]+"-"+str(i), EMPIRICAL_PROTECTED,
                             stage, role, purpose, CONFIRMATION_HASH, plan.a1b_manifest, entry["parent"],
                             prerequisite, cert["data"], identity(plan), settings.fingerprint, lock["source"],
                             lock["runtime"], identity(descriptor), entry["upstream"], freeze=lock["freeze"],
                             prereg=identity(lock), historical_source=HISTORICAL_SOURCE,
                             historical_runtime=HISTORICAL_RUNTIME, custody=entry["certificate"],
                             authorized_roster_sha256=entry["roster"], source_manifest=identity(policy["source"]))
        controller.check_descriptor(root, descriptor, r, runtime)
        header = empirical_header(r, cert)
        protected_payload(r, settings, plan, header, private_bytes(folder/"package/rows.csv"),
                          private_bytes(folder/"package/endpoints.json"))
        admit_fold({k: private_bytes(folder/"upstream"/k) for k in controller.UPSTREAM_FILES}, r, settings, plan)
        publish(folder/"package", "header.json", header)
        requests.append(r)
    target = dict(schema="s2-c-target-v1", stage=stage, mode=EMPIRICAL_PROTECTED, code=lock["source"],
                  runtime=lock["runtime"], config=settings.fingerprint, platform=resources["platforms"][role],
                  control=str(control), root=str(root))
    protocol = dict(schema="s2-c-protocol-v1", study=EMPIRICAL_STUDY, stage=stage, mode=EMPIRICAL_PROTECTED,
                    reference=identity(lock))
    registry = Registry(EMPIRICAL_STUDY, stage, EMPIRICAL_PROTECTED, identity(target), identity(protocol),
                        CONFIRMATION_HASH, tuple(requests), schema="s2-c-protected-registry-v1")
    authority = dict(schema="s2-c-empirical-protected-authority-v1", prereg=identity(lock), freeze=lock["freeze"],
                     custody_approval=identity(approval), certificates=[r.custody for r in requests],
                     prerequisite=prerequisite)
    (control/role).mkdir(mode=0o700)
    for name, value in (("protected-authority.json", authority), ("target-protocol.json", dict(target=target,
                         protocol=protocol)), ("registry.json", registry)):
        publish(control/role, name, canonical(value))
    sync_directory(control)
    print(canonical(dict(registry=registry.fingerprint, receipt=identity(receipt))).decode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", required=True, choices=PROTECTED_STAGES)
    parser.add_argument("action", choices=("extract", "propose"))
    args = parser.parse_args()
    stage = args.stage
    control, root = namespace(EMPIRICAL_CONTROL, stage, EMPIRICAL_PROTECTED)
    if stage == "S2-TEST":
        custody_permission(control, stage)  # Reject before creating even the admission lock.
    os.umask(0o077)
    with StageLedger(control, stage, mode=EMPIRICAL_PROTECTED) as ledger:
        if ledger.path.exists() or ledger.claims.exists():
            raise PermissionError("execution already bound")
        _, runtime, settings = controller.config(root)
        _, policy, resources, approval, prerequisite = custody_permission(control, stage)
        if policy["extraction_code"] != sha(Path(__file__).read_bytes()):
            raise PermissionError("unapproved extractor")
        if args.action == "extract":
            consume_custody(control, stage, approval, prerequisite,
                            lambda: extract(control, stage, root, settings, policy, approval, resources))
        else:
            propose(control, stage, root, runtime, settings)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        raise SystemExit("Empirical preparation stopped. Preserve custody evidence. No retry.") from None
