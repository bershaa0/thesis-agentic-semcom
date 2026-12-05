# CDX S1 generated output ownership correction

**Disposition** Complete for the bounded source correction and static verification. Actual guest qualification remains pending.

**Branch** `cdx/s1-generated-output-ownership-correction`

**Implementation** `9203be771fcfbb067b578882e0aa7be88ae0018d`, directly based on `fa4934e42eca41827bc5906b7c817b6e8ff62504`. The branch publication commit adds this report only. [ENG correction contract](https://github.com/bershaa0/thesis-agentic-semcom/blob/64673a2040470708901b5c3458eeecac81dda116/handoffs/ENG_S1_generated_output_ownership_correction.md)

## Exact correction

Only `operational/s1/architecture_c/build_guest_base.sh` changed in the implementation commit. The builder emits exactly these two lines into `/etc/tmpfiles.d/s1-trusted.conf`.

```text
d /run/s1/input 0755 root root -
d /run/s1/output - - - -
```

The output rule keeps existing directory mode and ownership. systemd v255 documents that a `d` entry adjusts mode and ownership when specified. Its parser leaves the mode, user and group flags unset for dashes, and the attribute update skips those changes when all three flags are unset. Missing output directories still use the standard creation defaults. The original boot failure is consistent with the earlier explicit root rule. The ENG contract distinguishes the observed ownership failure from the inferred tmpfiles action. [systemd v255 tmpfiles documentation](https://github.com/systemd/systemd/blob/v255/man/tmpfiles.d.xml) · [systemd v255 tmpfiles implementation](https://github.com/systemd/systemd/blob/v255/src/tmpfiles/tmpfiles.c)

## Verification

- Exact Git diff showed one insertion and one deletion in the builder. A byte-level substitution check verified the rest of the script, including worker provisioning, both generated fstab entries and dependency installation and inventory instructions.
- `bash -n` exited zero on the exported script. Static heredoc extraction verified both tmpfiles lines and a scan of all 32 allowlisted source members found no second tmpfiles entry for the output directory.
- Both exact commits were exported with the Architecture C allowlist. The 32-member inventory matched and `sha256sum -c` passed for all entries. The other 31 files were byte-identical, including the service unit, worker, controller, domain template, scientific code, settings and dependency declarations. Service confinement, mount prerequisites, and worker UID/GID 2111 were also checked explicitly.
- The 184 historical software nodes and prior P1–P3 evidence are retained by the ENG dependency audit at their historical pins. No regression suite or guest was executed. No running or installed guest dependency inventory was modified.

| Artifact | SHA-256 |
|---|---|
| Prior build script | `ff0feed8d5dd7cf96d0db6328e5f55d83543b25a10af19d21dfa993dce6b8387` |
| Corrected build script | `0c55820642bf9da7f72eb0f7bebe81768157d88abc204588bf8828653cf7d098` |
| Prior 32-member source manifest | `25494e45e068316153c952828408685a79598dc68460696d8c22373d6f035cfa` |
| Corrected 32-member source manifest | `54f2ecb48749c03a6048a40058cb8d2c8cab88ddd5d714208e9a4846d79e2ff9` |

## Corrected 32-member source manifest

The following is the GNU SHA-256 manifest with relative paths, sorted in C locale, and a final newline.

```text
c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62  configs/s1_prospective_settings.json
23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894  handoffs/CDX_phase_2_correction_constraints.txt
4566ee5c8811cfc297f27ff181fb927ae8d1cbce9306dbc10677148913237d01  operational/s1/architecture_c/README.md
0c55820642bf9da7f72eb0f7bebe81768157d88abc204588bf8828653cf7d098  operational/s1/architecture_c/build_guest_base.sh
8c6fb5c33c2e42295d899fea5abe8845320bf45b5033d829b4a10c1f2a601da3  operational/s1/architecture_c/domain.xml
1c88c72ddff0d4f807fb5da4b0e3a6c84111429016565134ac54e20acfc5b58a  operational/s1/architecture_c/s1-trusted.service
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
11df8c91ec20c12a464f474fef6e83ed47c2bb74673c7f75f68c600d30cea7fd  src/thesis_lab/s1_pilot.py
f5c5b658edf2f986e5f2080e888b394242372166634bf9bd19dcf37fc5cbd0ae  src/thesis_lab/s1_scope.py
f6334a7ddebdbbc4e95cc996f536660b2dda68f9bba6d12bffc470bbb3c42475  src/thesis_lab/s1_trusted.py
ce6dafa40b41b9a3554b4d90a7617aeae46a3838bae1916aacaa7e8eee5806f3  src/thesis_lab/scoring.py
89f577d19ed169669d48f5cc1a857cfa12ca2e023008e6246eecb158738de456  src/thesis_lab/stats.py
e465a244f4b261aa1f12285f5966f263ccd7299243827ae0385797bbca676ab9  tools/run_s1_pilot.py
46074aa9b3eb1958d4fde68171b927de3610d5f604e3c1cb66ad032dcc20d137  tools/run_s1_trusted.py
f6a747bdba68e59c16b2df747c1fbf966726c5db603650a7aeee3e9fcb24b6b0  tools/s1_controller.py
133c909bdc7a8bc9997cc9c464ec836d2a42e99197a6ed9806e44e339bcf84bf  tools/s1_trusted_controller.py
```

## Remaining qualification

Under separate authority, refresh a copy of the current immutable base offline. Update the installed tmpfiles config and the embedded builder, source manifest and runtime code digest. Verify all 32 members, the other installed guest configuration, the prior base bytes and the new read-only base hash. Use fresh generated study and run identifiers, UUIDs, control and media roots, scopes, approval records and output media as specified by ENG. The consumed failed scope and its entire terminal batch remain historical.

The next authorized generated qualification must observe the mounted output root at 2111:2111 and mode 0755 after boot, the nonroot worker creating the result exclusively, and exact harvest, seal and restoration. This static verification performed no physical deployment, guest execution, privilege expansion, failed-scope retry, protected access or empirical execution.
