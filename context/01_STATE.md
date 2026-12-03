# STATE — live project status
Updated: 2026-12-03

**Phase:** S1 physical operational preparation documented, conditional on unresolved operational integration and separate approvals. Existing Ubuntu host selected subject to qualification. No physical action authorized or executed.

**Branch:** `eng/s1-physical-operational-preparation`.
**Accepted implementation:** `f7ead82ebe254944482f88f7ef5fd88d1eba0e51`.
**Researcher-accepted independent verification:** `c41b766701730709a66625b5f71acc2e1443703e`.
**Approved contract:** `a2ae4bfe779318035faed7ec7b5be7a9956f9aef`.
**Approved settings:** `5c3c0111bc9f7f826cff660151eba4dcbbce5622`.
**Normative:** `09f81a6b2ad320ec99b3a8c07246a579554eb4c7`.

- S0 closed; S1 bounded software PASS, five findings closed, 175/175 accepted authorized synthetic tests. No reopening.
- [Exact researcher authorization and host selection](../handoffs/researcher_S1_software_acceptance_and_host_selection.md), commit 9284eeacacc5b22e10cfa54a0124af30824c424d.
- [Consolidated procedure](../handoffs/ENG_S1_physical_setup_and_operational_audit_procedure.md), commit 6a46a6a428ddfd578b456056815be20d80570bda.
- [Decision register](../handoffs/ENG_S1_physical_preparation_decision_register.md), commit ca940d4b8cf28dd9c7d62f07ca130d7617977f76.
- Actual O01–O16 NOT_RUN; operational B2 UNVERIFIED; empirical readiness INCONCLUSIVE. Host not qualified, no custodian appointed.
- Next recommended authorization: connected installation only, verify guestfish and side-by-side CPython 3.13.5; no vault or service changes yet. Operational wrapper/manual anchor and generated physical probe integration need separate bounded review/approval; accepted software provides importable interfaces, not turnkey installer/launcher.
- Installation/host config, custody/trust, generated-only audit, independent O16 and subsequent protected custody/exact reserve release are distinct authorization gates.
- No installation, host modification, source changes, deployment, key generation, appointment, actual audit, real FD001 inspection, actual allocation, empirical activation, pilot, PREREG lock, merges or Phase 3B. PREREG unlocked; D-013 dormant.

## P-D01 automation V3 — 2026-12-03
- Researcher approved P-D01 only, including [Option B](../handoffs/researcher_PD01_option_B_authorization.md) (805ef5b444ed9eb364ff0f4f24824e9b5a3b73af): published independent review, explicit two-digest confirmation, exact hash-bound local checks; no cryptographic proof of ENG identity locally. Later custody/anchor crypto unchanged.
- [V3 final independent review](../handoffs/ENG_PD01_automation_v3_independent_review.md) (b12a4f8a70cba25e4a32e33a5fe89d5928a51640): CONDITIONAL PASS; exact archive Thesis_PD01_Automation_v3.zip SHA256 d29dc3ec26330b2c5b66285ef01999f967eda52c9fd32bcf55dd107b41986370. 14/14 checksums, 7/7 Bash syntax, 26/26 supplied tests and 17/17 targeted checks passed. Both V2 parser defects closed; full raw index export and Option B implemented. R01–R07 design closure subject to recorded target gates.
- Release limited now to fresh provisioning, preflight, locally permitted isolated preparation/download and private export. Actual installation NOT_RUN; transaction-specific approval NOT ISSUED. Before apply: signed repository index linkage, prospective service continuity, local policy, actual callback/locking on separately authorized disposable target-equivalent Ubuntu and independent full CPython release fingerprint evidence; then immutable transaction approval and researcher confirmation. Before build actual upstream detached signature/digest; after install exact reconciliation and final verification. No service interruption or reboot.
- P-D02–10 locked, no host modification by ENG, O01–O16 NOT_RUN, B2 UNVERIFIED, empirical readiness INCONCLUSIVE, PREREG unlocked, D-013 dormant; accepted scientific settings/software unchanged.
