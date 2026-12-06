# S2 trusted-operator Architecture C

Generated software verification is the only authorized execution in this assignment. Keep the physical S1 base, scopes, ledgers and media as historical evidence. Guest qualification, PRED release, and TUNE extraction and release each require separate authority.

## Code-only build and preparation

Use a fresh private code-only guest and the pinned offline CPython 3.13.5 wheel environment from S1. Export only the paths below from the reviewed S2 implementation commit. The controller runs from that code with the same offline dependencies and source manifest.

```bash
mkdir code
git archive "${IMPLEMENTATION_SHA:?reviewed S2 commit}" -- pyproject.toml src/thesis_lab \
  configs/s1_prospective_settings.json configs/s2_prospective_settings.json \
  handoffs/CDX_phase_2_correction_constraints.txt tools/run_s1_pilot.py tools/run_s1_trusted.py \
  tools/s1_controller.py tools/s1_trusted_controller.py tools/run_s2_trusted.py \
  tools/s2_trusted_controller.py operational/s1/architecture_c operational/s2/architecture_c |
  tar -xf - -C code
(cd code && find . -type f -printf '%P\0' | LC_ALL=C sort -z | xargs -0 sha256sum) > source.sha256
```

With separate build authorization, invoke the builder inside the verified code-only guest. It uses the unchanged worker account 2111:2111 and shared mount labels, retains the corrected output tmpfiles rule and installs the fixed S2 dispatch service. Keep the existing accepted S1 domain template, host ACL/pinning procedure and scope-specific runtime verification. Copy the exact immutable S2 runtime and manifest to the controller.

```bash
bash code/operational/s2/architecture_c/build_guest_base.sh \
  --authorized-s2-code-only-guest "$PWD/code" "$PWD/source.sha256" \
  "$APPROVED_WHEEL_ZIP" "$APPROVED_CPYTHON_3135_PATH" "$APPROVED_CPYTHON_3135_EXECUTABLE_SHA256"
```

The authorized future empirical layout uses /home/iot/thesis-s2-c-control, /home/iot/thesis-s2-c-pred and /home/iot/thesis-s2-c-tune with the exact dedicated -media siblings. The controller admits one stage guest at a time under a common lock. Generated plans and targets use separate private roots and generated IDs. Prepare five foldN/prepare.json and foldN/plan.json files in each approved stage tree, and pin the canonical media policy, utility identities and emulator digest as in the S1 physical runbook. Stage media preparation creates fresh overlay and output disks. Output capacity is target-specific and requires a representative generated size check.

```bash
controller=code/tools/s2_trusted_controller.py
"$PINNED_PYTHON" "$controller" --control "$CONTROL" --stage "$STAGE" prepare "$FOLD" --root "$STAGE_ROOT"
```

## Admission and terminal handling

Construct canonical all-five registry and approval records from the reviewed stage contract and the types in thesis_lab.s2_scope and thesis_lab.s2_trusted. They bind the exact pre-access plan, platform, descriptor, media role, code and runtime. Store the registry and approvals in the relevant private pred/ or tune/ subdirectory of the common control root. Use the actual historical S1 records for the future empirical verifier, or the schema-separated generated confirmation for fixture runs.

PRED uses exactly the previously confirmed R40 payload bytes with a new role-specific header. TUNE first requires a separate independent all-five PRED acceptance record and the matching closed journal, consumed claims and manifest identities. Only the matching fold's retained models, derived OOF, pred evidence and upstream consume/plan/seal projection accompany TUNE. The two roles share no raw sensor source. Only authorized local rows and endpoints are staged. Future protected plans are opaque digests.

```bash
"$PINNED_PYTHON" "$controller" --control "$CONTROL" --stage "$STAGE" precommit
"$PINNED_PYTHON" "$controller" --control "$CONTROL" --stage "$STAGE" execute "$FOLD"
"$PINNED_PYTHON" "$controller" --control "$CONTROL" --stage "$STAGE" close
```

The controller seals after exact shutdown and media restoration, read-only output harvest and pure reconstruction. Invalid or uncertain consumption is terminal. Preserve grants, journal and evidence if exact cleanup cannot be established. For a known preconsume technical stop, use `abort FOLD REGISTRY_SHA SCOPE_SHA`, then exact close. Close keeps remaining folds NOT_ATTEMPTED. Review remains embargoed until terminal stage closure. Do not retry a consumed scope, replace a stage registry, clear claims, reuse old media, or proceed across a failed stage. Close or stopped disposition confers no protected access authority.
