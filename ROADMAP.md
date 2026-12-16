# Project Roadmap — Agentic Semantic Communication

**Project:** MSc thesis — Agentic Semantic Communication for Early Degradation Warnings in IIoT  
**Dataset:** NASA C-MAPSS FD001  
**Roadmap owner:** Researcher  
**Coordination roles:** [RES] Research & Methodology · [ENG] Engineering & Experiments · [CDX] Codex  
**Source of truth:** this repository  
**Last reviewed:** 2026-12-16  
**Active V2 coordination branch:** `plnr/fd001-v2-roadmap-reconciliation` (verify branch HEAD before starting a task; this coordination branch is not merged to `main`)

## 1. Purpose and operating rule

This file is the master roadmap. It defines phase order, ownership, dependencies and completion gates. `context/01_STATE.md` is the short live status; `context/02_DECISIONS.md` is the append-only record of approved research decisions; specifications and handoffs contain the detailed work.

The three roles are separate workers, not automatically connected agents. They do not share chat memory or communicate automatically. **GitHub is their shared source of truth.** Every handoff must identify its input commit, deliverable path, findings, unresolved questions and next owner.

One task per chat/session. Read the current repository state before working; never assume a previous prompt or reported commit is still current.

## 2. Role ownership

| Role | Owns | Must not |
|---|---|---|
| **[RES] Research & Methodology** | Research questions, scientific validity, mathematical models, assumptions, loss/objective design, experimental hypotheses, statistical interpretation, academic claims and thesis content | Approve its own unreviewed engineering implementation; invent evidence or tune on held-out engines |
| **[ENG] Engineering & Experiments** | Independent feasibility review, software architecture, interfaces/contracts, data and leakage validation, test strategy, reproducibility, experiment execution QA and technical diagnostics | Make unapproved scientific choices, choose loss weights or change frozen methods |
| **[CDX] Codex** | Repository implementation, Python changes, tests, debugging, reproducible runs and generated technical artifacts under an approved contract | Redesign methodology, alter frozen choices, choose research parameters or silently modify files outside task scope |
| **Researcher** | Final approval of research decisions, preregistration, scope changes and phase gates | Treat a draft, chat answer or unreviewed commit as approved |

RES proposes scientific decisions; ENG challenges technical feasibility; the researcher approves; CDX implements only the approved specification. ENG verifies the implementation. RES evaluates scientific meaning.

## 3. Phase roadmap

Status labels: **DONE** = evidence exists in the repository; **ACTIVE** = current next task; **PENDING** = not yet accepted. A draft or reported result is not completion evidence unless its artifact is present and reviewed.

| Phase | Goal and required deliverable | Owner(s) | Dependency / acceptance gate | Status |
|---|---|---|---|---|
| 0. Workspace and research foundation | Repository scaffold, compressed context, decision log, initial tests, proposal and two-agent architecture specification | [RES] + [ENG] + researcher | Core files exist; frozen choices and role boundaries are documented | **PARTLY DONE** |
| 1. Decision-model engineering review | Independently review `proposal/agent_decision_models_v0.1.md`; deliver `handoffs/ENG_review_agent_decision_models_v0.1.md` with feasibility classifications, interfaces, event sequence, invariants and test requirements | [ENG] | Inspect actual code and tests; no implementation; return scientific questions to RES | **ACTIVE — NEXT** |
| 2. Scientific reconciliation and approval | Resolve ENG findings; revise the mathematical specification; propose any decision-log changes; obtain researcher approval | [RES] + researcher, with [ENG] consultation | No unresolved critical scientific blockers; approved specification and explicit decision record | **PENDING** |
| 3. FD001 data and scoring validation | Validate the real FD001 loader, 100 complete training engines / 20,631 rows, engine-level splits before windowing, first-warning scorer and cycle-count sanity baseline | [CDX] implements; [ENG] verifies; [RES] reviews protocol | Tests pass; leakage checks documented; no held-out tuning; data remains outside Git | **PENDING** |
| 4. Frozen predictor and reference baseline | Validate the single frozen 30-cycle predictor and full-reporting reference on development folds; document calibration/performance and interface | [CDX] + [ENG]; [RES] approves methodology | Predictor interface and engine folds validated; predictor remains identical across all policies | **PENDING** |
| 5. Communication system and policy implementation | Implement packet handling, shared byte/token ledger, baselines, edge and monitor agents, request/reply flow and decision logic exactly as approved | [CDX]; [ENG] supervises technical contract; [RES] answers research questions | Phase 2 approval; implementation contract accepted; unit/integration tests pass | **PENDING** |
| 6. Engineering validation and fairness audit | Verify budget invariants, message directions, alarm semantics, deterministic replay, event ordering, policy fairness, logs and failure handling | [ENG] + [CDX] | Independent tests and audit report; same predictor, encoding, folds and budget settings across comparisons | **PENDING** |
| 7. Preregistration lock | Finalise loss weights, urgency profiles, sender thresholds, packet sizes, budget grid/burst cap, sensitivity window, seeds and analysis plan | [RES] + [ENG] + researcher | Researcher approval; commit completed `experiments/PREREG.md`; tag `prereg-locked` before final held-out runs | **PENDING** |
| 8. Baselines and controlled experiments | Run the approved policy/budget grid on the specified engine folds; save configs, seeds, commit hashes, logs and results | [CDX] executes; [ENG] validates; [RES] oversees design | Reproducible runs; no tuning on held-out engines; deviations logged | **PENDING** |
| 9. Statistical analysis and interpretation | Paired engine-level comparisons, bootstrap uncertainty, timely/premature/late/missed outcomes, actual bytes and request-effect diagnostics | [RES] leads; [ENG] validates | Analysis matches preregistration; limitations and uncertainty reported | **PENDING** |
| 10. Thesis writing and final audit | Write methods, system design, results, discussion and limitations; verify citations, tables, figures and reproducibility package | [RES] + researcher; [ENG] technical review | Claims trace to verified sources and committed results; supervisor/university requirements checked | **PENDING** |

### Parallel work rule

Phase 3 data validation may be prepared independently of the decision-model review only if it does not depend on unresolved agent decisions and does not alter frozen choices. Do not start Phase 5 agent implementation before Phase 2 approval. Do not run final held-out experiments before Phase 7 is locked.

## 4. Frozen research constraints

The following are protected. Any proposed change must be flagged as **FROZEN CHOICE AFFECTED**, explained, approved by the researcher and recorded in `context/02_DECISIONS.md` before implementation:

1. One frozen gradient-boosted predictor estimating failure within 30 cycles; identical across policies.
2. Primary first-warning outcome window: 5–30 cycles; any sensitivity alternative must be fixed before final evaluation.
3. Split by engine ID before generating windows; no window-before-split leakage.
4. True RUL, lifetime and eventual failure cycle are offline labels only, never agent observations or runtime features.
5. Application-level serialized-byte accounting, charging both communication directions.
6. Same packet encoding for equivalent packet types across policies.
7. FD001 training trajectories are the primary run-to-failure evaluation basis; the truncated official test set is not scored as missed warnings.

Placeholder values in configuration files are not approved research parameters.

## 5. Handoff and Git protocol

Every task follows this loop:

1. **Start:** verify `main` HEAD; read `ROADMAP.md`, `context/00_CONTEXT.md`, `context/01_STATE.md`, `context/02_DECISIONS.md` and only the task-specific files.
2. **Work:** stay within the assigned role and named file scope. [CDX] creates a task branch for code changes.
3. **Handoff:** write a concise handoff under `handoffs/` using `context/templates/handoff.md` (or the task-specific handoff format).
4. **Review:** the receiving role checks the artifact against acceptance criteria and records blockers.
5. **State:** rewrite `context/01_STATE.md` to reflect the actual current status; do not append a diary.
6. **Decisions:** append only researcher-approved decisions to `context/02_DECISIONS.md`.
7. **Commit:** use clear prefixes such as `docs:`, `research:`, `eng:`, `code:`, `test:`, `exp:`, `state:`. Link the commit/PR in the handoff.

A role must never claim another role has received, reviewed or approved a handoff unless there is repository evidence.

## 6. Definition of done

A phase is complete only when:
- Its required artifact exists in GitHub.
- The named owner has completed the work.
- Required reviewer/ researcher acceptance is recorded.
- Tests or validation evidence are present where applicable.
- `context/01_STATE.md` and this roadmap agree.
- The next phase's entry conditions are satisfied.

## 7. Current next action

**[ENG]:** independently review `proposal/agent_decision_models_v0.1.md` using `handoffs/RES_to_ENG_agent_decision_models_v0.1.md`. Deliver `handoffs/ENG_review_agent_decision_models_v0.1.md`. Do not code, select research parameters or change frozen choices.

After ENG's review: **[RES] reconciles → researcher approves → [CDX] implements the approved contract → [ENG] verifies.**


---

## 8. TH11x FD001 V2 — active deployment-qualification roadmap (2026-12-16)

**This section is the current operational roadmap for the TH11x FD001 V2 continuation.** The earlier generic phases above are retained as project history and do not override the V2-specific gates below. GitHub branches and commit-bound evidence remain authoritative; a roadmap entry is not itself an acceptance.

### 8.1 Current verified position

| Workstream / gate | Current disposition | Evidence / qualification boundary |
|---|---|---|
| HOLD01–HOLD04 | **CLOSED BY PROJECT OWNER** | Administrative closures remain closed; these do not substitute for ENG technical acceptance or RES formal concurrence. |
| CDX authenticated source transfer | **PASS** | Commit `19130d85134b546e5ec27daa047c35b4ac9fc472`; rancher-server verified all 112 source members and 45 controller-manifest members. |
| Generated maximum-cap carrier runs | **PASS — GENERATED ONLY** | Two host-side runs completed in 12.581 s and 11.049 s with artifact hashes matching local runs. No VM was used. |
| Focused tests / controller regression / Recovery02 | **PASS** | CI run [49865225413](https://github.com/bershaa0/thesis-agentic-semcom/actions/runs/49865225413); 58 subtests and 14 watchdog tests reported in the qualification evidence. |
| Watchdog bundle | **PASS — DISABLED INSTALL / ROLLBACK / GENERATED CLEANUP ONLY** | No production service installed or activated; no actual production scheduler enforcement accepted. |
| Host QEMU/KVM preflight | **PASS — HOST FEASIBILITY ONLY** | On rancher-server, QEMU 8.2.2 and `virt-host-validate qemu` passed hardware virtualization, KVM, cgroup and IOMMU checks as root. Secure-guest support returned WARN/unknown. |
| Libvirt storage pool | **BLOCKED** | Fresh privileged inventory found zero configured pools. `/var/lib/libvirt/images` exists but contains no regular image files. |
| Base image / media / guest runtime bindings | **UNRESOLVED** | No approved base-image digest/build recipe, media/output filesystem, guest path, runtime lock or deployed controller identity is bound. |
| Physical Architecture C maximum-envelope qualification | **NOT RUN / BLOCKED** | No VM was launched; no physical guest memory/disk high-water or co-timed controller/worker/QEMU/host measurement exists. |
| 4-vCPU / 12-GiB / 32-GiB tuple | **NOT ACCEPTED** | Remains a candidate allocation only until ENG review and physical qualification pass. |
| ENG final acceptance / RES formal concurrence | **PENDING** | New independent reviews are required against the current CDX evidence. |
| PREREG lock / SHIFT / TEST | **NOT AUTHORIZED** | Remain separate later gates; no protected workload or outcome access is authorized by this roadmap update. |

Evidence: [CDX Architecture C report](https://github.com/bershaa0/thesis-agentic-semcom/blob/81d578a65fd79362238acfee0182625720c1635d/handoffs/CDX_FD001_V2_architecture_c_qualification.md) · [Evidence manifest](https://github.com/bershaa0/thesis-agentic-semcom/blob/81d578a65fd79362238acfee0182625720c1635d/evidence/cdx/fd001-v2-architecture-qualification/evidence-manifest.json) · [PLNR dependency register](evidence/plnr/fd001-v2-deployment-dependency-register.json).

### 8.2 Next milestone — prepare and qualify a dedicated Architecture C guest

**Milestone owner:** PLNR. **Independent acceptance:** ENG and RES within their separate remits. **Implementation/evidence:** CDX. **Infrastructure changes:** named host/deployment administrator after exact identities and change authority are recorded.

The milestone is complete only when all prerequisites are bound, the candidate can be installed in a disabled/non-startable state with verified rollback, and a generated-only physical maximum-envelope run passes independent review. This is not authorization for protected scientific execution.

| Order | Work item | Owner | Required output / exit condition |
|---|---|---|---|
| A | Bind the Architecture C host identity and named deployment administrator/change record | PLNR + host administrator | Exact host ID, approved host role, responsible administrator and change reference recorded. |
| B | Approve a dedicated libvirt storage pool | Host administrator; PLNR records | Explicit pool name, type, canonical path, filesystem/device identity, ownership/mode, capacity and reserve policy. Do not repurpose or alter Minikube storage. |
| C | Select/build and pin the guest base image | CDX proposes; ENG verifies; PLNR records | Reproducible build recipe, immutable image identity and SHA-256; source provenance and guest OS identity. No unpinned image. |
| D | Bind guest media/output paths and capacity | ENG + host administrator; PLNR records | Exact host and guest paths, filesystem identity, allocation behavior, initial free bytes, output cap and reserve calculation. Require at least 20% disk reserve at every required measurement point. |
| E | Bind guest/controller runtime | CDX prepares; ENG independently verifies | Exact Python/runtime version, virtual environment, dependency lock and installed-package manifest hashes; immutable controller source root and manifest. |
| F | Review the prospective resource-admission contract | ENG; RES rules on scientific admissibility | Verify every cap is explicit and source/schema-bound; guard executes before protected admission; over-cap inputs fail closed without clipping, truncation, sampling, pooling, retries or automatic cap expansion. RES determines whether a formal prospective amendment and renewed researcher adoption are required. |
| G | Qualify disabled deployment bundle and rollback | CDX prepares; ENG accepts | Verify source/dependency closure, ownership/modes, policy hash, runtime, units, global concurrency lock, no retries, per-fold 2,400-second outer deadline, cleanup and durable terminal receipts. Install remains disabled/non-startable. |
| H | Run physical generated-only maximum-envelope qualification | CDX executes after prerequisite binding; ENG witnesses/reviews | Exact pinned pipeline and guest at every declared cap; phase-resolved and simultaneous RAM/disk high-water, host reserve, no OOM, deadline behavior, cleanup/recovery and raw receipt hashes. No protected data or outcomes. |
| I | Independent final decisions | ENG + RES | Separate commit-bound decisions for resource contract, physical 4/12/32 tuple, disabled deployment bundle, installed non-startable configuration and generated-only integration; RES issues its cap-policy/adoption ruling and formal concurrence status. |
| J | PLNR gate reconciliation | PLNR + researcher | Update dependency register and decision package. Consider PREREG lock only after all adopted prerequisites, independent acceptances and any required researcher adoption are satisfied. |

### 8.3 Immediate assignments

- **PLNR:** obtain/bind the approved host role, named deployment administrator/change record, storage-pool identity/path, media/output filesystem and image/runtime owners. Keep the dependency register current. Do not create a pool or download an image merely because host disk capacity is available.
- **ENG — existing branch `eng/fd001-v2-resource-adequacy`:** independently review CDX evidence commit `81d578a65fd79362238acfee0182625720c1635d`, source-transfer commit `19130d85134b546e5ec27daa047c35b4ac9fc472`, policy blob `5208efb8557249c17c652184c0e57c05e1cc7522` and CI run `49865225413`. Publish separate decisions for the cap contract, generated-only carrier, physical tuple, runtime/image binding and watchdog production acceptance. Do not repeat completed synthetic tests.
- **RES — existing branch `res/fd001-v2-registration-finalization`:** publish the narrow ruling on cap-contract admissibility, preservation of the frozen estimand/fold membership, structural over-cap rejection, and whether a formal amendment plus renewed adoption is required. Preserve scientific-merits PASS and HOLD01–HOLD04 closures; do not access protected payloads or outcomes.
- **CDX — existing branch `cdx/fd001-v2-technical-closure`:** preserve exact receipts and hashes; do not rerun the completed source transfer, generated carrier tests or CI suite. Address concrete ENG findings and prepare the reproducible guest/runtime/build bundle after infrastructure identities are approved.
- **Researcher:** only if RES determines that the prospective cap contract substantively amends the adopted supplement, provide the exact prospective adoption required by RES. No duplicate declarations are requested pre-emptively.

### 8.4 Infrastructure observations and non-destructive boundaries

Latest read-only SentinelX inspection of `rancher-server` (host ID `host_1681c0106c31b35e`, agent 0.23.60) established:
- Ubuntu 24.04.5 LTS; QEMU/qemu-img 8.2.2; `/dev/kvm` present and accessible to root.
- `virt-host-validate qemu` passed hardware virtualization, KVM, vhost-net/TUN, cgroup and IOMMU checks; secure-guest capability was WARN/unknown.
- `libvirtd` and `virtlogd` active; `virtqemud` inactive.
- No configured libvirt storage pools.
- `/var/lib/libvirt/images` is an empty directory on the root ext4 filesystem; no regular image files were present at inspection.
- Existing `minikube` domain is shut off; `default` and `mk-minikube` networks exist and are active.

**Do not modify, stop, delete or repurpose the existing Minikube domain or networks.** Do not create a storage pool, download/build an image, install/activate production services, or change host configuration until exact resource identities, ownership and change authority are recorded. Host KVM feasibility and free root-disk capacity do not establish guest qualification.

### 8.5 Explicit stop conditions

- No protected scientific payloads, outcomes, fold execution, SHIFT or TEST during this milestone.
- No clipping, truncation, sampling, pooling, outcome-guided cap selection, retries or automatic cap expansion.
- No promotion of generated-only measurements into empirical five-fold evidence.
- No inference that HOLD01–HOLD04 closure equals ENG acceptance, RES concurrence, PREREG lock or deployment approval.
- No production watchdog acceptance from disabled-install tests or staging configuration alone.
- No main-branch merge until the project’s separate review/merge process authorizes it.

**Next review point:** once the pool, base image, media/output paths and guest/controller runtime are all immutably bound, ENG can issue a physical qualification plan and CDX can execute the generated-only guest maximum-envelope run. Until then, Architecture C remains BLOCKED and the 4/12/32 tuple remains NOT ACCEPTED.


### 8.6 PLNR infrastructure-readiness readback — 2026-12-16 19:36Z

Fresh SentinelX read-only inspection was completed on host `rancher-server` (`host_1681c0106c31b35e`).

**Host identity and operator privileges**
- Ubuntu 24.04.5 LTS, kernel 6.11.0-26-generic, QEMU/qemu-img 8.2.2, x86_64.
- The host account `iot` is UID/GID 1000, belongs to `sudo` and `libvirt`, and `sudo -l -U iot` reports `(ALL : ALL) ALL`.
- Amir previously declared that he operates the `iot` account. This verifies account-level technical privileges, but it does not supply an independently authenticated infrastructure change record or a specific approval to create a pool/download an image.
- Machine identity digest: `499c3dc2365ce33323100ab57b0e29acc5581ea8a3a2b49aea06b6722e0384f7`.

**Storage findings**
- Root filesystem: `/dev/nvme0n1p2`, ext4, 982,240,026,624 bytes total; 684,850,950,144 bytes available at readback.
- `virsh pool-list --all --details`: zero configured pools.
- `/dev/sda` is a WD Green 1TB disk containing unmounted NTFS partitions `/dev/sda2` and `/dev/sda3`; these may contain unrelated data and must not be mounted, formatted or repurposed.
- Existing Minikube domain UUID `847458fb-d482-4dae-ae95-2b08d1343601` is not running. Existing `default` and `mk-minikube` networks must remain untouched.

**Proposed storage design — not approved or created**
- Proposed libvirt directory-pool name: `fd001-v2-architecture-c`.
- Proposed path: `/var/lib/libvirt/images/fd001-v2-architecture-c`.
- Backing filesystem: existing root ext4 on `/dev/nvme0n1p2`; this is logical path isolation, not a separate physical volume.
- Do not set a fixed pool cap until the base image, overlay, input ISO, 32-GiB output disk and all transient copies have measured sizes. Preserve at least 20% free on the entire backing filesystem at every phase.
- Status: **NOT APPROVED / NOT CREATED**. Explicit infrastructure change approval remains required.

**Base-image candidate**
- Candidate: Canonical Ubuntu Server 24.04 LTS amd64 cloud image, artifact `ubuntu-24.04-server-cloudimg-amd64.img`, release snapshot 20261213. Canonical's official release listing reports a 580-MB image and publishes SHA256SUMS plus detached signature files. [Official release listing](https://cloud-images.ubuntu.com/releases/noble/release/).
- Exact SHA-256 from the matching immutable snapshot and detached signature verification are not yet bound. No image was downloaded.
- Candidate only; not approved or pinned.

**Runtime/controller**
- Existing S1/S2 Architecture C templates use Ubuntu 24.04 amd64 and CPython 3.13.5. The wheel ZIP pin in the historical template is `8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105`. These are useful source templates, not automatic FD001 V2 runtime approval.
- The CPython executable hash, wheel bundle provenance, FD001-specific dependency lock, installed package manifest and final deployed controller root remain unresolved.
- CDX's 112 source members and 45 controller-manifest members were verified in its source-transfer qualification. The deployed guest/runtime identity still needs binding.

**Current readiness decision:** host KVM feasibility PASS; account-level iot sudo/libvirt privileges PASS; storage pool NOT APPROVED; base image candidate identified but hash/signature not verified; guest runtime NOT BOUND; Architecture C physical qualification BLOCKED. No host state was changed.

**Next owners:** PLNR obtains the explicit infrastructure change decision and binds storage/image/runtime ownership; CDX supplies a compatible reproducible FD001 V2 guest/runtime bundle; ENG independently reviews resource and watchdog assumptions; RES issues the cap-contract admissibility/amendment ruling. No production service activation, SHIFT, TEST, Minikube modification, or /dev/sda partition operation.


### 8.7 Canonical guest-image provenance completed (metadata-only; 2026-12-16 19:40Z)

PLNR fetched the current official Canonical release `SHA256SUMS` and detached `SHA256SUMS.gpg` in memory only from `https://cloud-images.ubuntu.com/releases/noble/release/`. The host's installed Ubuntu cloud-image keyring verified the detached signature using `gpgv` with exit code 0:
- Signer: `UEC Image Automatic Signing Key <cdimage@ubuntu.com>`
- Fingerprint: `D2EB44626FDDC30B513D5BB71A5D6C4C7DB87C81`
- Signature timestamp: 2026-12-14 20:03:59 +0330
- Signed checksum file Last-Modified: 2026-12-14 16:33:59 GMT
- Candidate artifact: `ubuntu-24.04-server-cloudimg-amd64.img`
- SHA-256 from the verified signed manifest: `ce8aacfc51dca2628edf87901336f21d0443bb9961d8523e727f33d76c2c77e2`

The image itself was NOT downloaded. The signed digest establishes candidate artifact integrity, not project approval, guest compatibility, or resource qualification. The image remains a candidate pending the approved storage path and explicit provisioning decision. See the updated machine-readable dependency register for the complete verification record.


### 8.8 Libvirt storage and guest capability checks — 2026-12-16 19:42Z

A further read-only query of `virsh pool-capabilities`, `virsh domcapabilities --virttype kvm --arch x86_64` and `virsh capabilities` established:
- Directory storage pools are supported.
- qcow2 volumes are supported.
- KVM x86_64 domain is supported; libvirt reports up to 255 vCPUs.
- Host CPU model/vendor: AMD EPYC-Rome; topology 1 socket × 8 cores × 2 threads.
- Candidate machine type: `pc-i440fx-noble-v2`.
- QEMU emulator path reported in the capabilities output: `/usr/bin/qemu-system-i386` (the exact x86_64 emulator path must be bound from domain capabilities, which report `/usr/bin/qemu-system-x86_64`).

These capability queries confirm technical support for the proposed directory-pool/qcow2 approach, but do not authorize or create it. The exact proposed pool remains `fd001-v2-architecture-c` at `/var/lib/libvirt/images/fd001-v2-architecture-c`, NOT APPROVED / NOT CREATED. The 20261213 Canonical amd64 image digest and detached signature are now verified as recorded in Section 8.7; the image itself remains undownloaded.
