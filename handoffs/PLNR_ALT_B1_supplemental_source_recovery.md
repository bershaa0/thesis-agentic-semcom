# PLNR — Alternative B1 supplemental source recovery

**Date:** 2026-12-09  
**Branch:** `exploration/alt-b1-closed-loop-plan`  
**Parent branch HEAD before this note:** `b02c646ec52c481e2011b8cf2d4a9e0cef0b4142`  
**Scope:** Incorporate the researcher-supplied original screening command and output; verify input identities by hash only. This supplements and supersedes the unresolved candidate-definition and input-identity rows in `PLNR_ALT_B1_source_recovery.md`. It does not change official methodology.

## 1. New evidence supplied by researcher

The researcher supplied two artifacts in this conversation:

| Artifact | Size | SHA256 |
|---|---:|---|
| Screening output text containing `BEGIN_EXP_RESULTS` JSON | 22,283 bytes | `3efb7bb7e0513fbba7ad64eb094868556bed18f3b39b94f630d6d2a9d4495dde` |
| Complete read-only Python command | 14,384 bytes | `4dbab8fd37a7dcad0c5640bd2004461e44a7af0a80bd8dd6a628edc681084ad6` |

The Python command identifies its evidence root as:

`/home/iot/thesis-s2-c-tune`

The exact command and output were not present in the planning branch tree before this supplemental note. The command is now available as researcher-supplied source evidence, but its historical original filesystem path, creation timestamp and original Git commit are not established. The upload SHA256 values identify the copies supplied in this conversation, not a historical repository object.

## 2. Exact eligibility rules recovered from the command

The script uses exact `fractions.Fraction` arithmetic. For each contrast, it reads the deployment-family contrast record, extracts distinct engine-level differences (d_e), requires at least five distinct engines, and independently verifies the serialized mean and worst difference:

[
mu = \frac{1}{n}\sum_e d_e,
\qquad
W = \max_e d_e,
\qquad n\geq 5.
]

The exact implementation is:

```python
def eligibility(mean, worst):
    return {
        "EXP-00": worst < 0,
        "EXP-01": mean < 0 and worst <= 0,
        "EXP-02": mean < 0,
        "EXP-03a": mean < 0 and worst <= Fraction(1, 4),
        "EXP-03b": mean < 0 and worst <= Fraction(1, 2),
        "EXP-03c": mean < 0 and worst <= Fraction(1),
    }
```

Therefore the recovered definitions are:

| ID | Rule | Interpretation |
|---|---|---|
| EXP-00 | (W<0) | Original B1; every contributing engine strictly improves. |
| EXP-01 | (mu<0, W\leq0) | Weak Pareto: no engine worsens; at least one strict improvement is implied by the negative mean. |
| EXP-02 | (mu<0) | Mean-only eligibility, subject to the common minimum support of five engines. It does not impose a per-engine harm bound. |
| EXP-03a | (mu<0, W\leq1/4) | Bounded worst-engine deterioration of at most 0.25 loss units. |
| EXP-03b | (mu<0, W\leq1/2) | Bounded worst-engine deterioration of at most 0.50 loss units. |
| EXP-03c | (mu<0, W\leq1) | Bounded worst-engine deterioration of at most 1.00 loss unit. |

**Terminology correction:** The command's code does not implement a separately defined ELM objective or estimator. EXP-02's executable eligibility predicate is simply (mu<0), with the common five-engine support floor. The label “Support-Constrained ELM” should not be interpreted as an additional ELM equation unless another source establishes one.

## 3. What the command authenticates internally

The supplied command:

- Requires exactly six scopes and selects exactly one explicit deployment family per scope.
- Requires at least five distinct engine differences per contrast.
- Recomputes each serialized mean and maximum from engine-level differences and rejects mismatches.
- Reproduces the historical B1 Boolean for every contrast.
- Checks candidate nesting: EXP-00 ⊆ EXP-01 ⊆ EXP-03a ⊆ EXP-03b ⊆ EXP-03c ⊆ EXP-02.
- Uses exact rational arithmetic and rejects duplicate JSON keys and non-finite JSON constants.
- Verifies the five terminal seal hashes, estimator-family hashes and sizes before processing.
- Rechecks the seals and estimator-family hashes after processing.
- Reads only each fold's `sealed/sealed.json` and `sealed/estimator-families.json` for this screening calculation. It does not fit models or replay the closed loop.

This is an executable, source-level definition of the historical screening rules. It does not, by itself, prove the uploaded copy is byte-for-byte the original command that was first run, because no historical script commit/path was supplied.

## 4. Server-side input identity verification

A read-only SHA256 check was run against the exact paths named by the supplied command. All five expected terminal seal hashes and all five reported estimator-family hashes matched.

| Fold | Terminal seal SHA256 | Estimator-family SHA256 | Result |
|---:|---|---|---|
| 0 | `9637cfca30e5ed57ea7474511b952282ee0476981cdeaa19c7f49de8389b6026` | `dc7ae7686f8ef579d728e4940e9741baf8fe62a3129da757442017a4eb443816` | MATCH |
| 1 | `4c06b26fb76920a9ed47b42de666a4c6960bdc404db478e2f6c5ab4a7066f573` | `c48d4d21f3116d0e1cc654034bd77dfe73e2156668963e0666e5d6cd331712b1` | MATCH |
| 2 | `75eef2016263f8e6b3e047ff0f523348a6d6e1736a298042e3baecbc7bdc3bde` | `993367f2b909ff6d93a95c92fcc26cc3a4a0ab6c8697c7ad81940297049bb760` | MATCH |
| 3 | `af51b227b7f33dbdd9035891e8eb0213f1e57e172c52905465ca060704de2f49` | `eb7f948d7a42eb87dd64f8d74aaeea19063f1328cd470abbd76f74c013dfde44` | MATCH |
| 4 | `fe84ca3472bb7e5bc721e18306774be1aab89fa6d948e6022fddfb5621a0869a` | `f64c19c44ec1b4c6f1938e18e8722f4613452b64eab9825ba64eef0d47ce225a` | MATCH |

The check computed file hashes only. It did not print, parse, copy or otherwise expose the sealed evidence payloads.

## 5. Supplied result recovered

The result JSON declares:

- `status: PASS`
- `exploratory_only: true`
- `original_b1_reproduced: true`
- `total_contrasts: 4498`
- `minimum_support: 5`
- Fold contrast counts: 940, 870, 895, 854 and 939.

| Method | Eligible | Rate | Mean difference | Maximum worst difference | Eligible contrasts with engine harm |
|---|---:|---:|---:|---:|---:|
| EXP-00 | 0 | 0.00% | — | — | 0 |
| EXP-01 | 60 | 1.3339% | -0.076007 | 0 | 0 |
| EXP-02 | 854 | 18.9862% | -1.338671 | 2 | 794 |
| EXP-03a | 78 | 1.7341% | -0.313584 | 0.2 | 18 |
| EXP-03b | 112 | 2.4900% | -1.002868 | 0.5 | 52 |
| EXP-03c | 844 | 18.7639% | -1.353940 | 1 | 784 |

Canonical SHA256 of the parsed result JSON serialized with sorted keys and compact separators:

`c222e9cd2d75bc02e61d9157e8e8e8fd0784f8f18f19d4a4b90ac6afeb301fdf`

Important interpretation:
- EXP-01's 60 eligible contrasts have no positive engine differences; all 60 have ties.
- EXP-02 allows engine-level deterioration in 794 of its 854 eligible contrasts.
- EXP-03a/b/c allow engine-level deterioration in 18/78, 52/112 and 784/844 eligible contrasts respectively.
- These are eligibility-screening results, not closed-loop policy outcomes, and the contrasts are not independent samples.

## 6. Reconciliation of the preflight blocker

The prior PLNR recovery report correctly recorded that the command and result had not been located in the repository tree or earlier inspected workspace paths. It did not include the researcher-supplied attachments or inspect the exact `/home/iot/thesis-s2-c-tune` root later identified by the command.

The current evidence resolves the main scientific-definition blocker and verifies the exact fold input identities against the live host.

Remaining provenance limitation:
- The supplied command's historical original file path, Git commit and original execution transcript identity are not known.
- The command has not been rerun as part of this supplemental check.
- The JSON output is researcher-supplied; its internal PASS checks and input identities are corroborated by static inspection and live file hashes, but the original execution event is not independently re-executed here.

## 7. Recommended specialist handoff

RES can now complete the scientific preflight using the recovered exact equations, result and verified input identities. The narrow review should focus on whether the five predicates are scientifically interpretable under the accepted loss scale, whether the five-engine minimum is the intended support constraint, and how to report tolerated per-engine deterioration.

ENG can close the source-identity question for the five fold inputs and review the script's read-only access boundary. Do not repeat the historical screening unless a specific reproducibility discrepancy is identified.

The closed-loop evaluation remains a separate future stage. Eligibility counts do not establish operational benefit. Keep the frozen predictor, thresholds, support constraints, fallback, per-engine deterioration reporting and actual application-byte accounting requirements. No forced deviations, refitting, retuning, protected shift/test access, official methodology adoption or Phase 3B action is authorized by this note.

**Status:** Exact EXP predicates recovered from researcher-supplied command; all 10 fold input hashes verified; historical results corroborated at the artifact/hash level; original command's historical Git provenance remains unavailable. Official project remains HOLD.
