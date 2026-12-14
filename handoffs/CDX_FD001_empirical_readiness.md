# FD001 empirical protected implementation handoff

**Implementation delivered. Empirical operation remains on HOLD.**

Base `bf92e4ce81cc2d36d95a1ed68289a3bb476a7ee3`. Reviewed ENG
`532aa2809c28ffec6ed746b8f97668eef20e3e47`, RES
`31abaa6c96dcea8d4f303932c0c2e941a14d9413` and reconciliation
`4c05d617de383cb4d5456edc3ef65518faf2d41f`. The implementation identity
is the single introducing commit of this handoff. Record its full Git
object ID externally when independently accepted.

## Changed files

* `src/thesis_lab/s2_scope.py` adds exact v2 empirical request and header dispatch, certificate and roster checks.
* `src/thesis_lab/s2_trusted.py` binds private namespaces, decisions, historical closure, custody, physical admission, deadlines, seal and TEST prerequisites.
* `src/thesis_lab/s2_protected.py` pins the empirical local projection at admission.
* `src/thesis_lab/s2_protected_workflow.py` passes the authorized roster to cohort validation.
* `tools/prepare_s2_empirical_custody.py` provides the host-only extraction and proposal entry points.
* `tools/run_s2_trusted.py` validates the worker request and limits journal disclosure.
* `tools/s2_trusted_controller.py` separates empirical physical preparation and execution from generated operations.
* `tests/test_s2_empirical_custody.py` exercises the new interfaces with fabricated fixtures.
* `operational/s2/architecture_c/README.md` records trust assumptions, exact command sequence and stop conditions.
* `handoffs/CDX_FD001_empirical_readiness.md` contains this verification record and source inventory.

## Sequencing and decisions

Follow [the empirical runbook](../operational/s2/architecture_c/README.md#empirical-protected-operation).
The host-only tool keeps the mixed-source reader outside the guest export.
An exclusive, synced stage claim precedes all membership and source access.
Custody consumes no execution registry. A private completion record binds
the resulting five certificates, source and historical plans through the
claim, custody decision and lock. The execution decision authenticates both
the receipt and the later exact registry approval bundle. Changing the run
label cannot restore a consumed claim. An interrupted burn blocks retry.

For the approved role only, use the following order with the private
environment and controller function defined in the runbook.

```bash
"$PY" -B tools/prepare_s2_empirical_custody.py --stage "$STAGE" extract
for fold in 0 1 2 3 4; do
    controller prepare "$fold" --root "$ROOT"
done
"$PY" -B tools/prepare_s2_empirical_custody.py --stage "$STAGE" propose
```

Stop for exact independent registry clearance and researcher authorization.
Only after those decisions and installation of the separate execution record
may the operator run the following block.

```bash
controller precommit
for fold in 0 1 2 3 4; do
    controller execute "$fold"
done
controller close
```

All ten possible empirical launches are physical. Existing reporting,
worker measurement, observer, detached harvest, reconstruction and seal
logic are reused. The approved wall deadline can only tighten the existing
maximum. TEST requires a separately reviewed, witnessed, closed all-five
empirical SHIFT PASS with complete coverage and strictly negative A1c in
each fold. TEST then needs fresh custody and execution decisions. No
intermediate disclosure, scientific changes or global unseen-engine claim.

## Focused verification

Local Python 3.12.14. Fabricated 100-engine mixed-source fixtures with
cross-fold overlap and explicit test-only trust injection. The physical
adapter test substitutes launch, telemetry and scientific outputs to exercise
routing, claims, seal publication, completion witnesses and terminal gating.
It supplies no VM qualification or empirical scientific evidence. The two
last cases were added and run separately. Twenty distinct tests passed.

```text
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q --tb=short tests/test_s2_empirical_custody.py
..................                                                       [100%]
18 passed in 6.20s

PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q -s --tb=short tests/test_s2_empirical_custody.py -k 'test_only_routing or source_links'
..{'fits': 0, 'protected_opens': 0}

2 passed, 18 deselected in 1.71s
```

The module guard asserts zero predictor fits and zero audited opens under
the production and decision roots. Negative cases include missing or altered
lock, substituted certificates and projections, source mismatch, duplicate
or missing cycles, foreign rows and inventory, 19/21 engines, interrupted
claims, logical dispatch, incomplete SHIFT, nonnegative signs, foreign
terminal records and a missing witness. No generated qualification, previous
telemetry suite, protected data, real fitting or scientific replay was run.

## Outstanding operational requirements

Independent ENG and RES acceptance of this exact delta, authenticated
implementation and build identity, actual runtime/dependency and guest base
hashes, host/platform and media policy identities, justified sizing and
clearance, original immutable source location and historical private record
availability, named trusted custodian, ratified overlap and conflict policy,
retention and access controls, final PREREG document and separate researcher
lock all remain pending. The operator must confirm the actual retained
source, historical parser, private ownership and closure projections in
the approved environment. Administrative provenance assumes a trusted root
installing authenticated decisions under /etc/thesis-s2-protected. It is
not proof of kernel isolation or cryptographic human signatures.

No empirical authority was issued. No protected files were inspected.
The deployment ceiling must be justified within 1,800 seconds or operation
stays blocked. No automatic transition, additional dataset, Phase 3B or
main merge is authorized.

## Exact source inventory

GNU SHA-256 manifest digest
`8fb81e813224e885ed7f045437d4732df704bd4b5be48961f72c4498580ce7fc`.
Host-only extractor SHA-256
`5000ac520224ad72cd56a4868224daebde84454587bf1011753ad64515c26ae2`.
GNU sha256sum checked all 45 archive members. The worker inventory validator
also passed against the local interpreter and its dependency inventory.
Use the actual approved offline interpreter for deployment.

```text
c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62  configs/s1_prospective_settings.json
6eaeb494f66808705a24e281acf64c132d95d58a86f79dff259c326211d29447  configs/s2_prospective_settings.json
23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894  handoffs/CDX_phase_2_correction_constraints.txt
4566ee5c8811cfc297f27ff181fb927ae8d1cbce9306dbc10677148913237d01  operational/s1/architecture_c/README.md
0c55820642bf9da7f72eb0f7bebe81768157d88abc204588bf8828653cf7d098  operational/s1/architecture_c/build_guest_base.sh
8c6fb5c33c2e42295d899fea5abe8845320bf45b5033d829b4a10c1f2a601da3  operational/s1/architecture_c/domain.xml
1c88c72ddff0d4f807fb5da4b0e3a6c84111429016565134ac54e20acfc5b58a  operational/s1/architecture_c/s1-trusted.service
32d17b27d3d4c292ef278898f9ec49c3022ff6a72d56198f5c7634fcf22024fc  operational/s2/architecture_c/README.md
3b1bf8f6385fa661a7ac914ea8535c66299f112ade9fbc821784368e0a9c36c0  operational/s2/architecture_c/build_guest_base.sh
1f115ccf08f91f63993a6a073fe5836e9bfbf0e4c32ad28ded216f7cd0356d57  operational/s2/architecture_c/s2-trusted.service
d2ec77f850eb04ca4ee69fb0e9e6e41d0d33f485135f3ff851ac0e87cfd65ee2  pyproject.toml
5f1440049fc7d76b84ce8385a431a36efd1eeaf2205d8dddff0a18327ec880c5  src/thesis_lab/__init__.py
ea84add18b716bc34fa3de4bd7e193b4fa16a3b8f543e8066ce6e54dd8ca93bb  src/thesis_lab/a1.py
646e98fcd3ca28feb255f394ad5d6ee810677cea1a4b8dc01bdf2fe38c6d442d  src/thesis_lab/access.py
dd5e90ae5d64267537f4fd4830b370200ec84b1d415932fcc72bb841ae3b30de  src/thesis_lab/agent.py
a26c79450f1b8a958e90d1d473bb30dbe54365ee05d3931b669ef2f057c7ad8d  src/thesis_lab/b1.py
64c9f083e8696c53f4706521115162a1184206fbd4b13a0db2a27596625cda9f  src/thesis_lab/data.py
8265e6c1b36bfeca567e2e38fa63654ce052e97ae9bfd7a2feaffe3478c46bb5  src/thesis_lab/diagnostics.py
041232ab32d3e03d5751a60e454100c6990c034bfcd1d043d86afa93f37792a3  src/thesis_lab/messages.py
7799e56591af7d2b7638060d506fab1189530e39d12782b4ac928315aa2754b3  src/thesis_lab/policies.py
5642e18507b2a207914dc8494bdc35c4757e02fce3b33a7539311d0f186cc87f  src/thesis_lab/predictor.py
597cc858b31a3fa520a51f833f597fdfc747703eae3d8b70890f183f1483f74c  src/thesis_lab/replay.py
bb3e799f61f8c8563ad140b34f5b7439de61a35249924f206a3713500873f385  src/thesis_lab/s0_diagnostics.py
b8fbf8888832f766039bea0bd47c1ceaa3a367e055f71599a60ae4b88c62d816  src/thesis_lab/s0_replay.py
abb6bdcb51ba3b73f45fdad98bb19f52652dae4d8c202b21d2f780c2ef5f560e  src/thesis_lab/s0_training.py
d795225fd7fef6d85af3ade0a6c8b5d19153f0114b119c08e89004dd56f61f4a  src/thesis_lab/s0_workflow.py
c3eac20c5a4b2ce3fbf27b17b1a40493db7fb6279801f842342a256dede0357c  src/thesis_lab/s1_control.py
4e94e378b6d076c8b814430f27bf989014fe812de8637df02defce864e717c7c  src/thesis_lab/s1_pilot.py
f5c5b658edf2f986e5f2080e888b394242372166634bf9bd19dcf37fc5cbd0ae  src/thesis_lab/s1_scope.py
f6334a7ddebdbbc4e95cc996f536660b2dda68f9bba6d12bffc470bbb3c42475  src/thesis_lab/s1_trusted.py
e5c4a56f77bc557836e219c9ea8506438c915297e80f421c526c24a80bd4d0a0  src/thesis_lab/s2_policy.py
156035dcf5f053c5083af1b218c465a9ce42ed65e5ab446d0acf230d2389ef3b  src/thesis_lab/s2_predictor.py
9256619fa96214a16b35d0904151d7afd96066ad68ed26db0d89d4b4d343fdac  src/thesis_lab/s2_protected.py
5da15e64c39ae32c8f5848c7c85a2e1340a7b90dc740ed49bfc9e6aeaab4788a  src/thesis_lab/s2_protected_workflow.py
6cfb4d7abac1a031b19f5601f82c4a2088a2d0bad92a8ba783f9213c516cf098  src/thesis_lab/s2_scope.py
7514b2e1cb4e8aa47a91b408c0853bffe16e77af46a88cbdcf7ecd9a645d4f61  src/thesis_lab/s2_trusted.py
049b0939e17b2667ee0b5f74f479db6f64dbeabee64ec87a7f4ac7bf58220be1  src/thesis_lab/s2_workflow.py
ce6dafa40b41b9a3554b4d90a7617aeae46a3838bae1916aacaa7e8eee5806f3  src/thesis_lab/scoring.py
89f577d19ed169669d48f5cc1a857cfa12ca2e023008e6246eecb158738de456  src/thesis_lab/stats.py
e465a244f4b261aa1f12285f5966f263ccd7299243827ae0385797bbca676ab9  tools/run_s1_pilot.py
46074aa9b3eb1958d4fde68171b927de3610d5f604e3c1cb66ad032dcc20d137  tools/run_s1_trusted.py
d63187aac77e73001f0885d5cb9a7c4bf29b9576e621fdf6fde9669e8513e7d9  tools/run_s2_trusted.py
f6a747bdba68e59c16b2df747c1fbf966726c5db603650a7aeee3e9fcb24b6b0  tools/s1_controller.py
9a057a7175f6a7a26a160274f04b605adfbca73b1a0dc52690bbf078366e6515  tools/s1_trusted_controller.py
c4113b2536dfd60e8a78a2c34605de62faa6c8212095c062df1cf8e8ed902a60  tools/s2_trusted_controller.py
```
