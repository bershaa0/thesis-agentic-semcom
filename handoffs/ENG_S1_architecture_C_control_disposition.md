# ENG Architecture C control disposition — 2026-12-03
Source: WRK_SIM_Execution_Review.zip SHA256 bd29d2e4040f476960644683e86fc59b5e8d9f5570e467dc5ad9e59c0b43b4b0; WRK_Control_Disposition_Matrix.csv, exact ID and disposition mapping below (10 physical, 15 infrastructure, 16 audit). Companion contract §§1–5 implements assessment and roadmap steps 1–6. RETAIN means function retained, not old ceremony; REPLACE means prospectively superseded for C only; REMOVE means no C requirement, not a historical PASS. Historical O01–O16 remain NOT_RUN, P-D02–10 locked on old route, B2 UNVERIFIED. No new check executed.

| WRK ID | Disposition | C control/evidence | Residual limitation |
|---|---|---|---|
| P-D01 | REPLACE | §2 guest-only pinned runtime, existing tools | guest provenance/compatibility pending |
| P-D02 | REMOVE | §2 private permissions, ordinary storage | host privilege/disk theft |
| P-D03 | REPLACE | §2 no guest NIC/channels, scoped resources | connected host, contention, MicroStack drift |
| P-D04 | REPLACE | §5 named operator and independent reviewer | no physical witness claim |
| P-D05 | REMOVE | §3 local durable journal outside snapshots | whole-host rollback/rewrite |
| P-D06 | REPLACE | §2 one base/five unique descriptors/default confinement | effective wiring must be checked |
| P-D07 | REPLACE | §3 fixed launcher, consume, harvest | untested faults and operator conduct |
| P-D08 | REPLACE | §4 G1–G4/T1–T3 | narrower actual evidence |
| P-D09 | REPLACE | §4 independent evidence disposition | no signed physical endorsement |
| P-D10 | RETAIN | §5 separate custody and exact batch release | lawful provenance, prior access disclosure |
| I01 | REMOVE | §2 no V3.2 host apply/callback dependency | guest supply chain still checked; old gate not passed |
| I02 | REMOVE | §2 guest CPython 3.13.5 | runtime provenance and libraries |
| I03 | REMOVE | §2 guest no NIC, host online | not air gap |
| I04 | REMOVE | §2 no Docker/MySQL/MicroStack stop | contention and disclosed degradation |
| I05 | REPLACE | §2 unique domain UUIDs, fixed guest UID/default confinement | no host-admin separation |
| I06 | RETAIN | §2 fresh overlays, RO ISO, private output | privileged host can alter images |
| I07 | REMOVE | §3 named approval records and independent review | procedural, not nonrepudiation |
| I08 | REPLACE | §3 versioned C release/header/consume/result | local fabrication possible |
| I09 | REMOVE | §3 local journal and restore-stop | no external rollback defense |
| I10 | REPLACE | §5 local operator and separate reviewer | disclose role overlap and evidence limits |
| I11 | RETAIN | §3 durable unique consume, terminal quarantine | whole-host rollback outside model |
| I12 | REPLACE | §4 historical credit + targeted tests | credit only unaffected paths |
| I13 | REPLACE | §5 technical authority, custody, exact batch clearance | human governance |
| I14 | RETAIN | §§1,5 fixed settings, prior exposure, staged PREREG | public data not independently blinded |
| I15 | RETAIN | §3 complete report rebuild and lineage | host/provenance trusted |
| O01 | REPLACE | G1/G2,T1 runtime and end-to-end generated report | exact target only |
| O02 | REPLACE | T2 five descriptors/two actual guests, per-launch check | unexercised variation |
| O03 | REPLACE | G2,T2 nonroot/mount/sentinel | scoped confinement |
| O04 | REPLACE | T2 effective no NIC/shared channels | connected host |
| O05 | REPLACE | G4,T2 fresh state and sibling sentinel | people/root trusted |
| O06 | REPLACE | G2,T1 exact local header and payload rejection | custody provenance procedural |
| O07 | REPLACE | G1/G2,T1 accepted compiler/direct fits | real feasibility unknown |
| O08 | RETAIN | G2,T2 reserve-only mounts/API and protected denial | lawful construction separate |
| O09 | REPLACE | G2 exact C authority/mode mismatch denial | local approval forgery possible |
| O10 | REPLACE | G3,T3 durable consume/race/actual duplicate deny | host rollback outside guarantee |
| O11 | REPLACE | G3,T3 controlled interruption/quarantine | no physical power-loss/rollback campaign |
| O12 | REPLACE | G4,T2 paired foreign-world + sentinel | trusted humans/host |
| O13 | REPLACE | G4,§5 noninteractive fixed run/report embargo | no proof of ignorance |
| O14 | REMOVE | §3 no real later C path; historical mock evidence retained | later qualification separate |
| O15 | RETAIN | G2/G3,T1 shutdown/RO harvest/full rebuild | privileged tampering possible |
| O16 | REPLACE | §4 one independent actual evidence review | no physical presence claim |

Traceability: P-D rows reference prior physical decision register at d0e8db6ecd21a8b106ca5ea2134b67577f1d6279 and V3.2 acceptance at f47fe71508caf9e9082d6567b12ce9137db8b512. I rows trace to WRK assessment Exact proposed software delta and prior contract E1–E4; O rows trace to prior contract §5 at a2ae4bfe779318035faed7ec7b5be7a9956f9aef, WRK Minimum verification suite and roadmap step 3. Normative §§4.7.2,4.7.6,4.9,14 remain controlling: lawful custody/actual audit and independent review retained, one-use retained, scientific release gates unchanged. No institutional assurance mandate inferred. Historical evidence c41b766701730709a66625b5f71acc2e1443703e remains scoped to accepted software, not new C qualification.
