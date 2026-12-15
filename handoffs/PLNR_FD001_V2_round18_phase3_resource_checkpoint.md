# PLNR Round 18 — Phase 3 resource acceptance checkpoint
2026-12-15. Owner directed Phase3 execution and stop at checkpoint. Reopened exact ENG execution package e6120490d5b3787734981b99e2eb41c6144732e2, validator T 5d8d8a39e2d0658c5204638671801111b379ff3a, Q32 disposition 115e3f457c9ec5f92ac71a738c9c1febb62e6054 and Round13 locator disposition. Phase2 declaration 58964f5d2e6f0052982b0a95376d201397005c93 supplies custodian self-identification and coordination route, not actual numeric envelope or independent verification.
## New arithmetic reconciliation
{
  "output": 34359738368,
  "reserve": 6871947674,
  "nominalDiskCeiling": 27487790694,
  "guestMemoryAbsoluteCeiling": 12884901888,
  "q32ObservedGuestMargin": 300855296,
  "q32ObservedGuestMarginPct": 3.612986307730751,
  "q32Output": 4916847440,
  "opaqueCopyPayload": 19137697920,
  "opaqueExcessOverGuestCeiling": 6252796032,
  "nominalDiskCeilingGiB": 25.59999999962747
}
Validator memory_envelope explicitly charges package + upstream + all seven output artifact ceilings + worker-other + guest-OS-other against actual guest MemTotal lower bound <=12 GiB. Consequently even an idealized 12 GiB guest cannot pass this calculator for a scientific output bound >=12 GiB; actual allowable output is strictly smaller. Nominal 25.6 GiB disk payload ceiling before ext4 overhead is not a guest memory ceiling. Opaque 19.137697920 GB copy is a distinct storage stimulus, not a scientific output bound or evidence of guest memory fit. Q32 observed worker margin 300855296 B (~3.61% of observed MemTotal), not a 12 GiB peak prediction. No combining independent workloads. No change to accepted tuple.
## Decision
Retain Round12 live host admission floors and all historical scoped PASS results; no repeated search, CI, Q32 or physical workload. Stage0 NOT RUN: no actual authenticated role-specific aggregate file or independent exact input digest; administrator declaration does not supply these. Stage1/2 NOT ADMITTED. Runtime/base binding and maximum phase/time proof remain outstanding. Newly available custodian coordination route permits requesting authorization for a fresh aggregate-only derivation, but does not establish an approved derivation contract, protected-access authority or independent verifier. Do not invent bounds, use historical digests as new attestations or read protected payloads. Next concrete dependency: custodian authorizes a narrowly scoped non-outcome aggregate derivation by an authorized custodian with independent verifier and approved metadata source; if original records become available reuse instead. No duplicate submission request. No new physical run until authenticated bounds and coverage review.
Phase3 checkpoint: reconciliation complete, acceptance HOLD01 remains open; stop before Phase4 per owner. No protected dispatch, V1 reopening, release, scientific decision or adoption.
