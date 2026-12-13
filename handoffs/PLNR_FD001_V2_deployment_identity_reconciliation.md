# PLNR — ENG deployment identity reconciliation

ENG commit reviewed: 516fd44f0c5378fb3f8bafc1b1c6a534c2ecaf89
Branch: eng/fd001-v2-resource-adequacy
Disposition: PARTIAL / HOLD.

## Verified source contract

- Architecture C domain naming pattern: s1c-{study}-{run}; concrete UUID is per-fold descriptor value, not a fixed FD001 constant.
- Guest-internal input mount: /run/s1/input (ISO9660, S1_RESERVE).
- Guest-internal output mount: /run/s1/output (ext4, S1_OUTPUT).
- Guest worker unit: s2-trusted.service, installed inside guest image.
- Worker workdir: /var/lib/s1-worker.
- Host-side controller is a Python CLI, not a systemd unit.
- Fixed V2 control root and root-owned decision store are authority/control metadata, not a concrete guest descriptor or permission to traverse protected roots.

## Live result

One read-only SentinelX inspection at 2026-12-13T17:00:19Z, exit 0, 1.19s. No domain matching s1c-{study}-{run}; only unrelated minikube was listed. No concrete UUID/descriptor identity was present in the nonprotected handoff. Therefore no guest XML/resources or guest-internal mounts/worker service could be inspected. Host-namespace absence of guest-internal paths is expected and is not evidence that the guest image lacks them.

External runner/scheduler owner remains unassigned in available records. No deployed config hash or benign timeout proof.

## Corrected interpretation

The previous ENG report overreached by treating guest-internal paths and s2-trusted.service absent from the host namespace as proof of noninstallation. That conclusion is withdrawn. They are guest-internal. No guest existed under the source-defined domain pattern at the inspection snapshot, so their guest state is simply unobservable.

## Next bounded action

Owner: deployment/host administrator (not PLNR absent evidence of operator role).
Provide a sanitized nonprotected identity projection from the already-approved V2 deployment record containing:
- study
- run
- UUID
- descriptor hash
- expected domain name
- expected media/disk paths
- whether guest image is built, domain defined, or not deployed
- named deployment owner and verified private contact route

Do not disclose protected payloads or traverse protected control roots. Once the identity is supplied, ENG performs one targeted read-only libvirt query for exact domain name/UUID, persistent/live XML, attached disk sources and effective vCPU/RAM. If no domain exists, deployment owner clarifies deployment state.

Separately, runner administrator must be identified and provide deployed external scheduler config/revision/hash and benign timeout evidence proving 2400 seconds independently per fold, concurrency=1, retry=0 and no shared 3600-second parent deadline.

## Gates

SentinelX connectivity PASS; host idle RAM snapshot PASS; FD001 deployment identity/domain NOT IDENTIFIED; guest effective resources NOT VERIFIED; guest mounts/service NOT TESTABLE; watchdog NOT VERIFIED; ENG overall HOLD. V1 terminal STOP preserved. No VM/service started, no config modified, no protected access, Q32 repetition, registry, SHIFT, TEST or main merge.