# ENG — Attempt02 independent terminal disposition

**TERMINAL FAIL confirmed; physical worker/resource qualification NOT ACCEPTED.** Exact CDX terminal `b6750dcb5aaae629d18d61ca14d4f245445c59b2`, PLNR register `8924075922a94f22d1be63fff662b2327d9eca5c`, prior ENG release `82f0792ace05852e09c562aa514657ea2ff19f7a`.

Independent evidence check: all 26 evidence manifest hashes and 20 indexed host artifact byte identities match. Claim/manifest, launch/descriptor, ACL intent/restoration and watchdog terminal receipts cross-bind. PLNR and CDX terminal readbacks match. Actual guest launch/shutdown and partial resource observations accepted as record-bound evidence; guest-side execution/ABI/telemetry and full envelope qualification not demonstrated. Failure at exact harvest: required worker outputs missing. Controller memory reached its fixed cap before workload launch; no demonstrated OOM kill or causation of the missing output. Watchdog failed closed and cleanup/ACL restoration and immutable evidence preservation are supported by the matching terminal records. Fresh independent live readback is pending host connectivity; no assertion of current host state.

## Remaining blockers

- A02-T01: diagnose why generated worker outputs are missing using preserved evidence and targeted offline fixtures; correct startup/output contract without weakening exact harvest or accessing protected inputs. Require validated worker probe, sidecar and runtime/ABI evidence before qualification.
- A02-T02: attribute controller cap saturation, capture memory pressure/event accounting, and demonstrate bounded headroom under unchanged cap. Do not infer guest OOM or expand resources.
- A02-T03: close incomplete QEMU cgroup and lifecycle telemetry; measure validated worker-effective allocation, co-timed memory and physical disk reserve/high-water under the required generated envelope, and demonstrate successful complete lifecycle. Partial smoke evidence is not maximum-envelope qualification.
- Evidence dependency: host connector offline. Fresh read-only independent confirmation of retained claim/evidence, lock, ACLs and cleanup remains pending connectivity. No rerun needed for this readback.

PLNR should reconcile stale top-level qualification summary with correct nested terminal and consumed-grant records. No new release. Attempt02 grant consumed; zero retries. Any future physical invocation would require a distinct candidate and separate explicit authorization. No protected access, SHIFT, TEST, production activation or resource expansion. HOLD01–HOLD04 remain CLOSED.

Detailed independent telemetry/host receipt excluded from repository publication.
