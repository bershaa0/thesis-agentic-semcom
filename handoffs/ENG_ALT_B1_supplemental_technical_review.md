# ENG — Alternative B1 supplemental technical review

**Verdict: CONDITIONAL.** Ten input identities independently PASS; static predicate excerpt and accepted S2 construction are consistent. Full researcher attachment bytes are not accessible in this ENG conversation or planning tree; full command/output authentication and execution readiness remain open. No screening or replay was run.

## Evidence and scope
Planning base ceee13aa448d925407a1259fd7d9bd2700631dde; PLNR_ALT_B1_supplemental_source_recovery.md blob 89fde8303f54bfd02225bd9617f8105b1f8e55e5; PLNR_RES_ENG_ALT_B1_supplemental_evidence_assignment.md blob 80f404826e0fa51eb8f2516defb9151e4cebf660; prior source recovery blob 044f9cca4779c57196c63f5c301f63569aa08689. Previous independent ENG preflight d4ea3202717c02adf23756506043a4027c81eeb7, blob ce54bcbc3fad100d487d0f0f035cb02dc663fe6f. Reuse accepted terminal ENG 7c75bb32bae59b1dbbc3f523f9df979885661e95, blob 9d78e53b1bdc6c62b739d9ccd6b9d543c30c29ca and accepted RES f81d9f46a6a6478f031d655731e8d16aafac9296.

The supplied-copy SHA256 identifiers reported by PLNR and researcher are command 4dbab8fd37a7dcad0c5640bd2004461e44a7af0a80bd8dd6a628edc681084ad6 (14384 bytes), output 3efb7bb7e0513fbba7ad64eb094868556bed18f3b39b94f630d6d2a9d4495dde (22283 bytes), canonical result c222e9cd2d75bc02e61d9157e8e8e8fd0784f8f18f19d4a4b90ac6afeb301fdf. The recursive planning tree contains the documentary reports but not the complete attachments. These three hashes are cited, not independently recomputed. The verbatim eligibility function is accessible in the supplement; remaining script behavior is PLNR-attested, except where independently corroborated by accepted source or hashes. Historical Git commit/path, original execution transcript identity and original upload-to-run equality are unavailable. Do not equate reported PASS with a newly witnessed run.

## Static rule and arithmetic review
Let d_e be the paired branch-loss difference for a distinct engine; mu is equal-engine mean and W maximum. The verbatim predicate excerpt is:
- EXP-00: W < 0.
- EXP-01: mu < 0 and W <= 0.
- EXP-02: mu < 0.
- EXP-03a: mu < 0 and W <= Fraction(1,4).
- EXP-03b: mu < 0 and W <= Fraction(1,2).
- EXP-03c: mu < 0 and W <= Fraction(1).

The common support floor is five distinct engines. Exact rational limits avoid floating-point tolerance changes. For a nonempty supported finite vector, W<0 implies mu<0; the nested sequence is EXP-00 subset EXP-01 subset EXP-03a subset EXP-03b subset EXP-03c subset EXP-02. This follows mathematically from predicates, independently of counts. EXP-02 contains no additional ELM objective in the quoted function. PLNR reports Fraction decoding, rejection of duplicate JSON keys/nonfinite constants, distinct-engine checks, serialized mean/max equality, per-record historical B1 Boolean equality and explicit nesting assertions. These full-script checks cannot independently be audited without complete command bytes, including how engine IDs and rationals are decoded, whether exceptions fail closed, and whether assertions can be disabled. Duplicate JSON object keys are distinct from duplicate contrast array entries.

## Accepted source cross-check
Directly retrieved at corrected implementation b91283177a188a1e12e5006ca2a3eab635f8695b:
- src/thesis_lab/b1.py blob 1846e245f94222a7684d5a2bd6b53101e1ee2d1f, lines 150–315: Contrast.average, worst, eligible, Family.choose and summarize_branch_rows. PLNR host SHA256 a26c79450f1b8a958e90d1d473bb30dbe54365ee05d3931b669ef2f057c7ad8d. Construction rejects duplicate engine/cycle/profile branch rows and foreign membership, requires complete declared rows, groups by hierarchy parent/reference and engine, enforces minimum distinct engines, computes equal-engine differences, skips reference action, and stores contrast under (parent, reference, action). Original B1 eligibility exactly W<0. Family.choose visits exact then pooled hierarchy levels, only feasible supported candidates, minimizes mean among eligible at first qualifying level, then immediate bytes and action priority subject to tolerance, else explicit reference fallback. Static alternative predicates alone do not implement this lookup.
- src/thesis_lab/s2_policy.py blob 8daca01e714d5a13c415dfb99a77952c18066fdd, lines 28–60, 98–175: Policy.run calls _replay with _risk_stream; final_families requires certified local OOF engines, iterates two profiles and three matched rates, binds selected config, threshold, sender, codec, cap, rate and request age into reference identity. Each scope has separate deployment and diagnostics families and comparator records. _family_json serializes sorted mapping entries as (key, contrast, average, worst, eligible). Only deployment contrasts belong to reported denominator, not diagnostic contrasts or forecasts or support rows. PLNR reports exactly six scopes and one explicit deployment family per scope; full script selection and rejection behavior remain attachment-dependent.
- src/thesis_lab/s2_workflow.py blob 25ad617dd884176b61e3de9d3d25fe3824ca5796, build_tune_outputs serializes s2-c-estimator-families-v1 with reference_plans and scopes; verify_tune_outputs is prior accepted reconstruction path, not a future no-fit replay adapter.
- src/thesis_lab/policies.py blob 0cc281dcf72edc6c3b70f2302c80a9dd610a8091 (PLNR host SHA256 7799e56591af7d2b7638060d506fab1189530e39d12782b4ac928315aa2754b3), FixedAge: WARN if feasible threshold crossed, else REQUEST if feasible age threshold reached, else WAIT; post_reply warning decision.
- src/thesis_lab/replay.py blob c7c35cf071fbff67801f4ac07e1527f1473b3672, _replay and _risk_stream, existing replay interface identified, not exercised.
- configs/s1_prospective_settings.json blob c1c8b3edc67bf0de134756de31bfcad83cffb0bd: min_branch_engines=5, request_age=5, sender delta=1/5, silence=10; risk/reply >IId, request/alarm >II, config disabled.
- configs/s2_prospective_settings.json blob 47fc07d164da0af5f4adfca3120e5955d6d8292b: matched rates 80/160/320 bytes per 100 cycles; cap and initial 48; ranking tolerance 0; loss vectors A [1,0,2,4], B [1,0,4,8]. Prior accepted selected A=3/4 all folds, B=5/8 folds1,3 and 1/2 folds0,2,4. These are historical settings, not newly chosen exploration parameters. PLNR source recovery also binds scoring.py blob 22fb13f053ce31edf5322a0dc9be0048bf9b55ed and messages.py blob 344295c2c936e1af1453f4e3b59ab0a4db7ce105; reuse their existing acceptance.

## Denominator and key caveat
There are six configuration scopes PER FOLD (A/B × 80/160/320), hence 30 total across five folds, not six total. The same parent/reference/action key can recur across scopes; hierarchy ancestors reuse contributing rows, and distinct feasible deviations can share the same engine/cycle evidence. Outer folds can reuse development engines. The accepted constructor uses a dictionary keyed by parent/reference/action within each family, then serializes sorted entries. Prior byte-exact reconstruction therefore corroborates within-family mapping uniqueness for the exact sealed original artifact, but not global key uniqueness, nonoverlapping support or statistical independence. The supplied assignment says screening reads key without checking its uniqueness; PLNR excerpt does not contain that loop, so this is a reported implementation gap, not an independently witnessed full-script line. A duplicate-key JSON parser cannot catch repeated keys in array entries. For future approved verification, use compound (fold, reference identity, family identity, canonical contrast key), validate unique scope identities, reject repeated compound keys, verify exact configuration coverage and report per-scope record counts. Do not deduplicate across different valid configurations or pool records as independent engine observations. No additional payload parsing or uniqueness computation in this review. Correct label: 4,498 supported deployment contrast records over 30 configuration scopes; not 4,498 unique independent contrasts/engines. Exact count of cross-scope repeated bare keys unknown.

Reported fold counts 940+870+895+854+939=4498. Reported eligible counts EXP-00 0, EXP-01 60, EXP-02 854, EXP-03a 78, EXP-03b 112, EXP-03c 844 satisfy nested cardinalities, not a proof of set inclusion. Earlier accepted RES confirmed original B1 0/4498, 1479 W=0, 3019 W>0; consistent with reported original_b1_reproduced true. Reported harmed eligible contrast counts respectively 0,0,794,18,52,784; these are not counts of distinct harmed engines or actual closed-loop outcomes. No screening rerun or independent raw result JSON parsing.

## Independent live input integrity — PASS 10/10
Host host_1681c0106c31b35e, as iot. Metadata inventory script_job_3ce446ad0041453fb6a21369bed11201 exit0 0.01s located exact fold0–4 sealed paths. Actual hash-only script_job_ac145c10c40e4bf0a075af0b6268bdc0 exit0 0.07s. Exact verification body:
```bash
sudo -n -u iot /bin/bash -s <<'EOF'
set -eu
root=/home/iot/thesis-s2-c-tune
for i in 0 1 2 3 4; do
 for n in sealed.json estimator-families.json; do
  p="$root/fold$i/sealed/$n"
  test "$(realpath -e -- "$p")" = "$p"
  test -f "$p" && test ! -L "$p"
  stat -c '%s %n' -- "$p"
  sha256sum -- "$p"
 done
done
EOF
```
All exact resolved paths matched and were regular non-symlink files. Actual results (paths relative to /home/iot/thesis-s2-c-tune):
| Path | Bytes | Actual SHA256 |
|---|---:|---|
| fold0/sealed/sealed.json |1482|9637cfca30e5ed57ea7474511b952282ee0476981cdeaa19c7f49de8389b6026|
| fold0/sealed/estimator-families.json |11698273|dc7ae7686f8ef579d728e4940e9741baf8fe62a3129da757442017a4eb443816|
| fold1/sealed/sealed.json |1482|4c06b26fb76920a9ed47b42de666a4c6960bdc404db478e2f6c5ab4a7066f573|
| fold1/sealed/estimator-families.json |11407096|c48d4d21f3116d0e1cc654034bd77dfe73e2156668963e0666e5d6cd331712b1|
| fold2/sealed/sealed.json |1482|75eef2016263f8e6b3e047ff0f523348a6d6e1736a298042e3baecbc7bdc3bde|
| fold2/sealed/estimator-families.json |10881449|993367f2b909ff6d93a95c92fcc26cc3a4a0ab6c8697c7ad81940297049bb760|
| fold3/sealed/sealed.json |1482|af51b227b7f33dbdd9035891e8eb0213f1e57e172c52905465ca060704de2f49|
| fold3/sealed/estimator-families.json |11260283|eb7f948d7a42eb87dd64f8d74aaeea19063f1328cd470abbd76f74c013dfde44|
| fold4/sealed/sealed.json |1482|fe84ca3472bb7e5bc721e18306774be1aab89fa6d948e6022fddfb5621a0869a|
| fold4/sealed/estimator-families.json |11241186|f64c19c44ec1b4c6f1938e18e8722f4613452b64eab9825ba64eef0d47ce225a|

All ten match PLNR and previous ENG terminal inventory, including sizes. Reuse prior exact 27-event closed ledger, five seal bindings, 50 byte-exact scientific outputs, 45 freeze bindings and 30 configuration bindings; shared reconstruction 343c7522a5055ae5e9eeaa2ac104212b3c84f6576ffed3b8bbdaf5de2b852b10. This verifies current byte identity against already authenticated terminal seals, not a new ledger parse or full historical replay. No sealed JSON printed/parsed/copied; SHA256 necessarily reads file bytes internally. Realpath/stat checks are point-in-time, not adversarial race-proof confinement. PLNR reports historical command reads only these ten files and checks hashes before/after; without complete script cannot independently verify every open, glob, symlink, import or write path. Historical hash checks alone are not OS access confinement. Actual ENG operations limited to named metadata and hash reads; no model loads, raw PRED, protected data, fits, screening, replay or workers.

## Minimum remaining requirements and gate
1. Make exact researcher command and output bytes available to ENG (read-only attachment or isolated documentary Git artifacts); independently hash both, parse only supplied output (not sealed payloads), recompute canonical result digest and audit full selection/key/engine-ID/rational/read-only logic. Historical original path/commit/run identity remains a disclosed provenance limitation unless recovered. Do not rerun merely to fill that gap.
2. Bind all 30 configuration identities, selected thresholds, hierarchy, reference and family identities to the exact sealed inputs; verify compound keys and coverage in a later authorized scoped review, not by opening payloads now. Do not demand cross-configuration bare-key uniqueness.
3. Identify existing same-fold development-only risk stream and endpoint artifacts (e.g. accepted derived OOF bundles or selected local tune risk streams, with RES deciding exact cohort/estimand); pin hashes, roles, membership digests and complete cycles. OOF evidence used to construct families is not independent validation; distinguish evaluation cohort from construction population. No mixed source extraction or raw PRED reopening. Existing development-derived custody evidence helps but does not authorize the new access boundary.
4. Specify lossless read-only family deserialization/lookup interface and exact candidate adapter changing only eligibility, retaining first supported eligible hierarchy level, feasible actions, ranking/ties, fallback, reference and sender. Do not mutate frozen family or original B1. Establish that previously unvisited states follow existing support/fallback; equal support tables do not imply equal realized lookup counts. Static screening does not supply closed-loop trajectories.
5. Freeze exact replay ordering, codec, budgets, selected config, initial state, policy IDs and deterministic trace schema from previous ENG report; retain PUSH/WAIT/RESPOND edge actions and WARN/WAIT/REQUEST monitor actions, post-reply stage, actual serialized bytes/debits, first warning, loss, lookup and action changes. Verify same exogenous streams, common scope, original control equivalence, exact boundary predicates and tie/fallback on generated fixtures, no-fit/path guards, independent summary reduction. Reuse accepted runtime 93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289; historical physical resource measurements are not new workload ceilings.
6. PLNR consolidate RES and ENG, obtain separate exact researcher authority for isolated implementation/verification and execution as applicable, with input allowlist, output namespace, time/memory/disk ceiling, no writes to official evidence, explicit cleanup and result retrieval. No numerical ceiling chosen without bounded workload. No adoption, retuning, protected access or PREREG/Phase3B.

Previous blockers resolved: reported static rule definitions now available; exact live family/seal identities independently authenticated; original accepted B1/fixed-age code and existing replay interface recovered; historical denominator and strict B1 zero corroborated by accepted evidence. Still open: full uploaded script/output independent identity and audit, historical execution provenance, compound-key screening audit, complete replay adapter/config bindings and authorized isolated development-only inputs. Technical disposition CONDITIONAL, execution BLOCKED until requirements resolved. Official project HOLD unchanged. This publication is documentary only, on a fresh independent ENG branch based on exact supplemental planning HEAD; prior ENG publication preserved.
