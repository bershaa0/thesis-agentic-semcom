"""Private S2 host admission, input staging and detached output harvest."""
import argparse
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic_ns
from uuid import UUID

from run_s2_trusted import PACKAGE_FILES, UPSTREAM_META, inventory, local_runtime, read_upstream, verify_code_runtime
import s1_trusted_controller as media
from thesis_lab.s1_scope import canonical, identity, parse, regular_file, require_hash, sha
from thesis_lab.s1_trusted import exact_fields, sync_directory, write_private
from thesis_lab.s2_predictor import PRED_FILES, rebuild_predictor_evidence, verify_oof
from thesis_lab.s2_protected import UPSTREAM_FILES, admit_fold
from thesis_lab.s2_protected_workflow import protected_outputs
from thesis_lab.s2_scope import (ALL_STAGES, GENERATED_PROTECTED, PROTECTED_STAGES, FoldPlan, PRODUCTION,
                                 ProtectedPlan, artifact_index, load_local_payload, protected_payload)
from thesis_lab.s2_trusted import (
    CONTROL, ROOTS, INVENTORIES, Registry, StageLedger, accepted_pred_closure, approvals, historical_admission,
    namespace, protected_authority, protected_prerequisite,
)
from thesis_lab.s2_workflow import verify_tune_outputs

SCHEMA = "s2-c-descriptor-v1"
STAGE_DESCRIPTOR = media.DESCRIPTOR.replace(" schedule ", " plan stage ")


def config(root):
    source = Path(__file__).resolve().parents[1]
    raw = regular_file(root, "runtime.json")
    runtime, settings = local_runtime(raw, source)
    verify_code_runtime(runtime, source, regular_file(root, "source.sha256"))
    return sha(raw), runtime, settings


def _prepare_spec(control, root, fold, stage, mode):
    _, expected = namespace(control, stage, mode, root)
    spec = exact_fields(parse(regular_file(expected/f"fold{fold}", "prepare.json")), media.SPEC)
    if (spec["schema"] != SCHEMA or type(spec["fold"]) is not int or spec["fold"] != fold
            or spec["mode"] != mode):
        raise PermissionError("wrong stage preparation scope")
    return spec


def prepare_descriptor(root, fold, stage, tools, runtime_hash, runtime, settings, *, control, mode):
    spec = _prepare_spec(control, root, fold, stage, mode)
    folder, paths = media.media_paths(root, fold)
    # Use the same typed resource and identity ceilings as the qualified S1 recipe.
    media.check_spec({**spec, "schema": "s1-c-descriptor-v2",
                      "mode": "synthetic-audit" if spec["mode"] in {"synthetic-audit", GENERATED_PROTECTED} else "empirical-pilot"})
    plan_type = ProtectedPlan if stage in PROTECTED_STAGES else FoldPlan
    plan = plan_type.from_bytes(regular_file(folder, "plan.json"))
    role = ALL_STAGES[stage][0]
    if (plan.fold != fold or (plan.role != role if stage in PROTECTED_STAGES else
                              len(plan.role_engines) != (40 if role == "pred" else 20))):
        raise PermissionError("prepared descriptor differs from the predeclared role")
    media.media_inventory(root, tools)
    media.prepare_media(root, paths, spec["output_bytes"], runtime, tools)
    result = {**spec, **paths, "base_hash": media.file_hash(paths["base"]),
              "overlay_hash": media.file_hash(paths["overlay"]), "output_hash": media.file_hash(paths["output"]),
              "name": f's1c-{spec["study"]}-{spec["run"]}', "code": runtime["code"], "runtime": runtime_hash,
              "config": settings.fingerprint, "plan": identity(plan), "stage": stage,
              "template": media.file_hash(media.TEMPLATE), "uid": runtime["uid"], "gid": runtime["gid"],
              "media_policy": media.policy_record(root)[1]}
    media.media_inventory(root, tools)
    write_private(folder/"descriptor.json", canonical(result))
    sync_directory(folder)


def check_descriptor(root, record, request, runtime, *, has_iso=False):
    exact_fields(record, STAGE_DESCRIPTOR)
    folder, paths = media.media_paths(root, request.fold)
    if (record["schema"] != SCHEMA or identity(record) != request.descriptor
            or any(record[key] != getattr(request, key) for key in
                   ("study", "fold", "run", "mode", "data", "plan", "stage", "config", "code", "runtime"))
            or record["name"] != f"s1c-{request.study}-{request.run}"
            or record["template"] != media.file_hash(media.TEMPLATE)
            or (record["uid"], record["gid"]) != (runtime["uid"], runtime["gid"])
            or any(record[k] != paths[k] for k in paths)
            or str(UUID(record["uuid"])) != record["uuid"]
            or any(type(record[key]) is not int or not 1 <= record[key] <= cap
                   for key, cap in (("vcpus", 4), ("memory", 8192), ("output_bytes", 4*1024**3)))):
        raise PermissionError("invalid or foreign exact stage media descriptor")
    media._policy_binding(root, record, schema=SCHEMA)
    sibling = Path(record["base"]).parent
    for role in ("base", "overlay", "output"):
        path = record[role]
        media.safe_media_path(sibling, path)
        if media.file_hash(path) != require_hash(record[f"{role}_hash"]):
            raise PermissionError("prepared stage media changed")
    if (Path(record["output"]).stat().st_size != record["output_bytes"]
            or (media.safe_media_path(sibling, record["input"], missing=not has_iso) is not None) != has_iso
            or os.path.lexists(record["sealed"])):
        raise PermissionError("wrong output size or stale input or output")
    return folder


def _plan(root, request, settings):
    plan_type = ProtectedPlan if request.stage in PROTECTED_STAGES else FoldPlan
    plan = plan_type.from_bytes(regular_file(root/f"fold{request.fold}", "plan.json"))
    plan.verify(request, settings)
    return plan


def _roots(control, registry, evidence):
    approvals(registry, evidence, control)
    return Path(evidence["target"]["root"])


def verify_parent(control, root, registry, settings, evidence=None, *, precommit=False):
    if registry.stage in PROTECTED_STAGES:
        protected_authority(control, registry, evidence)
        for request in registry.requests:
            plan = _plan(root, request, settings)
            if precommit:
                projection = root/f"fold{request.fold}"/"upstream"
                inventory(projection, UPSTREAM_FILES)
                files = {name: regular_file(projection, name) for name in UPSTREAM_FILES}
                admit_fold(files, request, settings, plan)
        return None
    if registry.mode == "empirical-development":
        history = historical_admission(Path("/home/iot/thesis-s1-c-empirical"),
                                       Path("/home/iot/thesis-s1-c-empirical/custody/a1b-confirmed"),
                                       control/"accepted-s1-terminal.json", settings.inherited)
        for request, (original, manifest) in zip(registry.requests, history):
            plan = _plan(root, request, settings)
            protected = identity((manifest["shift_plan"], manifest["test"]))
            if (request.a1b_manifest != PRODUCTION.folds[request.fold][0] or
                    plan.predictor != tuple(manifest["predictor"]) or plan.protected_plan != protected
                    or (request.role == "pred" and (request.parent_scope, request.prerequisite, request.data)
                        != (original.scope, PRODUCTION.terminal, original.data))
                    or (request.role == "tune" and plan.role_engines != tuple(manifest["tune"]))):
                raise PermissionError("stage-local plan or R40 data differs from historical authority")
    else:
        generated = parse(regular_file(control, "generated-confirmation.json"))
        exact_fields(generated, "schema folds")
        if (generated["schema"] != "s2-c-generated-confirmation-v1" or identity(generated) != registry.confirmation
                or len(generated["folds"]) != 5):
            raise PermissionError("wrong synthetic-only parent evidence")
        for request, entry in zip(registry.requests, generated["folds"]):
            exact_fields(entry, "fold manifest pred_plan tune_plan parent pred_data")
            if ((entry["fold"], entry["manifest"], entry[request.role+"_plan"])
                != (request.fold, request.a1b_manifest, request.plan)
                    or request.role == "pred" and (request.parent_scope, request.data, request.prerequisite)
                    != (entry["parent"], entry["pred_data"], registry.confirmation)):
                raise PermissionError("generated parent or local role plan differs")
    if registry.stage == "S2-TUNE":
        accepted = parse(regular_file(control, "pred-acceptance.json"))
        return accepted_pred_closure(control, accepted, registry)
    return None


def attach(ledger, release, consumed, descriptor, folder, settings, plan, tools, prior):
    ledger.require_live(consumed, phase="consume")
    request = release.request
    if request != consumed.request:
        raise PermissionError("foreign stage release")
    protected = request.stage in PROTECTED_STAGES
    upstream = ()
    if protected:
        inventory(folder/"upstream", UPSTREAM_FILES)
        upstream = {name: regular_file(folder/"upstream", name) for name in UPSTREAM_FILES}
        if identity(artifact_index(upstream)) != request.upstream_manifest:
            raise PermissionError("protected upstream projection changed")
    inventory(folder/"package", PACKAGE_FILES)
    inputs = tuple(regular_file(folder/"package", name) for name in PACKAGE_FILES)
    loader = protected_payload if protected else load_local_payload
    rows, ends = loader(request, settings, plan, *inputs)
    if request.role == "tune":
        upstream, upstream_consume = bind_upstream(folder, request, prior, settings)
    elif not protected and os.path.lexists(folder/"upstream"):
        raise PermissionError("PRED cannot open TUNE or other upstream bytes")
    image = Path(descriptor["input"])
    if media.safe_media_path(image.parent.parent, image, missing=True) is not None:
        raise PermissionError("stage ISO cannot predate consume")
    with TemporaryDirectory(dir=folder) as temp:
        staging = Path(temp)
        for name, value in (("release.json", release), ("consumed.json", consumed), ("plan.json", plan)):
            write_private(staging/name, canonical(value))
        local = staging/"package"
        local.mkdir(mode=0o700)
        for name, raw in zip(PACKAGE_FILES, inputs):
            write_private(local/name, raw)
        if protected:
            local = staging/"upstream"
            local.mkdir(mode=0o700)
            for name, raw in upstream.items():
                write_private(local/name, raw)
        elif upstream:
            local = staging/"upstream"
            local.mkdir(mode=0o700)
            for name in (*PRED_FILES, *UPSTREAM_META):
                raw = regular_file(folder/"upstream", name)
                if name in PRED_FILES and raw != upstream[2][name]:
                    raise PermissionError("upstream changed during assembly")
                write_private(local/name, raw)
            read_upstream(local, request)
            if parse(regular_file(local, "pred-consumed.json")) != upstream_consume:
                raise PermissionError("upstream consume changed during assembly")
        tools.call("xorriso", "-as", "mkisofs", "-R", "-V", "S1_RESERVE", "-uid", "0", "-gid", "0",
                   "-file-mode", "0444", "-dir-mode", "0555", "-o", image, staging)
    image.chmod(0o400)
    media.media_check(tools, image.parent.parent, image, "input")
    digest = media.file_hash(image)
    ledger.seal_input(consumed, digest)
    return digest, rows, ends, upstream


def harvest(ledger, consumed, descriptor, folder, tools, rebuild):
    ledger.require_live(consumed, phase="launch")
    media.verify_shutdown(descriptor, tools)
    media.restore_media(folder, consumed.scope, descriptor, ledger, tools, schema=SCHEMA)
    paths = INVENTORIES[consumed.request.stage]
    image = ("--ro", "--format=raw", "-a", descriptor["output"], "-m", "/dev/sda")
    members = tools.call("guestfish", *image, "ls", "/").decode().splitlines()
    if sorted(members) != sorted((*paths, "lost+found")) or tools.call(
        "guestfish", *image, "ls", "/lost+found"
    ).strip():
        raise PermissionError("missing or extra stage output")
    with TemporaryDirectory(dir=folder) as temp:
        work = Path(temp)
        for name in paths:
            guest = "/"+name
            if (tools.call("guestfish", *image, "is-symlink", guest).strip() != b"false"
                    or tools.call("guestfish", *image, "is-file", guest).strip() != b"true"):
                raise PermissionError("unsafe stage result member")
            tools.call("guestfish", *image, "download", guest, work/name)
        files = {name: regular_file(work, name) for name in paths}
        return ledger.seal_rebuilt(consumed, files, rebuild)


def bind_upstream(folder, request, prior, settings):
    bundle = read_upstream(folder/"upstream", request)
    upstream_consume = parse(regular_file(folder/"upstream", "pred-consumed.json"))
    registry, by_fold = prior
    if (bundle[0] != registry.requests[request.fold]
            or identity(upstream_consume) != by_fold[request.fold][1]["consumed"]):
        raise PermissionError("worker projection does not come from the actual accepted upstream consume")
    verify_oof(bundle[2], bundle[0], settings, bundle[1])
    return bundle, upstream_consume


def execute_fold(ledger, root, release, descriptor, tools, runtime, settings, prior):
    ledger._open_batch(ledger._read())
    request = release.request
    folder = check_descriptor(root, descriptor, request, runtime)
    plan = _plan(root, request, settings)
    media.media_inventory(root, tools)
    initial = media.media_binding(descriptor, has_iso=False)
    if media._active_thesis(tools):
        raise PermissionError("existing thesis guest blocks stage launch")
    if request.role == "tune":
        bind_upstream(folder, request, prior, settings)
    ledger.authorize(release)
    consumed = ledger.consume_once(release)
    started = monotonic_ns()
    try:
        digest, rows, ends, upstream = attach(ledger, release, consumed, descriptor, folder,
                                              settings, plan, tools, prior)
        check_descriptor(root, descriptor, request, runtime, has_iso=True)
        if initial != media.media_binding(descriptor, has_iso=False):
            raise PermissionError("stage media changed after consume")
        media.launch(ledger, consumed, descriptor, folder, digest, tools, schema=SCHEMA)
        protected = request.stage in PROTECTED_STAGES
        media.verify_shutdown(descriptor, tools, seconds=1800 if protected else 7200)
        if protected:
            def rebuild(files):
                # Reread only under the live consumed scope. A changed input cannot be sealed.
                stored = {name: regular_file(folder/"upstream", name) for name in UPSTREAM_FILES}
                if stored != upstream:
                    raise PermissionError("protected inputs changed after attach")
                inputs = tuple(regular_file(folder/"package", name) for name in PACKAGE_FILES)
                local_rows, local_ends = protected_payload(request, settings, plan, *inputs)
                if local_ends != ends or not local_rows.equals(rows):
                    raise PermissionError("protected package changed after attach")
                rebuilt = protected_outputs(request, settings, plan, local_rows, local_ends, stored)
                if rebuilt == files:
                    elapsed = monotonic_ns() - started
                    if elapsed > 1800 * 10**9:
                        raise TimeoutError("protected qualification exhausted its 1800-second scope ceiling")
                    output_bytes = sum(len(raw) for raw in files.values())
                    if output_bytes > descriptor["output_bytes"]:
                        raise ValueError("protected worker output exceeds descriptor capacity")
                    write_private(folder/"protected-resource.json", canonical({
                        "schema": "s2-c-protected-host-resource-v1", "scope": request.scope,
                        "descriptor": request.descriptor, "host_elapsed_ns": elapsed,
                        "vcpus": descriptor["vcpus"], "memory_mib": descriptor["memory"],
                        "output_capacity": descriptor["output_bytes"], "scientific_output_bytes": output_bytes,
                        "execution": "physical", "outputs": artifact_index(files),
                    }))
                    sync_directory(folder)
                return rebuilt
        elif request.role == "pred":
            def rebuild(files):
                return rebuild_predictor_evidence(request, settings, plan, rows, ends, files)
        else:
            def rebuild(files):
                return verify_tune_outputs(files, request, settings, plan, rows, ends, *upstream)
        return harvest(ledger, consumed, descriptor, folder, tools, rebuild)
    except BaseException:
        ledger.quarantine(consumed.scope, "failed-stage-execution")
        if media._optional_record(folder, media.INTENT) is not None and media._optional_record(folder, media.RESTORED) is None:
            media.restore_media(folder, consumed.scope, descriptor, ledger, tools, stop=True, schema=SCHEMA)
        raise



def execute_generated_logical(ledger, root, release, descriptor, tools, runtime, settings):
    """Complete a nonrepresentative generated fold without provisioning another guest."""
    request = release.request
    if (request.mode != GENERATED_PROTECTED or request.stage not in PROTECTED_STAGES
            or request.fold == 0):
        raise PermissionError("logical qualification is restricted to generated folds 1–4")
    folder = check_descriptor(root, descriptor, request, runtime)
    if media._active_thesis(tools):
        raise PermissionError("active thesis guest blocks generated logical qualification")
    plan = _plan(root, request, settings)
    ledger.authorize(release)
    consumed = ledger.consume_once(release)
    started = monotonic_ns()
    try:
        ledger.require_live(consumed, phase="consume")
        inventory(folder/"package", PACKAGE_FILES)
        inventory(folder/"upstream", UPSTREAM_FILES)
        inputs = tuple(regular_file(folder/"package", name) for name in PACKAGE_FILES)
        upstream = {name: regular_file(folder/"upstream", name) for name in UPSTREAM_FILES}
        rows, ends = protected_payload(request, settings, plan, *inputs)
        projection = identity(("s2-c-generated-logical-input-v1", request.data, artifact_index(upstream)))
        ledger.seal_input(consumed, projection)
        ledger.launch_once(consumed, descriptor, projection)
        files = protected_outputs(request, settings, plan, rows, ends, upstream)
        elapsed = monotonic_ns() - started
        scientific = sum(len(raw) for raw in files.values())
        if elapsed > 1800 * 10**9 or scientific > descriptor["output_bytes"]:
            raise ValueError("generated logical output exceeds the proposed qualification envelope")
        if (inputs != tuple(regular_file(folder/"package", name) for name in PACKAGE_FILES)
                or upstream != {name: regular_file(folder/"upstream", name) for name in UPSTREAM_FILES}):
            raise PermissionError("generated logical inputs changed after consumption")
        write_private(folder/"protected-resource.json", canonical({
            "schema": "s2-c-protected-host-resource-v1", "scope": request.scope,
            "descriptor": request.descriptor, "host_elapsed_ns": elapsed,
            "scientific_output_bytes": scientific, "execution": "generated-logical",
            "outputs": artifact_index(files),
        }))
        sync_directory(folder)
        return ledger.seal_rebuilt(consumed, files, lambda _: files)
    except BaseException:
        ledger.quarantine(consumed.scope, "failed-generated-logical-execution")
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", required=True)
    parser.add_argument("--stage", choices=tuple(ROOTS), required=True)
    actions = parser.add_subparsers(dest="action", required=True)
    for name in ("precommit", "close"):
        actions.add_parser(name)
    prepare = actions.add_parser("prepare")
    prepare.add_argument("fold", type=int, choices=range(5))
    prepare.add_argument("--root", required=True)
    for name in ("execute", "execute-generated-logical", "abort"):
        sub = actions.add_parser(name)
        sub.add_argument("fold", type=int, choices=range(5))
        if name == "abort":
            sub.add_argument("registry_sha256", type=require_hash)
            sub.add_argument("scope_sha256", type=require_hash)
    args = parser.parse_args()
    protected = args.stage in PROTECTED_STAGES
    if args.action == "execute-generated-logical" and not protected:
        raise PermissionError("generated logical operation applies only to protected qualification")
    if protected and args.control == str(CONTROL):
        raise PermissionError("empirical protected custody has no approved adapter")
    mode = (GENERATED_PROTECTED if protected else
            "empirical-development" if args.control == str(CONTROL) else "synthetic-audit")
    control, root = namespace(control=args.control, stage=args.stage, mode=mode,
                              root=args.root if args.action == "prepare" else None)
    if args.action == "prepare":
        if args.stage == "S2-TEST":
            protected_prerequisite(control, args.stage)
        _prepare_spec(control, root, args.fold, args.stage, mode)
    else:
        records = control/ALL_STAGES[args.stage][0]
        registry = Registry.from_mapping(parse(regular_file(records, "registry.json")))
        evidence = parse(regular_file(records, "approvals.json"))
        if (registry.stage, registry.mode) != (args.stage, mode):
            raise PermissionError("wrong exact stage registry or namespace mode")
        _roots(control, registry, evidence)
    os.umask(0o077)
    with StageLedger(control, args.stage, mode=mode) as ledger:
        if args.action == "prepare":
            if ledger.path.exists() or ledger.claims.exists() or media.pending_media(root):
                raise PermissionError("stage media preparation must precede an exact precommit")
            tools, _ = media.pinned_tools(root)
            runtime_hash, runtime, settings = config(root)
            prepare_descriptor(root, args.fold, args.stage, tools, runtime_hash, runtime, settings,
                               control=control, mode=mode)
            return
        if args.action != "precommit":
            ledger.verify_precommit(registry, evidence)
        pending = media.pending_media(root)
        if pending and args.action != "close":
            raise PermissionError("outstanding media grant blocks admission")
        if args.action == "abort":
            ledger.abort_before_consume(args.fold, args.registry_sha256, args.scope_sha256)
            return
        if args.action == "close" and not pending and ledger.has_preconsume_abort():
            print(canonical(ledger.close_batch()).decode())
            return
        tools, platform = media.pinned_tools(root)
        if evidence["target"]["platform"] != platform:
            raise PermissionError("wrong approved stage platform")
        if args.action == "close":
            for fold in pending:
                request = registry.requests[fold]
                folder = root/f"fold{fold}"
                descriptor = parse(regular_file(folder, "descriptor.json"))
                if identity(descriptor) != request.descriptor:
                    raise PermissionError("cleanup target differs from the precommitted descriptor")
                media.restore_media(folder, request.scope, descriptor, ledger, tools, stop=True, schema=SCHEMA)
            if media.pending_media(root) or media._active_thesis(tools):
                raise PermissionError("unreconciled stage media or active thesis guest")
            media.media_inventory(root, tools)
            print(canonical(ledger.close_batch()).decode())
            return
        runtime_hash, runtime, settings = config(root)
        if (registry.requests[0].code, registry.requests[0].runtime) != (runtime["code"], runtime_hash):
            raise PermissionError("stage runtime differs from its exact precommit")
        if args.action == "precommit":
            descriptors = [parse(regular_file(root/f"fold{r.fold}", "descriptor.json")) for r in registry.requests]
            if len({d["uuid"] for d in descriptors}) != 5:
                raise PermissionError("duplicate stage guest UUID")
            for descriptor, request in zip(descriptors, registry.requests):
                _plan(root, request, settings)
                check_descriptor(root, descriptor, request, runtime)
            media.media_inventory(root, tools)
            ledger.precommit(registry, evidence, verify_parent=lambda r: verify_parent(control, root, r, settings, evidence, precommit=True))
        else:
            prior = verify_parent(control, root, registry, settings, evidence)
            release = ledger.release_for(args.fold)
            descriptor = parse(regular_file(root/f"fold{args.fold}", "descriptor.json"))
            if args.action == "execute-generated-logical":
                execute_generated_logical(ledger, root, release, descriptor, tools, runtime, settings)
            else:
                execute_fold(ledger, root, release, descriptor, tools, runtime, settings, prior)
            print("Local S2 result sealed. Review remains embargoed until terminal stage closure.")


if __name__ == "__main__":
    main()
