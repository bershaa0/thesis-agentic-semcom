# RES — FD001 Protected-Stage Scientific Contract

**Repository:** `bershaa0/thesis-agentic-semcom`  
**Branch:** `res/fd001-protected-stage-scientific-readiness`  
**Status:** DOCUMENTARY SCIENTIFIC CONTRACT — no implementation or execution authority  
**Official project status:** HOLD; PREREG UNLOCKED; protected SHIFT/TEST access NOT AUTHORIZED; Phase 3B NOT AUTHORIZED.

## 1. Purpose, authority and claim boundary

This contract consolidates the remaining scientific requirements for the official FD001 protected SHIFT and final TEST stages under the already adopted A1+B1 methodology. It is the scientific acceptance interface for the bounded CDX implementation and the unlocked PREREG draft published alongside it.

It does not reopen predictor development, S1, S2-PRED, S2-TUNE, the accepted scientific freeze, or Alternative B1 exploration. It does not activate settings, authorize implementation, release protected data, lock PREREG, authorize a SHIFT run, or clear TEST.

Authority and precedence:
1. Researcher-approved decisions and exact immutable freeze acceptance.
2. Adopted normative specification v0.3.0, especially §§4.7.3–4.7.6, 4.8, 12–14 and D.
3. Approved S1/S2 settings and the accepted S2 scientific/technical contracts and terminal reviews.
4. PLNR's approved R1/R2 resumption roadmap.
5. Historical proposals only where not superseded by the foregoing.

The adopted claim scope is finite FD001 and the specified observed fold-specific systems. It does not establish population skill, statistical familywise guarantees, unseen-engine superiority, refitted-system improvement, industrial deployment safety, maintenance savings or causal maintenance benefit.

The researcher approved R1/R2 documentary resumption only. This contract is documentation, not the separate approval required for CDX implementation or any protected-stage operation.

## 2. Accepted foundation — reused without reopening

| Item | Accepted identity | Operative treatment |
|---|---|---|
| Normative A1+B1 specification | `09f81a6b2ad320ec99b3a8c07246a579554eb4c7` | Governing scientific source |
| Approved S1 settings | `5c3c0111bc9f7f826cff660151eba4dcbbce5622` | Preserve |
| S2 scientific contract | `93d557feee7030af8004ab01f3ede606e14b0e82` | Preserve |
| S2 final tuning addendum | `d96a3e26e7ad6638e3933ecff6f291201901fef1` | Preserve |
| Accepted S2 implementation baseline | `b91283177a188a1e12e5006ca2a3eab635f8695b` | Reuse accepted PRED/TUNE implementation; protected-stage extension still absent |
| ENG S2 implementation contract | `6a94c14faf39d731a12d379a7716c4c6d571f78f` | Reuse accepted boundaries; does not authorize SHIFT/TEST |
| ENG empirical TUNE acceptance | `7c75bb32bae59b1dbbc3f523f9df979885661e95` | Accepted technical evidence |
| RES empirical TUNE acceptance | `f81d9f46a6a6478f031d655731e8d16aafac9296` | Accepted scientific evidence |
| Historical scientific freeze SHA256 | `bf3ca9a55976358930c0248ad749199dcf6bda0d7179f004cc61a17591ec4d72` | Immutable historical freeze acceptance |
| Approved R1/R2 roadmap | `1adc7c5ec3defcd2d6e3c2ee241f9eee485e411a` | Documentary resumption only |
| Central status reference | `d2ca864696590882ebb86d5fd4e9ee71f5bf4074` | HOLD and prior acceptance history |

The accepted S2 scientific freeze contains five frozen-fold artifacts and complete prospective reporting registries. It is not a protected-stage execution clearance. The accepted S2 implementation dispatches PRED/TUNE; it does not yet provide the required empirical SHIFT/TEST execution path.

### 2.1 Frozen scientific values

| Parameter | Frozen value |
|---|---|
| Outer folds | Five, fold IDs 0–4 |
| Per-fold roles | D_pred=40, D_shift=20, D_tune=20, D_test=20 |
| Predictor horizon | Failure within 30 cycles |
| Primary timely window | [5,30], inclusive |
| Profile A loss, P/T/L/M | (1,0,2,4) |
| Profile B loss, P/T/L/M | (1,0,4,8) |
| Communication refill rates | 80, 160, 320 application bytes per 100 cycles |
| Burst cap and initial balance | 48 bytes / 48 bytes |
| Request age | 5 cycles |
| Sender send-on-delta | 1/5 |
| Sender maximum silence | 10 cycles |
| Common packet encoding | risk/reply `>IId` (16 bytes); request/alarm `>II` (8 bytes); config `>II1s` (9 bytes, disabled) |
| Primary B1 eligibility | Exact strict `W < 0` |
| B1 distinct-engine support | At least 5 matched engines |
| B1 fallback | Feasible actual reference action; no forced learned deviation |
| Optional statistical intervals | Not required; none in current approved settings |
| Sensitivity warning windows | None; do not add |

The two urgency profiles are simulated operating assumptions, not empirically elicited maintenance preferences. Communication cost is an application-byte constraint and separate outcome, not a byte-price term added to warning loss.

### 2.2 Frozen profile thresholds

The accepted tune selection procedure used the predeclared two-option grid and exact equal-engine first-warning-loss minimum with anchor-first ties. The accepted selected thresholds are:

| Fold | Profile A | Profile B |
|---|---:|---:|
| 0 | 3/4 | 1/2 |
| 1 | 3/4 | 5/8 |
| 2 | 3/4 | 1/2 |
| 3 | 3/4 | 5/8 |
| 4 | 3/4 | 1/2 |

The candidate grids were A={3/4,7/8} and B={1/2,5/8}; the approved tune procedure evaluated 80 complete reference traces per fold, selected the strict minimum exact equal-engine loss, and used the first/anchor candidate on exact ties. The ten actual selections were strict minima with no ties. These thresholds are frozen. No shift/test outcome may change them.

Periodic reporting remains period 10, starting at cycle 1. Edge-local alarm retains common threshold 3/4 across profiles and no monitor-private profile signal. Full reporting is the separate unconstrained reference at G=1600, K=48, period 1; it is not called budget-matched. Periodic, event and full policies do not pull. The six accepted policy identifiers are `fixed_age`, `decision_aware`, `periodic`, `event`, `edge_alarm`, and `full`.

## 3. Immutable five-fold and protected-plan bindings

The following identities are copied from the accepted A1b confirmation and accepted empirical TUNE scientific/technical records. They are binding references, not permission to open protected payloads.

A1b confirmation SHA256:  
`35c9a2f133739c85b871b09e0da6e7b40f2d51e62ab28ebe8d4f0af182676159`

| Fold | Confirmed manifest SHA256 | TUNE terminal seal SHA256 | Frozen-fold SHA256 | Reporting-registry SHA256 | Opaque protected-plan SHA256 |
|---:|---|---|---|---|---|
| 0 | `3503d56d2572c08b003e527731a594d6758bdf58f0f1fd5a942c15f23848bf81` | `9637cfca30e5ed57ea7474511b952282ee0476981cdeaa19c7f49de8389b6026` | `ed5a69e6c2cc041ad2b3a97e7c7e72c9d8b2b783bf708d28b187f56668f16939` | `a86e6fc67ebf6f092b7dbe90705b4c148a3ca0222b17a2fa243e014f5ff77c0f` | `32baace8b819c3101b6f00e6f8b1a8832f5b09f1d356de2f71ccd2c4b3d7a793` |
| 1 | `84bf4f2ac676a40741c6fcd6b5a5493d8dd2d7fe327347c19326b305cb86b1b5` | `4c06b26fb76920a9ed47b42de666a4c6960bdc404db478e2f6c5ab4a7066f573` | `c16ba2cdb05bd6377dad193cf5e17c028105f935256e921db52d77e2ab41a309` | `c86a38845d3c2d9099a08ac317d2a6b37b467e69f2f05ddba54c4060e1f950fe` | `42c482f9d4224cd59963d59d7d336b3a1b0674c514aa80b0323e07546b8e2501` |
| 2 | `3db29587a549e37c723e1be4e98971b0ae3e5c04353fafe635faea8e5614aea7` | `75eef2016263f8e6b3e047ff0f523348a6d6e1736a298042e3baecbc7bdc3bde` | `68cb76953403e3c2eb08201958dd2b31e6476e938048f7a4e203f3f88c270f24` | `61c7856b752af4d30c3027c546177faa8d4663d9d5728d84c380c439ffb9eab4` | `46dc4b95fffbf8f83568142259748f01c4ae8be9c7abc2e3492f5c3351a67822` |
| 3 | `3c390075cce78f1ac02c842dae08b039ca0ec97ce048b7498601429ae729ce4d` | `af51b227b7f33dbdd9035891e8eb0213f1e57e172c52905465ca060704de2f49` | `bc426b3d360426e32cea8a45cc8c750fd5629269db9d9f5bcef480f42d4cc533` | `62c6ab9c0a05ee9872021e98945a61deb5d1a47a76af6b86a2a06404accfa0cf` | `12b64b0aff41367a641a321af2d64b0b412c1714e04707adab6291cce048ec9b` |
| 4 | `7e1587c13680b9073e8051ed2ad05bd443bfb2a0d38fbec0062a18f79f449f6f` | `fe84ca3472bb7e5bc721e18306774be1aab89fa6d948e6022fddfb5621a0869a` | `c4aba78031c4924c1f432f423c64f15baa913d522304b2f0004c1d7fbfabd0cb` | `9abc2623826b26192f420e9801886a248ce4131f654a5896da60e128c132441b` | `a6553ab77527701bd762acecc91c34317f69277c2c1946fd417b0343ecbd8a2b` |

Global accepted TUNE bindings:
- Study: `empirical-s2-20261207-68d7372`
- Execution result SHA256: `6aa9b5234b96f96288ed41d89c977c4d7649ffb6d086eae4321cdd8bb3a028d5`
- Logical terminal chain SHA256: `b6f910fd4784765f4da22d9de7ec9278a20b86c134f2c035233f99120b4e63ca`
- Reporting registry SHA256: `2526fbf721dd0f5037c51ad098b898935de319d4f819d7c61031c97a47e2dfe7`
- Target SHA256: `4658c03c5c05eeb930e66a78deb61852a9251fed2424ded4094143e2309dc9ff`
- Protocol SHA256: `e1bda190a3d8ddbf945c904f2d79253be5691f36c5f330af1a13f2374a0baf9f`
- Source manifest SHA256: `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30`
- Runtime SHA256: `93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289`
- Platform SHA256: `2e7ebcf5d695d90d0730ad31829bada0196ff703ac41360c24da275bdfaf23b6`

The accepted registry contains 3,984 prospective reporting keys per fold (3,318 SHIFT, 660 TEST, 6 PRED), 19,920 total; 16 compound metric schemas and 12 threshold bindings per fold. These are registry requirements, not protected payload keys. Actual protected engine/cycle keys remain deferred until the corresponding separately authorized release. No raw membership lists or protected artifacts are to be copied into GitHub.

## 4. Scientific role boundaries and stream lineage

Within each fold, the confirmed roles are engine-disjoint:
- (D_{pred}): 40 confirmed predictor-side engines; already used for the accepted final full fit and inner OOF construction.
- (D_{shift}): 20 protected validation engines; not accessed in this assignment.
- (D_{tune}): 20 calibration/threshold-selection engines; already consumed and frozen.
- (D_{test}): 20 final held-out evaluation engines; remain sealed until all SHIFT gates pass and separate TEST clearance is granted.

The accepted S2-PRED construction has five full40 models and ten opposite-inner20 models (15 accepted fit receipts total), complete engine-level OOF streams for 200 fold-engine assignments and 41,533 scored rows. Per-fold OOF row counts are 8,551 / 8,391 / 7,930 / 8,401 / 8,260. Do not fit, rebuild or replace any of these models.

For each SHIFT engine, the protected adapter must generate:
1. (p^{full}_{e,t}) from the exact frozen full40 model for that fold;
2. (p^{cf}_{e,t}) from the deterministically preassigned inner model using the already accepted assignment rule.

Both streams use the same observed sensor rows and aligned engine/cycle keys. The full stream is primary for deployed-policy and four-outcome value-estimator validation. The cross-fit stream is a paired fit-size/state-shift diagnostic and may be scored secondarily. No stream may be re-fit, re-calibrated or retuned on SHIFT.

The full-fit binary climatology comparator is computed only from the same fold's (D_{pred}) training data using the accepted equal-engine training-only event-frequency rule and frozen before SHIFT. It is not recomputed from SHIFT or TEST outcomes. For A1c, full-fit and climatology probabilities must be scored on identical eligible SHIFT keys and identical labels.

Accepted S2 coverage/support settings remain binding: each SHIFT cohort has 20 engines; the approved minimum shift support is 16 distinct engines; prospective coverage requires at least 40 eligible rows, at least 20 rows per target class, both classes, and at least 10 distinct engines represented in each class. The accepted shift influence tolerance is (eta_{shift}=1/8); with 20 complete engines, the maximum single-engine replacement sensitivity is (2/20=1/10leq1/8). This is the previously approved fixed-score sensitivity interpretation, not a population precision guarantee. Original B1 support remains at least five distinct matched engines, with class/bin breadth of five where applicable.

The accepted S2 OOF branch/family, estimator, comparator, policy, selected threshold, fixed continuation, post-reply rule, sender, codec and budget configuration are immutable inputs. SHIFT is not a calibration, tuning, support-repair, bin-selection or model-selection cohort.

## 5. Protected SHIFT protocol: A1c and J2

### 5.1 Essential A1c finite-cohort criterion

For each fold (k=0,ldots,4), and every manifest (D_{shift,k}) engine, use the actual frozen full-fit predictor and the fold's frozen (D_{pred,k})-only equal-engine binary climatology on identical eligible cycle keys.

For engine (e), let (I_{e,k}) be the complete common eligible scoring rows and (y_{e,t}=1{F_e-tleq30}). Define:
[
B^{full}_{e,k}=rac{1}{|I_{e,k}|}sum_{tin I_{e,k}}(p^{full}_{e,t}-y_{e,t})^2,
quad
B^{clim}_{e,k}=rac{1}{|I_{e,k}|}sum_{tin I_{e,k}}(c_k-y_{e,t})^2,
]
[
D_{e,k}=B^{full}_{e,k}-B^{clim}_{e,k},
qquad
widehatDelta_k=rac{1}{|D_{shift,k}|}sum_{ein D_{shift,k}}D_{e,k}.
]

The five folds are five separate finite-cohort contrasts. Each engine contributes once to its fold contrast, with rows averaged within engine before equal-engine aggregation.

**A1c PASS** requires all of:
- exactly the five required fold contrasts are computed;
- every required SHIFT engine is represented once, with complete common eligible rows, finite valid probabilities and nonzero denominators;
- the full predictor and (D_{pred})-only climatology are the exact frozen, hash-bound artifacts;
- every fold has (widehatDelta_k<0), strictly;
- all J2 structural checks and essential measurement integrity pass;
- valid B1 construction/deployment and mandatory reporting are complete.

**A1c FAIL:** any valid fold contrast is zero or positive. There is no tolerance, practical-margin allowance, significance test, pooled rescue or cross-fold average that can rescue a failed fold.

**A1c INCONCLUSIVE / no PASS:** a required score, engine, row pairing, artifact, support or denominator is missing or invalid and the cause does not establish a definitive directional failure. A known structural violation is STRUCTURAL FAIL. No missing-engine deletion, interpolation, extrapolation or repeat validation.

Report each fold's (widehatDelta_k), sign, magnitude, engine count, eligible-row coverage, absolute full-model and climatology Brier scores, and paired engine-level dispersion. A small negative contrast passes the directional criterion; this is a finite-cohort result, not a population skill certificate.

### 5.2 J2 structural acceptance

All of the following are mandatory structural requirements:

1. Exact confirmed immutable five-fold manifest, role membership, exclusion ledger and protected-plan bindings; no role substitution.
2. Lawful fold-local release and access; no foreign fold data, summaries, counts, thresholds, PASS bits or human-mediated feedback.
3. Exact provenance/hash binding of source data, causal target/features, full and inner fit artifacts, OOF/full streams, binary climatology, estimator, branch targets, comparator, policy, continuation, post-reply rule, codec, settings and reporting registry.
4. Complete aligned required streams and finite valid essential A1c probabilities; identical eligible keys for full predictor and climatology.
5. Nonzero decision points in every required policy/profile/stream replay; a zero-decision required replay is a structural stop.
6. Correct executable branch/estimator and instrumentation, fixed continuation and post-reply rule; no future information or protected labels in runtime state.
7. Valid exact feasible-action signatures, matching, reference-action strata and complete B1 family; correct support, strict (W<0) arithmetic, deterministic ranking and feasible reference fallback.
8. Correct event ordering, four-outcome scorer, common packet encoding, shared application-byte accounting in both directions, exact token accrual/burst and feasible actions.
9. All mandatory measurements attempted and truthfully reported with exact cohorts, applicability, denominators, support and missingness reasons.
10. Immutable one-time access/run ledger, terminal closure, output hash/size inventory and no-retry enforcement.

Missing essential instrumentation, malformed/corrupt data, leakage, failed required replay, invalid predictor/comparator/essential score, incorrect bytes/feasibility or invalid B1 execution is a structural failure or unresolved structural validity. Such conditions cannot be relabelled as legitimate unsupported diagnostics.

### 5.3 Mandatory SHIFT diagnostics and reporting

All normative §§4.7.3–4.7.5 measurements remain mandatory descriptive reporting. No demoted diagnostic receives a new hard acceptance tolerance.

| Diagnostic family | Required measurements | Applicability and reporting |
|---|---|---|
| Predictor fit-size / distribution shift | (p^{cf}) vs (p^{full}) on identical engines/cycles; marginal risk summaries; KS; Wasserstein-1; threshold-crossing differences; received-risk-change distributions | Fold × policy × profile × stream as declared; preserve same-key pairing |
| Joint state occupancy | Full finite state grid; exact feasible-action signature; per-engine paired TV and maximum-cell difference; equal-engine mean and maximum; equal-engine aggregate occupancy TV and maximum | Keep absent cells at zero; zero decision points in any required replay is structural stop |
| Four-outcome forecast quality | Full-stream primary multiclass Brier; cross-fit secondary if declared; paired action/profile OOF climatology baseline on same supported rows; four classwise CIL gaps; fixed-bin reliability CE; supported/unsupported bin mass | Report (E_{req}), (E_{score}), (E_{zero}), per-class/bin unique-engine counts and coverage |
| Estimator support and B1 | Exact-cell/parent support; matched rows and distinct engines; family size; exact/pooled/backoff shares; all five lookup statuses; reference-action strata; unsupported occupancy; fallback rates | Preserve exact/pooled-deviation, reference-no-improvement, unsupported-reference-fallback, no-feasible-deviation; equal-engine mean and maximum engine rates |
| Request-value / immediate decision effect | Accepted R3 IB/OC/NV terms and common-support applicability; same-post-transaction-budget pre-choice; actual post-reply choice; full/partial/threshold-fallback/unavailable transitions | Completed-request denominator; no fabricated forecasts or losses |
| Warning and communication | P/T/L/M outcomes, warning loss, timely counts/rates, actual bytes by message kind/direction, push/request/reply/reset/alarm diagnostics | Full trajectory denominator; actual bytes per 100 observed cycles; all declared profiles/rates/policies |

### 5.3.1 Request-value terms and support-aware interpretation (R3)

For monitor state z and balance b, let the no-request baseline be
\[
V_0(z,b)=\min_{a\in\mathcal A_0(z,b)}Q_\theta(z,b,a),
\]
where \(\mathcal A_0\) contains every feasible no-request WARN/WAIT action. Do not redefine this as a supported-subset minimum. REQUEST is feasible only for a nonterminal engine, when no current-cycle push has already delivered the current \(p_t\), and when \(b\geq c_Q+c_R\). Otherwise mask REQUEST; do not assign it a finite value.

For a feasible request, let \(b^-=b-c_Q-c_R\). Use the same fresh current-cycle risk, post-reply rule \(\pi^{post}_\theta\), and continuation \(\mu_\theta\) in paired free/paid branches:
\[
V_{free}(z,b)=\mathbb E_{r^+|z}[\mathcal L_\theta(z^+,b;\pi^{post}_\theta,\mu_\theta)],
\quad
V_{paid}(z,b)=\mathbb E_{r^+|z}[\mathcal L_\theta(z^+,b^-;\pi^{post}_\theta,\mu_\theta)].
\]
The only branch difference is the request/reply debit. Define
\[
IB^{ref}=V_0-V_{free},\quad
OC^{ref}=V_{paid}-V_{free},\quad
NV^{ref}=IB^{ref}-OC^{ref}=V_0-V_{paid}.
\]
\(OC\) is policy-conditional and may be signed; never impose non-negativity or clip it. No separate byte-price term is added.

For support-aware diagnostics, compute full \(V_0\) only when every feasible no-request action has its own forecast on identical matched rows/engines at the first qualifying common hierarchy parent, actual reference-action stratum and exact feasibility signature. If exactly one of two feasible actions is supported, full \(V_0\) is unavailable; a separately labelled supported-subset minimum may be shown but must not replace \(V_0\). If none is supported, \(V_0\) is undefined. A feasible reference REQUEST does not itself supply \(V_0\). Requirements are term-specific: IB needs \(V_0,V_{free}\); OC needs paired \(V_{paid},V_{free}\); NV needs \(V_0,V_{paid}\). Assert \(NV=IB-OC\) only when all terms use the identical common population. These are diagnostics, not additional acceptance gates.

The immediate decision-change diagnostic compares the support-aware pre-choice with the actual fixed post-reply choice, recomputing pre-choice feasibility at the same post-transaction balance. Its denominator is all completed requests. Report full/partial/threshold-fallback/unavailable transitions and coverage; zero transactions is N/A. If any completed diagnostic action is unavailable, the full rate is unresolved; any complete-case rate must be separately labelled with its own denominator. It measures decision change, not guaranteed outcome improvement.

The five mutually exclusive B1 lookup statuses are:
- exact-deviation;
- pooled-deviation (record parent level);
- reference-no-improvement;
- unsupported-reference-fallback;
- no-feasible-deviation.

A legitimate empty family or no eligible candidate under strict B1 is a valid reference-only/null construction. It is not an implementation defect and does not require a learned deviation. It may proceed to final paired TEST only if A1c, all structural checks, mandatory reporting and separate ENG/researcher TEST clearance pass. Invalid/missing family construction is a structural stop.

### 5.4 Legitimate diagnostic unavailability versus structural failure

For each required diagnostic component, retain exact (E_{req}), (E_{score}), (E_{zero}), counts, coverage and reason.

Legitimate diagnostic unavailability includes a genuinely infeasible required branch, unsupported forecast with zero scored entries, an empty supported-bin family (CE is undefined, not zero), zero completed requests (request-effect is N/A), or a legitimately undefined denominator. Report scored-only mass descriptively if defined; do not claim a required-cohort value or PASS where required engines have zero scored entries.

Structural failure includes missing/corrupt instrumentation, malformed or invalid forecasts/data, leakage, missing required feasible branches, broken matching, failed required replay, zero decision points in a required replay, incorrect budget/bytes/feasibility or invalid B1 execution. Do not use "unsupported" or "unavailable" to hide structural defects.

Legitimate diagnostic-only unavailability does not independently fail the revised essential gate if structural integrity and mandatory reporting remain valid. No hard thresholds on demoted diagnostics, no reinstated superseded inferential requirements, and no new veto thresholds.

### 5.5 SHIFT disposition and consequences

| A1c | J2 structure | Mandatory reporting | Result | TEST |
|---|---|---|---|---|
| All five strictly negative | PASS | Complete, truthful | SHIFT scientific PASS | Still requires separate ENG and researcher TEST clearance |
| Any valid fold mean zero/positive | PASS or otherwise valid | Complete | A1c FAIL | Stop before TEST |
| Missing/invalid essential evidence | Otherwise valid | Incomplete/uncertain | INCONCLUSIVE / no PASS | Stop before TEST |
| Any structural failure | FAIL | Any | STRUCTURAL FAIL | Stop before TEST |
| Essential and structure valid; diagnostic genuinely unsupported | PASS | Complete with explicit unavailability | May PASS; no diagnostic veto | Separate TEST clearance still required |

No pooled rescue, refit, retune, rebin, reallocation, candidate search, support/tolerance change, validation tuning, reopening or retry is permitted after SHIFT access. A failed or inconclusive SHIFT run is terminal for this frozen study.

## 6. Final protected TEST protocol

TEST is a separate one-time stage. It may be considered only after:
1. accepted all-five A1c PASS;
2. all J2 structural checks PASS;
3. mandatory reporting complete;
4. valid original B1 construction/deployment/fallback;
5. independent ENG terminal acceptance of SHIFT;
6. separate researcher authorization for TEST release and execution.

The (D_{test}) cohort remains sealed through SHIFT. Its keys, labels, trajectories and outcomes are not exposed during source extraction, implementation, synthetic verification, PREREG drafting or SHIFT.

### 6.1 Frozen comparison suite

Run the exact accepted policy suite, with no candidate changes:

| Policy | Role |
|---|---|
| Fixed-age push–pull | Primary reference for the decision-aware request-policy comparison |
| Decision-aware push–pull | Primary agentic policy |
| Periodic reporting | Simple sender baseline; period 10, start cycle 1 |
| Event-triggered reporting | One-way event sender using frozen delta/silence settings; no pull |
| Edge-local alarm | Edge-issued alarm comparator; common threshold 3/4, no monitor-private profile signal |
| Full reporting | Information-rich reference, period 1, separate G=1600/K=48; not budget-matched |

Retain both approved urgency profiles and all applicable constrained rates G=80/160/320 with K=48 and initial balance 48. Full reporting remains a distinct reference configuration and its actual bytes must be shown. Do not relabel it as budget-matched or duplicate it as independent evidence at each constrained rate.

For the primary fixed-age versus decision-aware contrast, the predictor outputs, edge sender function/settings, packet schema and costs, warning profile, timely window, initial budget, refill, burst cap, event order and engine IDs are shared. The only policy-code difference is monitor request selection. Reply-mediated sender resets and downstream push changes are part of the total interactive-system effect and must be reported, not conditioned away.

Use the frozen fold/profile thresholds exactly as listed in §2.2. The same profile-specific threshold applies across applicable monitor policies, both full/cross-fit diagnostic streams and final TEST. Edge-local alarm retains its separately frozen common 3/4 threshold. Do not retune.

### 6.2 Required TEST outcomes

For every declared engine × policy × profile × applicable budget configuration, report:

1. First-warning category P/T/L/M: premature (>30), timely (5–30 inclusive), late (0–4), missed (no warning).
2. Timely-warning count and rate.
3. Paired timely-warning indicator differences for the primary fixed-age versus decision-aware comparison and all required baseline contrasts.
4. Profile-specific warning loss using A=(1,0,2,4) and B=(1,0,4,8), P/T/L/M order.
5. Actual serialized application bytes, both directions, by message kind and total; actual bytes per 100 observed engine cycles using the full trajectory denominator.
6. Push, request, reply, reset and once-only alarm counts/bytes as mechanism diagnostics.
7. Support, lookup, fallback, action-change and request-effect diagnostics with exact applicability and denominators.
8. Equality and unfavorable results; no cherry-picked best profile or budget.

One held-out contribution is retained per persistent engine ID per configuration. Report paired profiles on each engine. Do not treat repeated profile/rate observations as independent engines. Engine ID is a grouping/pairing key, not a predictor or estimator feature.

### 6.3 Request-effect reporting

For each completed request/reply, recompute the pre-choice at the same post-transaction budget after request and reply debits. Preserve the accepted common-support rule and compare it with the actual fixed post-reply choice.

The denominator is all completed requests. Report full support, partial support, threshold fallback, unavailable transitions and coverage. If there are zero completed transactions, report N/A. If any completed action is unavailable, the full rate is unresolved; a labelled complete-case descriptive rate may be reported with its own denominator, never as the full rate. This measures immediate decision change, not guaranteed outcome improvement.

### 6.4 Statistical interpretation

The primary unit is the persistent engine. All configurations for an engine remain paired and clustered; repeated profiles/rates are not independent observations. Report finite-cohort counts, rates, paired differences and engine-level contributions. Do not add optional bootstrap intervals, sensitivity windows, hypothesis tests or population-level generalization claims under the current approved settings.

The conclusions concern the specified finite FD001 cohorts and frozen systems only. No population skill certification, statistical familywise guarantee, unseen-engine superiority, industrial deployment claim or maintenance benefit is implied.

## 7. Research-question mapping and minimum evidence

The exact thesis research questions in `proposal/proposal.md` are preserved:

- **Primary question:** “When does it pay for a remote monitor to ask an engine for fresh information before issuing a degradation warning?”
- **RQ1:** “How much timely-warning performance is already available from simple senders (periodic reporting, one-way event reporting, and an edge-issued alarm)?”
- **RQ2:** “Does a decision-aware request policy outperform a fixed-age request policy at equal byte cost, or does any refresh mechanism work equally well?”
- **RQ3:** “If the monitor holds information the edge lacks (for example, a different warning-urgency profile), does dialogue then earn its cost?”
- **RQ4:** “What fraction of the agent's requests actually change its immediate decision?”

| Question | Minimum final evidence | Interpretation boundary |
|---|---|---|
| Primary | Paired timely-warning outcomes, P/T/L/M and warning loss, actual bytes, request/reply effects across approved profiles and budgets | Identifies finite-cohort conditions/trade-offs; no universal "pay" threshold |
| RQ1 | Periodic, event and edge-alarm results against fixed-age/full reference, timely rates and actual bytes for applicable profiles/rates | Simple sender baseline performance; no learned-policy superiority requirement |
| RQ2 | Paired decision-aware vs fixed-age on identical engines, same predictor/sender/codec/profile/rate/burst/event order; timely differences, P/T/L/M, warning loss and actual bytes | Compare at the same configured budget, report actual expenditure; do not force equal realized byte totals |
| RQ3 | Both monitor-private profiles paired on every engine; frozen profile-specific thresholds and loss; request/push/reply/byte mechanisms | Evidence about the two simulated urgency profiles, not elicited real operator utility |
| RQ4 | Completed-request R3 immediate decision-change numerator/denominator, support and fallback transition counts | Decision change is not equivalent to better warning outcome or economic value |

Learned-policy superiority is not a scientific success condition. A valid reference-only B1 result, equality, unfavorable differences or a negative A1c/SHIFT result must be reported honestly.

## 8. Consolidated scientific requirement matrix for CDX

This is the minimum protected-stage scientific implementation contract. Reuse accepted S2 predictor, OOF, replay, scoring, B1 and registry definitions rather than rebuilding them.

| ID | Requirement / interface | Reused evidence | Minimum implementation acceptance |
|---|---|---|---|
| CDX-P01 | Admit exact five frozen folds, accepted model/OOF artifacts, settings and opaque protected plans | S2 frozen-fold + manifest + registry hashes in §3 | Wrong fold/hash/role/settings or tampered artifact denied; exact bindings retained |
| CDX-P02 | Bind protected role and one-use release only after lock/clearance | Normative D; accepted S2 one-use semantics | SHIFT/TEST cannot be read, staged or keyed before distinct authorization; consume-before-read; no retry |
| CDX-S01 | Generate same-key (p^{full}) and preassigned (p^{cf}) on SHIFT rows | Accepted 15-fit PRED lineage | Correct model/inner assignment, complete unique keys, finite aligned predictions; no fitting |
| CDX-S02 | Generate frozen D_pred-only binary climatology and A1c paired scores | Normative A1a/A1c | Identical eligible keys/labels, rows averaged within engine, equal-engine fold means, all five signs |
| CDX-S03 | Execute frozen full/cross-fit policy/profile replays and mandatory diagnostics | S2 replay/branch and registry definitions | Exact stream/configuration coverage, no zero-decision required replay, complete instrumentation |
| CDX-S04 | Reuse original B1 family and strict eligibility/fallback | Accepted B1 S2 family | Exact support/matching/feasible signature; exact (W<0); no candidate forced; valid reference fallback |
| CDX-S05 | Report shift, four-outcome, support, fallback, request and communication diagnostics | Normative §§4.7.3–4.7.5, 13; frozen registry | All applicable keys attempted; exact denominator/coverage/reason; no fabricated values |
| CDX-S06 | Produce fold-local immutable SHIFT evidence and terminal aggregate | Normative D and J2 | Exact source/runtime/settings/role/manifest/output hashes, no foreign feedback, one-way terminal result |
| CDX-T01 | Admit TEST only after accepted SHIFT and distinct clearance | Normative D; protected plans | No test key/payload exposure before separate ENG/researcher release |
| CDX-T02 | Execute frozen paired all-policy final evaluation | Normative §§12–13 and approved settings | All six policies, profiles and applicable rates; full reporting separate; exact paired keys |
| CDX-T03 | Report final warning, loss, byte and request effects | Normative §12–13; reporting registry | P/T/L/M, timely, paired loss/timely, actual bytes and R3 diagnostics complete |
| CDX-T04 | Close TEST and preserve finite-cohort interpretation | Normative D and claim boundary | One contribution per engine/configuration; exact terminal ledger; no retry or population claims |

### 8.1 Reuse, adaptations and pending interfaces

**Reuse unchanged:** accepted full40 and opposite-inner20 model artifacts; 15 fit receipts; accepted OOF streams and lineage; D_pred-only binary and action/profile climatology definitions; selected thresholds; four-outcome scorer; state grid and hierarchy; exact feasible signatures; matched rows; distinct-engine support; strict B1 sign/ranking/fallback; fixed continuation/post-reply; codec, token bucket and application-byte accounting; mandatory registry schema.

**Required protected-stage adaptation:** lawful same-fold admission of the accepted frozen artifacts; full and assigned inner model inference on SHIFT; full-fit A1c comparator/score; shift replay/diagnostics; deferred protected key binding; separate one-use SHIFT and TEST release/consume/close; immutable stage outputs; no-feedback terminal aggregation.

**Still pending:** actual protected-stage implementation identity, exact implementation/verification evidence, independent ENG technical clearance, separate PREREG lock decision, one-time SHIFT release and later separate TEST clearance. Do not fabricate an implementation SHA, protected row keys, execution result, or future approval.

## 9. Minimum remaining gates and stop rules

1. **R2 contract publication:** this scientific contract and unlocked PREREG draft, plus ENG's separate technical delta/allowlist/verification contract; PLNR consolidates once.
2. **R3 implementation authority:** separate researcher approval before CDX changes source. Implement only the bounded protected-stage scope.
3. **R3 acceptance:** targeted generated-only tests and independent ENG/RES acceptance; proportional operational qualification for changed paths. Generated fixtures must never impersonate empirical protected data.
4. **R4 freeze/readiness:** exact code/runtime/source/settings/five-fold/frozen-fold/registry/protected-plan/output bindings; technical clearance; complete PREREG; researcher lock approval. Lock is not SHIFT release.
5. **R5 SHIFT:** separate researcher and ENG clearance; one-use exact release; one execution; terminal A1c/J2/B1 review; no retry.
6. **R6 TEST:** only after accepted SHIFT PASS and separate ENG/researcher TEST clearance; one-use final evaluation and independent review.
7. **R7 thesis:** write up the original RQs and finite-cohort results with limitations; supervisor/programme scope confirmation remains outstanding.

A failed/inconclusive essential or structural SHIFT gate stops before TEST. No pooled rescue, refit, retune, rebin, reallocation, candidate search, support/tolerance change, validation tuning, reopening or retry. A negative result is reported, not redesigned around observed protected outcomes.

D-013 remains dormant and unapproved. B2 remains UNVERIFIED. Alternative B1 results remain exploratory and are not adopted. The NO-GO for additional dataset integration remains in force. Phase 3B remains NOT AUTHORIZED.

## 10. Scientific readiness verdict

**CONDITIONAL — documentary scientific requirements are sufficiently specified for PLNR consolidation and a bounded CDX implementation proposal, but protected-stage execution is not ready or authorized.**

The remaining scientific gates are exact and finite: all-five A1c strict-negative validation, J2 structural and mandatory-reporting completion, valid original B1 construction/fallback, and frozen paired TEST after separate clearance. The accepted evidence and settings are reused; no completed investigation is reopened.

**RES STOP.** No source code, tests, protected data, empirical execution, PREREG lock, main merge or Phase 3B authorization occurred in this assignment.
