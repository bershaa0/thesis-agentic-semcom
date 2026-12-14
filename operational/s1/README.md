# S1 offline VM runbook

This is the bounded software package for the local offline KVM/libvirt design. A separately appointed custodian and an independent ENG auditor must provision the physical host and execute O01–O16 with generated media. Researcher authorization for an exact S1 reserve release is a separate step. The setting file is prospective and the checkout has no empirical runtime profile, data input, signing key or launch authorization.

## Code-only base and local trust

- Use the verified portable source ZIP, SHA-256 file inventory and the pinned CP313 Linux x86-64 wheel bundle on a detached build guest. The approved pinned interpreter is CPython 3.13.5. Run `build_guest_base.sh --authorized-detached-build SOURCE WHEELS SOURCE_SHA256 WHEELS_SHA256 PYTHON` inside the build guest. Use absolute paths. Freeze the exact OS, kernel, firmware, libvirt, QEMU, OpenSSL and tools, interpreter and installed dependencies at the physical audit. Verify that only files in the portable inventory were copied into the code directory. Seal the qcow2 base and record its SHA-256, runtime and code hashes. Use no prior outcome state or secrets in the base.
- Provision a nonroot `s1-worker` with a different UID/GID in each authorized guest identity. Keep the pristine common base immutable. Configure guest UID/GID and public verification materials in the authorized code-only build profile or audited private setup layer before the final overlay hash is frozen. Only verification keys go to the guest. The canonical `/opt/s1/runtime.json` must hold `openssl` as absolute executable and SHA-256, `code` and `runtime` as SHA-256 values, `uid` and `gid` as integers, and `trust` as lists of mode, principal, public DER fingerprint and exact filename in `/opt/s1`. Freeze this confining bootstrap in host audit evidence. Synthetic and empirical trust sets are distinct.
- Configure `/run/s1/input` for exactly the read-only ISO9660 device with `ro,nodev,nosuid,noexec` and `/run/s1/output` for exactly the private ext4 output device with `rw,nodev,nosuid,noexec`. Use fixed device identification and audit the effective mounts. Grant write access only to the nonroot worker's private working directory and output. The guest has no console login, sudo, credentials, NIC or host filesystem/management mount. Enable only the fixed batch service once mounts and identities are verified. Test both successful and failing poweroff behavior.
- Keep the trusted host offline physically and administratively. Keep controller state and staging on encrypted, private storage, with swap encrypted or off, core dumps disabled, no sync, no automount of guest output, and independent signed checkpoints held outside host/guest rollback. Configure audited QEMU identities and MAC/ACL exceptions for only the exact private disks. The controller's interface check cannot attest physical removal or the platform's effective confinement.

## Controller interface and exact placement

Use the importable interfaces in `tools/s1_controller.py` from the custodian's separately authorized fixed wrapper. There is no implicit launch, operator feedback interface, installer for the physical host or guest access to controller functions. The wrapper must use audited absolute tool paths, exact descriptors and a single controller instance. In addition to virsh and qemu-img, the image preparation/harvest interface uses xorriso, mkfs.ext4 and libguestfs guestfish.

1. Prepare five distinct domain UUIDs, worker identities, enforced host identities/MAC labels and private staging paths. Use `build_base_manifest` and `prepare_private_disks`. Seal the clean overlay and output image identities and stage their exact access permissions. Record the fixed template hash and the SHA-256 of the exact approved `virsh domxml-to-native qemu-argv` bytes for each domain. Inspect the translated devices and permissions before signing each descriptor. Precommit all five authorized ID-only schedules, release request hashes and immutable run order before outcomes. Run the independent checkpoint exchange through `ExternalAnchor` on the host. The separately held `OfflineAnchor` helper can sign the checkpointer responses off the host. Host stores only signed checkpoints and acknowledgements from that device. Never copy the independent private key onto the host.
2. Use `precommit_study`, `authorize` and `consume_once` with exact authenticated requests. Empirical mode requires distinct researcher/ENG authorization plus the signed independent operational audit, with all O01–O16 PASS tied to this study/code/runtime and the actual host, custodian and evidence digests. Root paths must be mode 0700 and exact files only. The guest receives no foreign results, audit counters, host timestamps or cross-fold controls.
3. `prepare_input_iso` accepts the precommitted destination and certified payload identity only after anchored consume. It verifies the local package and creates the ISO with its signed receipt, canonical schedule, and the three package members. The authorized `input_hash` is the payload identity from the release. The receipt cannot exist until consume, so a separate signed, anchored ISO seal binds the assembled ISO's exact byte hash before attach. Keep the sealed image read-only and deny any alteration or reuse.
4. `launch_once` checks private paths, disk/backing identity, exact XML, no active guest, and the independent acknowledgement. It burns the one-use launch before invoking local libvirt. Verify the actual QEMU devices, privileges and confinement on the appointed host. Use a single transient domain and no snapshots, consoles, migration, autostart, save/resume or devices outside the allowlist. Retain private local evidence without live sharing.
5. Wait for the fixed batch to power off, then verify shutdown and detachment with `verify_shutdown`. Only enter `harvest_sealed_output` once the guest is expected to be gone. Pass the original authorized configuration, schedule and certified reserve package as `config`, `schedule` and `reserve`. The controller uses guestfish read-only access, validates the v2 scientific result, and seals it only after matching and synchronizing the result, detached manifest and sealed directory. It recomputes scores and replay from the numeric fitted trees and certified reserve. It neither imports guest pickle data nor fits another model. The checked worker boot and the trusted custodian provide fit provenance. Use `shutdown_stopped_run` only with the exact incomplete consumed receipt and matching transient domain UUID. On any failure, record STOP where the signed ledger is consistent, quarantine the ISO/output and overlay, detach/destroy the transient guest under custodian instructions, and notify ENG. For a missed or uncertain anchor, stop with the ledger and quarantine marker in place. Restored checkpoint availability does not clear quarantine. An interrupted authorization cannot be consumed by a restarted controller. Only the exact failed anchored domain can be cleaned after STOP. Never rerun, rebuild, reassign, resume or mint a new run ID. Treat controller restart with an incomplete active run as a crash. Reconcile anchored history and independently witnessed domain launch IDs before any new admission. Terminal aggregation is report-only.

## Independent operational audit

Run `tools/run_s1_operational_checks.py --audit-manifest PATH` from the verified allowlisted source with the pinned offline environment. The runner executes the original S0 synthetic suite and the S1 fixture suite under the source-access guard, and emits the O01–O16 evidence index with each physical status unrun. For each actual approved physical check, independently record the exact commands/procedure, expected and observed evidence, versions, exit status, timestamp, auditor and signed digest of transcripts/logs. Use known generated sentinel files only. Any failure or uncertain result stops further access. O16 is an independent ENG decision after O01–O15 and separate approvals. The generated mock tests establish software behavior in their scope. No physical acceptance is inferred from them.

## Reproduce the portable suite

Download `S1_source.zip`, `S1_source.zip.sha256`, `S1_runtime_manifest.json` and the approved CP313 wheel ZIP. Verify the source checksum and check the wheel archive SHA-256 against the runtime manifest. Run these commands in a new directory on a compatible Linux x86-64 glibc system with CPython 3.13.5. Keep the environment outside the exported source.

```bash
set -euo pipefail
test "$(python3.13 -c 'import platform; print(platform.python_version())')" = 3.13.5
sha256sum -c S1_source.zip.sha256
unzip -q S1_source.zip -d source
unzip -q S0_verification_5fbc74a_wheels_cp313_linux_x86_64.zip -d dependencies
python3.13 -c 'import json; d=json.load(open("S1_runtime_manifest.json")); [print(v["sha256"], " " + v["path"]) for v in d["source_files"]]' > source-files.sha256
(cd source && sha256sum -c ../source-files.sha256)
python3.13 -m venv --without-pip venv
source venv/bin/activate
wheelhouse="$PWD/dependencies/wheels"
export PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
PYTHONPATH="$wheelhouse/pip-25.0.1-py3-none-any.whl" \
  python -m pip --no-cache-dir install --find-links "$wheelhouse" \
    pip==25.0.1 setuptools==80.9.0 wheel==0.45.1
cd source
python -m pip --no-cache-dir install --find-links "$wheelhouse" --no-build-isolation \
  -c handoffs/CDX_phase_2_correction_constraints.txt -e '.[dev]'
python -m pip --no-cache-dir check
python -u tools/run_s1_operational_checks.py --audit-manifest ../audit-index.json
```

The generated `MockLaterStages` demonstration binds the selected original protected plan to the S1 terminal record. It records manifest, fit, artifact, validation, PREREG and shift approvals separately. A one-use shift receipt and exact generated key binding precede signed mock results. All five passing results are required for an immutable seal. Separate ENG and researcher signatures authorize one mock test consumption. These calls are confined to generated evidence.
