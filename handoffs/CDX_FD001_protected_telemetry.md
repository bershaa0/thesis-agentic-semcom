# FD001 prospective protected telemetry

CDX submitted the implementation for focused ENG review on 2026-12-12.
The offline regression passed with synthetic prediction inputs. Physical
qualification and pinned inference remain unverified.

- Branch `cdx/fd001-protected-telemetry`
- Implementation base `d5fe23714981a1d3f57bc926b2ab6eacc67a1675`
- Researcher-ratified ENG contract `17a802b9507717969edcd9241324327f92a6e50b`
- Tested implementation `959749a16595751083e9cbcce6a8504c125c7c11`
- Implementation diff, 961 additions and 65 deletions across six files. SHA-256 of `git diff 959749a^ 959749a --binary` is `77e372ecada90222fdb6e01e4f52d58bd1c6ffdf64452f45158e2356ba8f682e`.
- The seventh change is this report, `handoffs/CDX_FD001_protected_telemetry.md`. Its publication commit binds the full file. Compute its SHA-256 with `sha256sum handoffs/CDX_FD001_protected_telemetry.md` to avoid a self-reference.

## Changed implementation files and SHA-256

```text
6771e4044e23d2cbc4b6643326c89fb2fe6836aebc6835877f67773143c24d04  operational/s2/architecture_c/README.md
4470322ee5c35f44a21bd0f6f4a153fab21e42c4924dff5c0906ce5d2ff7ac0a  src/thesis_lab/s2_trusted.py
e220648e34b62023f7c405e74f0a27a24f246bc40de770c29e5f712c111026f2  tests/test_s2_protected_controller.py
166b28281c89d524066b1135b2d9f51f98966ed2fb656b28425bce5e656af974  tools/run_s2_trusted.py
5cb336df642d88dbd23caa92b4af820e643f1f28b956346641496ab4b7c8691c  tools/run_s2_trusted_checks.py
7870e98f1b31a58897aceab7f5295d3fd052d8bec48f79ac3619194832081264  tools/s2_trusted_controller.py
```

The sorted GNU manifest of 45 source members hashed to
`8d6e019dc9a1e62a2092a2cd74dd85b075be0a0662a68dac0acd87ae85014d0f`.
No source member, service, dependency, shared launcher, historical evidence
or scientific definition changed outside the listed implementation files.

## Evidence and failure semantics

The worker samples its dedicated service and process at protected dispatch
and after science sync. It writes one private worker-telemetry.json.
The six scientific files retain their original inventory and reconstruction.
The controller starts a read-only thread before launch and joins it on
shutdown or failure. It checks the existing PID, paused process and effective
XML records. Admission means first observation of the durable PID record.
Startup includes prelaunch wait. The last sample to confirmed disappearance
is a blind interval. One-second samples cannot establish lifetime peaks.
Systemd CPU requires a unique manager record for the exact invocation and
boot. Unavailable optional evidence carries a reason.

The physical route checks host memory and space for output, temporary harvest
and sealed copies. It reuses detached restoration and checks clean ext4
capacity and allocation. The scope deadline starts before authorization.
Media commands receive the remaining budget. Emergency recovery uses the
original tools after quarantine even if the budget has expired. Kernel stalls
can delay return. Generated logical folds measure only actual host work.

The precommit selects v2. The protected-commit event binds the seal, which
indexes operational and scientific evidence separately. A timely post-commit
witness is required for the SEALED projection. Late final sync moves the
directory back to staging and the caller quarantines the scope. Check the
successful controller exit and the closed chain. Historical v1 SHIFT
acceptance remains bound to its original lock. The prospective generated
TEST lock derives new code and runtime hashes from its role runtime while
preserving the accepted freeze and settings. Fresh target approvals remain
mandatory.

## Consolidated offline regression

```sh
PYTHONPATH=src python -B tools/run_s2_trusted_checks.py --telemetry
git diff --check d5fe23714981a1d3f57bc926b2ab6eacc67a1675 HEAD
```

The final guarded run exited 0 with 8 tests passing in 36.367 seconds,
0 protected access attempts and 0 prohibited fit, reconstruction or
reselection attempts. The whitespace check passed. The focused runner uses
unittest because pytest was absent. No installation was performed.

- Synthetic snapshots exercised units, child accounting, identity, counter regression, OOM, scope, schema and index tampering.
- Synthetic QEMU series exercised PID reuse, boot and UUID mismatch, missing samples, gap and exit bounds, optional fields and journal matching.
- Mocked media exercised capacity, dirty filesystems, missing and extra members, observer shutdown, failed cleanup, quarantine and retry denial. A delayed ledger commit failed without publishing a successful seal.
- A synthetic v1 closed-history fixture exercised generated SHIFT prerequisite parsing and runtime migration. It used a mocked journal read. No historical experiment or retained payload was opened.
- A one-engine generated SHIFT smoke case exercised worker dispatch, all six artifacts, independent reconstruction, v2 sealing, logical fold accounting and sidecar hash rejection. The inventory test verified all 45 source members and rejected an omission.

The initial run passed seven checks and stopped at the pinned inference guard.
This workspace has Python 3.12.14, NumPy 2.3.5 and scikit-learn 1.8.0.
The final smoke test supplies fixed synthetic probabilities at the prediction
boundary when pins are unavailable. The production guard remains intact.
The run establishes replay and telemetry integration only. It does not
establish numeric prediction equivalence or physical platform readiness.

## Remaining prerequisites and stop

ENG should review this delta before any separate physical authorization.
The approved runtime requires Python 3.13.5, NumPy 2.5.5 and scikit-learn
1.9.1, the exact new source export, verified base and platform identities.
The separately authorized generated representative must demonstrate
readable guest service counters and limits, exact QEMU identity and RSS,
sampling coverage, actual headroom, clean detached harvest, ACL recovery
and timely completion within 4 vCPU, 8192 MiB, 4 GiB output and 1800 seconds.
Hold on missing mandatory evidence. Never retry a consumed scope. Empirical
custody, per-scope sizing, release, scientific and embargo gates remain open.

No SentinelX, server execution, privilege change, TASKSTATS, Stage B/C
qualification, guest launch, protected access, fitting, TEST preparation
or merge was performed. No Stage B physical PASS is claimed. CDX stops
at publication.
