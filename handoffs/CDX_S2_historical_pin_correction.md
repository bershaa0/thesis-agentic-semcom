# CDX S2 historical pin correction

December 7, 2026. **Bounded correction and generated verification complete.** Independent ENG verification and researcher authorization remain prerequisites for resuming empirical preparation. [Central correction authority](https://github.com/bershaa0/thesis-agentic-semcom/blob/1c78b3340d540ec4fc11e554763a5368196bfe3d/context/01_STATE.md#L86)

- Implementation `b91283177a188a1e12e5006ca2a3eab635f8695b` on `cdx/s2-historical-pin-correction`, directly based on `68d7372efc655c523342913d993a1047ade3fc1d`.
- The publication adds this report to the implementation commit. The only other changed paths are `src/thesis_lab/s2_scope.py` and `tests/test_s2_scope.py`.

## Exact correction

The checked-in fold 1 result pin lacked the `e` at character 29. I extracted the 64-character literal independently from the pinned S1 terminal review and checked byte equality against the final S2 contract and both central records. The regression expectation comes from the ENG record. The accepted confirmation bytes and their SHA-256 are preserved. [S1 terminal acceptance](https://github.com/bershaa0/thesis-agentic-semcom/blob/da01a7450db8eabc0d36ae0f0aab34ca1dbe5f2d/handoffs/ENG_S1_empirical_terminal_acceptance.md#L12) · [S2 contract, Section 2](https://github.com/bershaa0/thesis-agentic-semcom/blob/6a94c14faf39d731a12d379a7716c4c6d571f78f/handoffs/ENG_S2_final_implementation_contract.md#L5)

```diff
diff --git a/src/thesis_lab/s2_scope.py b/src/thesis_lab/s2_scope.py
index 820e3cf..10bf011 100644
--- a/src/thesis_lab/s2_scope.py
+++ b/src/thesis_lab/s2_scope.py
@@ -210,7 +210,7 @@ PRODUCTION = HistoricalPins(
          "ccebaa873842ab706f4afd3d685465ede1431222f9bc364ab1f04dbe1b7e679c"),
         ("84bf4f2ac676a40741c6fcd6b5a5493d8dd2d7fe327347c19326b305cb86b1b5",
          "86948c36350b477542c90587f068117c05ee7352596fec346bbfe797dc86f5f4",
-         "d627314d023221b1214e35615fa2fe60befe58722b42f35c229b895ac38805a",
+         "d627314d023221b1214e35615fa2efe60befe58722b42f35c229b895ac38805a",
          "ec41bc0b9faa883d082ef8bc6671f28098b16dcb282df8b1373276d9d10c760e"),
         ("3db29587a549e37c723e1be4e98971b0ae3e5c04353fafe635faea8e5614aea7",
          "7f0aab819b0b44624d9ea648f6942d98b7151b795b952852e66d6d09da5919fd",
```

The independently bound A1b confirmation SHA-256 is `35c9a2f133739c85b871b09e0da6e7b40f2d51e62ab28ebe8d4f0af182676159`. The corrected production pin is the sole source byte change. The tests verify all 29 SHA-256 pins in the compiled historical record. The two independent review references are checked separately as 40-hex Git commit identities. The generated confirmation exercises exact-byte binding and rejects a substituted fold 1 value even with a recomputed confirmation hash. The existing historical fold unit also rejects changed result bytes. E01 and all three E02 cases exercise the existing five-fold admission path with generated records.

## Recorded software verification

- Reviewed source with the corrected test file overlaid in scratch. **3 failed**, as expected. The independent literal, digest-format check and generated confirmation pairing each detected the defect.
- Exact corrected implementation export. **7 passed**, zero failures, skips, deselections or protected-access attempts. `pip check` reported no broken requirements. The seven nodes below are the complete affected run.
- CPython 3.13.5 on Linux x86-64, with the approved CP313 wheel archive and offline constraints. No files outside the allowlisted exports and offline dependency setup were required as test inputs.

### Exact corrected execution

```text
Source commit b91283177a188a1e12e5006ca2a3eab635f8695b
Test commit b91283177a188a1e12e5006ca2a3eab635f8695b
python tools/run_s2_trusted_checks.py --basetemp=/tmp/s2-pin-verify.BAw5Qi/pytest-new tests/test_s2_scope.py::test_s2_production_history_matches_independent_eng_identities tests/test_s2_scope.py::test_s2_production_history_pins_have_canonical_digest_format tests/test_s2_scope.py::test_s2_historical_exact_five_and_reject_replacement tests/test_s2_trusted.py::test_E01_actual_documentary_filename_shape tests/test_s2_trusted.py::test_E02_historical_membership_artifact_mismatch_rejected
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/s2-pin-verify.BAw5Qi/venv/bin/python
rootdir: /tmp/s2-pin-verify.BAw5Qi/new
configfile: pyproject.toml
collecting ... collected 7 items

tests/test_s2_scope.py::test_s2_production_history_matches_independent_eng_identities PASSED [ 14%]
tests/test_s2_scope.py::test_s2_production_history_pins_have_canonical_digest_format PASSED [ 28%]
tests/test_s2_scope.py::test_s2_historical_exact_five_and_reject_replacement PASSED [ 42%]
tests/test_s2_trusted.py::test_E01_actual_documentary_filename_shape PASSED [ 57%]
tests/test_s2_trusted.py::test_E02_historical_membership_artifact_mismatch_rejected[changed] PASSED [ 71%]
tests/test_s2_trusted.py::test_E02_historical_membership_artifact_mismatch_rejected[missing] PASSED [ 85%]
tests/test_s2_trusted.py::test_E02_historical_membership_artifact_mismatch_rejected[terminal] PASSED [100%]

S0 guard: 0 protected access attempts
============================== 7 passed in 1.36s ===============================
Pytest exit 0
```

<details>
<summary>Original source defect reproduction</summary>

```text
Source commit 68d7372efc655c523342913d993a1047ade3fc1d
Test commit b91283177a188a1e12e5006ca2a3eab635f8695b
python tools/run_s2_trusted_checks.py --basetemp=/tmp/s2-pin-verify.BAw5Qi/pytest-old tests/test_s2_scope.py::test_s2_production_history_matches_independent_eng_identities tests/test_s2_scope.py::test_s2_production_history_pins_have_canonical_digest_format tests/test_s2_scope.py::test_s2_historical_exact_five_and_reject_replacement
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/s2-pin-verify.BAw5Qi/venv/bin/python
rootdir: /tmp/s2-pin-verify.BAw5Qi/old
configfile: pyproject.toml
collecting ... collected 3 items

tests/test_s2_scope.py::test_s2_production_history_matches_independent_eng_identities FAILED [ 33%]
tests/test_s2_scope.py::test_s2_production_history_pins_have_canonical_digest_format FAILED [ 66%]
tests/test_s2_scope.py::test_s2_historical_exact_five_and_reject_replacement FAILED [100%]

=================================== FAILURES ===================================
________ test_s2_production_history_matches_independent_eng_identities _________

    def test_s2_production_history_matches_independent_eng_identities():
>       assert PRODUCTION.folds[1][2] == ACCEPTED_FOLD1_RESULT
E       AssertionError: assert 'd627314d023221b1214e35615fa2fe60befe58722b42f35c229b895ac38805a' == 'd627314d023221b1214e35615fa2efe60befe58722b42f35c229b895ac38805a'
E
E         - d627314d023221b1214e35615fa2efe60befe58722b42f35c229b895ac38805a
E         ?                             -
E         + d627314d023221b1214e35615fa2fe60befe58722b42f35c229b895ac38805a

tests/test_s2_scope.py:81: AssertionError
_________ test_s2_production_history_pins_have_canonical_digest_format _________

    def test_s2_production_history_pins_have_canonical_digest_format():
        assert len(PRODUCTION.folds) == len(PRODUCTION.membership) == 5
        assert all(len(fold) == 4 for fold in PRODUCTION.folds)
        named_pins = {name: getattr(PRODUCTION, name) for name in ("confirmation", "registry", "ledger", "terminal")}
        named_pins.update({
            f"fold{n}.{field}": digest
            for n, fold in enumerate(PRODUCTION.folds)
            for field, digest in zip(("manifest", "schedule", "result", "seal"), fold)
        })
        named_pins.update({f"fold{n}.membership": digest for n, digest in enumerate(PRODUCTION.membership)})
        for name, digest in named_pins.items():
>           assert re.fullmatch(r"[0-9a-f]{64}", digest), name
E           AssertionError: fold1.result
E           assert None
E            +  where None = <function fullmatch at 0x7f9466aa3c40>('[0-9a-f]{64}', 'd627314d023221b1214e35615fa2fe60befe58722b42f35c229b895ac38805a')
E            +    where <function fullmatch at 0x7f9466aa3c40> = re.fullmatch

tests/test_s2_scope.py:96: AssertionError
_____________ test_s2_historical_exact_five_and_reject_replacement _____________

    def test_s2_historical_exact_five_and_reject_replacement():
        from types import SimpleNamespace
        from thesis_lab.data import outer_folds
        from thesis_lab.s1_scope import PilotConfig, compile_schedule
        from thesis_lab.s2_scope import HistoricalPins, historical_confirmation, historical_fold

        settings = settings_for_test()
        pilot = PilotConfig("synthetic-audit", "a"*64, "b"*64, settings.inherited)
        original, allocations = [], []
        for fold, outer in enumerate(outer_folds(range(1001, 1101))):
            schedule = compile_schedule(pilot, outer)
            candidate = schedule.candidates[0]
            request = SimpleNamespace(config=pilot.fingerprint, fold=fold, study="generated-s1",
                                      scope=identity(("generated-scope", fold)), data=identity(("generated-reserve", fold)),
                                      schedule=schedule.fingerprint)
            result = canonical({"scope": request.scope, "science": {"selected": 40, "s_plan": "PASS",
                "attempts": [{"p": size, "status": status} for size, status in (
                    (40, "PASS"), (42, "NOT_RUN_FIRST_ADMISSIBLE"), (44, "NOT_RUN_FIRST_ADMISSIBLE"))]}})
            seal = canonical({"scope": request.scope, "selected": 40, "result": sha(result)})
            membership = canonical({"fold": fold, "reserve": schedule.reserve})
            manifest = {"schema": "a1b-selected-manifest-v1", "config": request.config, "fold": fold,
                        "holdout": schedule.holdout, "inner": candidate.inner, "membership": sha(membership),
                        "pilot_excluded": sorted(set(range(1001, 1101))-set(schedule.reserve)), "pilot_pool": schedule.pool,
                        "predictor": candidate.predictor, "reserve": schedule.reserve, "reserve_data": request.data,
                        "schedule": schedule.fingerprint, "scope": request.scope, "seal": sha(seal),
                        "selection_result": sha(result), "shift": candidate.shift.engines, "shift_plan": identity(candidate.shift),
                        "study": request.study, "test": outer.test, "tune": outer.tune}
            raw = canonical(manifest)
            original.append((raw, schedule, request, result, seal, membership))
            allocations.append((sha(raw), schedule.fingerprint, sha(result), sha(seal)))
        confirmation = canonical({"authority": "generated named fixture", "eng": "a"*40, "res": "b"*40,
            "manifests": [{"fold": fold, "manifest": manifest, "schedule": schedule, "result": result,
                           "seal": seal, "counts": {"pred": 40, "shift": 20, "tune": 20, "test": 20}}
                          for fold, (manifest, schedule, result, seal) in enumerate(allocations)],
            "no_fit_authority": True, "no_protected_access_authority": True, "no_reallocation": True,
            "registry": "3"*64, "schema": "a1b-researcher-confirmation-v1", "status": "IRREVERSIBLY_CONFIRMED",
            "study": "generated-s1", "terminal_ledger": "4"*64})
        pins = HistoricalPins(sha(confirmation), "generated-s1", "3"*64, "4"*64, "5"*64,
                              "a"*40, "b"*40, tuple(allocations))
        historical_confirmation(confirmation, pins)
        for k, (raw, schedule, request, result, seal, membership) in enumerate(original):
            assert historical_fold(raw, pins, k, schedule, request, result, seal, membership)["fold"] == k
            if k == 1:
                with pytest.raises(PermissionError):
                    historical_fold(raw, pins, k, schedule, request, result + b"\n", seal, membership)
            other = parse(raw)
            other["predicted"] = other.pop("predictor")
            with pytest.raises(PermissionError):
                historical_fold(canonical(other), pins, k, schedule, request, result, seal, membership)
            other["predictor"] = other.pop("predicted")[::-1]
            substituted = canonical(other)
            changed = (sha(substituted), *pins.folds[k][1:])
            alternative = replace(pins, folds=pins.folds[:k] + (changed,) + pins.folds[k+1:])
            with pytest.raises(PermissionError):
                historical_fold(substituted, alternative, k, schedule, request, result, seal, membership)
        wrong = parse(confirmation)
        wrong["eng"] = "0"*40
        with pytest.raises(PermissionError):
            historical_confirmation(canonical(wrong), replace(pins, confirmation=identity(wrong)))

        # Use the published result digest in an otherwise generated confirmation.
        fixture = parse(confirmation)
        fixture["manifests"][1]["result"] = ACCEPTED_FOLD1_RESULT
        raw = canonical(fixture)
        manifest, schedule, _, seal = pins.folds[1]
        fold1 = (manifest, schedule, PRODUCTION.folds[1][2], seal)
        exact = replace(pins, confirmation=sha(raw), folds=(pins.folds[0], fold1, *pins.folds[2:]))
>       assert historical_confirmation(raw, exact) == fixture
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests/test_s2_scope.py:169:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

raw = b'{"authority":"generated named fixture","eng":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","manifests":[{"counts":{"pre...ONFIRMED","study":"generated-s1","terminal_ledger":"4444444444444444444444444444444444444444444444444444444444444444"}'
pins = HistoricalPins(confirmation='e0bd30fb06a9fc0653c8cc86346d26b1150aa5589f09435198c1dbd99b746cab', study='generated-s1', ...69b956b0589ad01ffca2a1a40a71706f', '3c93576ead520c2a1cdd752b76c4a5caed194258b2775d8fcfbd31c55b96bbed')), membership=())

    def historical_confirmation(raw, pins):
        record = exact_fields(parse_document(raw, pins.confirmation),
                              "authority eng manifests no_fit_authority no_protected_access_authority "
                              "no_reallocation registry res schema status study terminal_ledger")
        expected = {"schema": "a1b-researcher-confirmation-v1", "status": "IRREVERSIBLY_CONFIRMED",
                    "eng": pins.eng, "res": pins.res, "study": pins.study,
                    "registry": pins.registry, "terminal_ledger": pins.ledger}
        if (any(record[k] != value for k, value in expected.items())
                or not isinstance(record["authority"], str) or not record["authority"].strip()
                or any(record[key] is not True for key in ("no_fit_authority", "no_protected_access_authority",
                                                           "no_reallocation"))
                or record["manifests"] != [
            {"fold": k, "manifest": manifest, "schedule": schedule, "result": result, "seal": seal,
             "counts": {"pred": 40, "shift": 20, "tune": 20, "test": 20}}
            for k, (manifest, schedule, result, seal) in enumerate(pins.folds)
        ]):
>           raise PermissionError("unapproved historical confirmation, roles or review evidence")
E           PermissionError: unapproved historical confirmation, roles or review evidence

src/thesis_lab/s2_scope.py:253: PermissionError
S0 guard: 0 protected access attempts
=========================== short test summary info ============================
FAILED tests/test_s2_scope.py::test_s2_production_history_matches_independent_eng_identities - AssertionError: assert 'd627314d023221b1214e35615fa2fe60befe58722b42f35c229b895ac38805a' == 'd627314d023221b1214e35615fa2efe60befe58722b42f35c229b895ac38805a'

  - d627314d023221b1214e35615fa2efe60befe58722b42f35c229b895ac38805a
  ?                             -
  + d627314d023221b1214e35615fa2fe60befe58722b42f35c229b895ac38805a
FAILED tests/test_s2_scope.py::test_s2_production_history_pins_have_canonical_digest_format - AssertionError: fold1.result
assert None
 +  where None = <function fullmatch at 0x7f9466aa3c40>('[0-9a-f]{64}', 'd627314d023221b1214e35615fa2fe60befe58722b42f35c229b895ac38805a')
 +    where <function fullmatch at 0x7f9466aa3c40> = re.fullmatch
FAILED tests/test_s2_scope.py::test_s2_historical_exact_five_and_reject_replacement - PermissionError: unapproved historical confirmation, roles or review evidence
============================== 3 failed in 0.87s ===============================
Pytest exit 1
```

</details>

<details>
<summary>Offline interpreter and dependency transcript</summary>

```text
Python 3.13.5 (main, Aug 10 2026, 12:06:59) [GCC 14.2.0]
Linux x86_64
Looking in links: /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pip-25.0.1-py3-none-any.whl
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/setuptools-80.9.0-py3-none-any.whl
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/wheel-0.45.1-py3-none-any.whl
Installing collected packages: wheel, setuptools, pip
Successfully installed pip-25.0.1 setuptools-80.9.0 wheel-0.45.1
Looking in links: /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels
Obtaining file:///tmp/s2-pin-verify.BAw5Qi/new
  Checking if build backend supports build_editable: started
  Checking if build backend supports build_editable: finished with status 'done'
  Preparing editable metadata (pyproject.toml): started
  Preparing editable metadata (pyproject.toml): finished with status 'done'
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/numpy-2.5.5-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pandas-3.1.1-cp313-cp313-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/scikit_learn-1.9.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pyyaml-6.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/matplotlib-3.11.2-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pytest-9.2.0-py3-none-any.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/contourpy-1.4.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/cycler-0.12.1-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/fonttools-4.69.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/kiwisolver-1.5.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/packaging-26.4-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pillow-13.0.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pyparsing-3.3.3-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/python_dateutil-4.0.0-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/iniconfig-2.3.1-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pluggy-1.7.0-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pygments-2.21.0-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/scipy-1.18.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/joblib-1.6.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/narwhals-2.29.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/threadpoolctl-3.8.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/cloudpickle-3.1.3-py3-none-any.whl (from joblib>=1.4.0->scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/tzdata-2026.6-py2.py3-none-any.whl (from python-dateutil>=2.7->matplotlib->thesis-lab==0.1.0)
Building wheels for collected packages: thesis-lab
  Building editable for thesis-lab (pyproject.toml): started
  Building editable for thesis-lab (pyproject.toml): finished with status 'done'
  Created wheel for thesis-lab: filename=thesis_lab-0.1.0-0.editable-py3-none-any.whl size=1349 sha256=44c350357c96a1c0d00b2a9cb8305f2112b95fd9e054bc5a15fad78d5f2f12e0
  Stored in directory: /tmp/pip-ephem-wheel-cache-k7bstveo/wheels/27/4d/39/56be53c5ca395d52445543c2ed8f874e7d5820587f8a7bc3d9
Successfully built thesis-lab
Installing collected packages: tzdata, threadpoolctl, pyyaml, pyparsing, pygments, pluggy, pillow, packaging, numpy, narwhals, kiwisolver, iniconfig, fonttools, cycler, cloudpickle, scipy, python-dateutil, pytest, joblib, contourpy, scikit-learn, pandas, matplotlib, thesis-lab
Successfully installed cloudpickle-3.1.3 contourpy-1.4.0 cycler-0.12.1 fonttools-4.69.1 iniconfig-2.3.1 joblib-1.6.0 kiwisolver-1.5.1 matplotlib-3.11.2 narwhals-2.29.0 numpy-2.5.5 packaging-26.4 pandas-3.1.1 pillow-13.0.0 pluggy-1.7.0 pygments-2.21.0 pyparsing-3.3.3 pytest-9.2.0 python-dateutil-4.0.0 pyyaml-6.0.4 scikit-learn-1.9.1 scipy-1.18.1 thesis-lab-0.1.0 threadpoolctl-3.8.0 tzdata-2026.6
WARNING: The directory '/home/agent/.cache/pip' or its parent directory is not owned or is not writable by the current user. The cache has been disabled. Check the permissions and owner of that directory. If executing pip with sudo, you should use sudo's -H flag.
No broken requirements found.
WARNING: The directory '/home/agent/.cache/pip' or its parent directory is not owned or is not writable by the current user. The cache has been disabled. Check the permissions and owner of that directory. If executing pip with sudo, you should use sudo's -H flag.
cloudpickle==3.1.3
contourpy==1.4.0
cycler==0.12.1
fonttools==4.69.1
iniconfig==2.3.1
joblib==1.6.0
kiwisolver==1.5.1
matplotlib==3.11.2
narwhals==2.29.0
numpy==2.5.5
packaging==26.4
pandas==3.1.1
pillow==13.0.0
pip==25.0.1
pluggy==1.7.0
Pygments==2.21.0
pyparsing==3.3.3
pytest==9.2.0
python-dateutil==4.0.0
PyYAML==6.0.4
scikit-learn==1.9.1
scipy==1.18.1
setuptools==80.9.0
thesis-lab==0.1.0
threadpoolctl==3.8.0
tzdata==2026.6
wheel==0.45.1
```

```text
Python 3.13.5 (main, Aug 10 2026, 12:06:59) [GCC 14.2.0]
Linux x86_64
Looking in links: /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pip-25.0.1-py3-none-any.whl
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/setuptools-80.9.0-py3-none-any.whl
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/wheel-0.45.1-py3-none-any.whl
Installing collected packages: wheel, setuptools, pip
Successfully installed pip-25.0.1 setuptools-80.9.0 wheel-0.45.1
Looking in links: /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels
Obtaining file:///tmp/s2-pin-verify.BAw5Qi/new
  Checking if build backend supports build_editable: started
  Checking if build backend supports build_editable: finished with status 'done'
  Preparing editable metadata (pyproject.toml): started
  Preparing editable metadata (pyproject.toml): finished with status 'done'
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/numpy-2.5.5-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pandas-3.1.1-cp313-cp313-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/scikit_learn-1.9.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pyyaml-6.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/matplotlib-3.11.2-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/contourpy-1.4.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/cycler-0.12.1-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/fonttools-4.69.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/kiwisolver-1.5.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/packaging-26.4-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pillow-13.0.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/pyparsing-3.3.3-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/python_dateutil-4.0.0-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/scipy-1.18.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/joblib-1.6.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/narwhals-2.29.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/threadpoolctl-3.8.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/cloudpickle-3.1.3-py3-none-any.whl (from joblib>=1.4.0->scikit-learn->thesis-lab==0.1.0)
Processing /tmp/s2-pin-verify.BAw5Qi/wheelhouse/wheels/tzdata-2026.6-py2.py3-none-any.whl (from python-dateutil>=2.7->matplotlib->thesis-lab==0.1.0)
Building wheels for collected packages: thesis-lab
  Building editable for thesis-lab (pyproject.toml): started
  Building editable for thesis-lab (pyproject.toml): finished with status 'done'
  Created wheel for thesis-lab: filename=thesis_lab-0.1.0-0.editable-py3-none-any.whl size=1349 sha256=77648e6cac87a81e3b6982b75294b8f3848e0058741b3d67f30887af6eca3094
  Stored in directory: /tmp/pip-ephem-wheel-cache-iokfx7jv/wheels/27/4d/39/56be53c5ca395d52445543c2ed8f874e7d5820587f8a7bc3d9
Successfully built thesis-lab
Installing collected packages: tzdata, threadpoolctl, pyyaml, pyparsing, pillow, packaging, numpy, narwhals, kiwisolver, fonttools, cycler, cloudpickle, scipy, python-dateutil, joblib, contourpy, scikit-learn, pandas, matplotlib, thesis-lab
Successfully installed cloudpickle-3.1.3 contourpy-1.4.0 cycler-0.12.1 fonttools-4.69.1 joblib-1.6.0 kiwisolver-1.5.1 matplotlib-3.11.2 narwhals-2.29.0 numpy-2.5.5 packaging-26.4 pandas-3.1.1 pillow-13.0.0 pyparsing-3.3.3 python-dateutil-4.0.0 pyyaml-6.0.4 scikit-learn-1.9.1 scipy-1.18.1 thesis-lab-0.1.0 threadpoolctl-3.8.0 tzdata-2026.6
WARNING: The directory '/home/agent/.cache/pip' or its parent directory is not owned or is not writable by the current user. The cache has been disabled. Check the permissions and owner of that directory. If executing pip with sudo, you should use sudo's -H flag.
No broken requirements found.
WARNING: The directory '/home/agent/.cache/pip' or its parent directory is not owned or is not writable by the current user. The cache has been disabled. Check the permissions and owner of that directory. If executing pip with sudo, you should use sudo's -H flag.
cloudpickle==3.1.3
contourpy==1.4.0
cycler==0.12.1
fonttools==4.69.1
joblib==1.6.0
kiwisolver==1.5.1
matplotlib==3.11.2
narwhals==2.29.0
numpy==2.5.5
packaging==26.4
pandas==3.1.1
pillow==13.0.0
pip==25.0.1
pyparsing==3.3.3
python-dateutil==4.0.0
PyYAML==6.0.4
scikit-learn==1.9.1
scipy==1.18.1
setuptools==80.9.0
thesis-lab==0.1.0
threadpoolctl==3.8.0
tzdata==2026.6
wheel==0.45.1
```

</details>

## Source manifest and runtime reconciliation

| Binding | Prior SHA-256 | Corrected SHA-256 |
|---|---|---|
| `src/thesis_lab/s2_scope.py` | `556eeb45712ef6a67fbf77ad27400900732feee1b7c59511275e056638c7f372` | `9f42b091cccea791c86f2685bad679fe19ba9048c0d529a663cd0055c194807b` |
| 43-member `source.sha256` / `runtime.code` | `8afa686a5a1556e8fea4ab19470f75a1f68d253df6828a430c241a07f3b87164` | `fab872469bc7be04d7f80c05a228b8b381857c0a9fde03325504032b7e773b30` |
| Canonical `runtime.json` | `001b27ec55710ddf67190ed45001be2fa9f03383ce9137ae732d2c9e8632dcc1` | `93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289` (offline projection) |

All 43 corrected entries passed `sha256sum -c`. The prior manifest matched the recorded guest-source digest, and its sole changed entry was `s2_scope.py`. The runtime projection used the builder’s pinned production dependency profile. It reproduced the documented q02 runtime digest before replacing `runtime.code` with the corrected source-manifest digest. The pure verifier accepted the corrected pairing and rejected the previous runtime with the corrected manifest. Settings, dependencies, Python, wheel bundle, UID/GID, OS label, mount policy and worker instrumentation are unaffected by the source edit. [Architecture C runtime and manifest binding](https://github.com/bershaa0/thesis-agentic-semcom/blob/b91283177a188a1e12e5006ca2a3eab635f8695b/tools/run_s2_trusted.py#L22) · [Prior q02 runtime and base identities](https://github.com/bershaa0/thesis-agentic-semcom/blob/1c78b3340d540ec4fc11e554763a5368196bfe3d/context/01_STATE.md#L58)

```text
Pure verifier accepted corrected manifest/runtime and rejected old runtime with corrected manifest.
Prior documentary runtime SHA-256 001b27ec55710ddf67190ed45001be2fa9f03383ce9137ae732d2c9e8632dcc1
Corrected runtime projection SHA-256 93003010cf7409b6f63789a08a1a9dfc1655360c7bbe8f3625d7ad115711f289
Unchanged settings fingerprint ce16595480fca37de3a68105382bab8c9513f382fe2b0a3c735b9523f2d800a9
Unchanged dependency inventory hash 446b254434205e077af6222c0475279dfe789239fa839c5c813d6c43a2fe598c
```

For ENG's documentary review, both controller and guest must use the corrected source manifest and canonical runtime. Under separate authority, preserve the qualified base and prior artifacts as historical evidence, use a copy of the qualified code-only base, retain its instrumentation, and verify any refreshed base as a new image identity. Reconcile dependent descriptors, requests and target/registry/approval identities to the new code/runtime and base before any operational release. The image digest and future scope and approval digests require their own artifacts. This assignment computed only the offline source and runtime identities.

## Retained evidence and limits

The preceding S2 independent software review, generated qualification and historical S1 evidence retain their original pins and scope. No broader regression or guest qualification was rerun. No actual historical confirmation, membership or empirical file was read. The separate independent ENG review owns the narrowly authorized read-only production admission check and the documentary reconciliation. Empirical preparation remains stopped pending independent verification and exact researcher activation authority. [Central verification boundary](https://github.com/bershaa0/thesis-agentic-semcom/blob/1c78b3340d540ec4fc11e554763a5368196bfe3d/context/01_STATE.md#L88)

<details>
<summary>Reproduction script and exact test selection</summary>

Set `APPROVED_WHEEL_ZIP` to the approved offline archive and run from the repository with CPython 3.13.5 available. The script creates disposable scratch directories and has no physical or guest execution entry point.

```bash
set -euo pipefail
export LC_ALL=C.UTF-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
export PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
old=68d7372efc655c523342913d993a1047ade3fc1d
new=b91283177a188a1e12e5006ca2a3eab635f8695b
out=$(mktemp -d /tmp/s2-pin-verify.XXXXXX)
printf '%s\n' "$out"
code_paths=(pyproject.toml src/thesis_lab configs/s1_prospective_settings.json configs/s2_prospective_settings.json
    handoffs/CDX_phase_2_correction_constraints.txt tools/run_s1_pilot.py tools/run_s1_trusted.py
    tools/s1_controller.py tools/s1_trusted_controller.py tools/run_s2_trusted.py
    tools/s2_trusted_controller.py operational/s1/architecture_c operational/s2/architecture_c)
test_paths=(tools/run_s0_checks.py tools/run_s2_trusted_checks.py tests/test_s1_scope.py
    tests/test_s1_trusted.py tests/test_s2_scope.py tests/test_s2_trusted.py)
for entry in old new; do
    rev=${!entry}
    mkdir "$out/$entry"
    git archive "$rev" -- "${code_paths[@]}" "${test_paths[@]}" | tar -xf - -C "$out/$entry"
    git ls-tree -r --name-only "$rev" -- "${code_paths[@]}" | LC_ALL=C sort > "$out/$entry.paths"
    test "$(wc -l < "$out/$entry.paths")" -eq 43
    (cd "$out/$entry" && xargs -d '\n' sha256sum < "$out/$entry.paths") > "$out/$entry.sha256"
done
cmp "$out/old.paths" "$out/new.paths"
[[ $(sha256sum "$out/old.sha256" | cut -d ' ' -f1) == 8afa686a5a1556e8fea4ab19470f75a1f68d253df6828a430c241a07f3b87164 ]]
code_set=$(diff -U0 "$out/old.sha256" "$out/new.sha256" | awk '/^[-+][0-9a-f]/{print $2}' | sort -u) || test "$?" -eq 1
[[ "$code_set" == src/thesis_lab/s2_scope.py ]]
{
    sha256sum "$out/"{old,new}.sha256
    for entry in old new; do rg '  src/thesis_lab/s2_scope.py$' "$out/$entry.sha256"; done
    cd "$out/new"
    sha256sum -c "$out/new.sha256"
} > "$out/source.txt"

wheel_zip=${APPROVED_WHEEL_ZIP:?path to the approved offline archive}
[[ $(sha256sum "$wheel_zip" | cut -d ' ' -f1) == 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105 ]]
unzip -q "$wheel_zip" -d "$out/wheelhouse"
wheel_dir="$out/wheelhouse/wheels"
install_profile() (
    name=$1
    target=$2
    python3.13 -m venv --without-pip "$out/$name"
    source "$out/$name/bin/activate"
    python -VV
    uname -sm
    PYTHONPATH="$wheel_dir/pip-25.0.1-py3-none-any.whl" python -m pip --no-cache-dir install --find-links "$wheel_dir" pip==25.0.1 setuptools==80.9.0 wheel==0.45.1
    cd "$out/new"
    python -m pip --no-cache-dir install --find-links "$wheel_dir" --no-build-isolation -c handoffs/CDX_phase_2_correction_constraints.txt -e "$target"
    python -m pip check
    python -m pip list --format=freeze
)
install_profile venv '.[dev]' > "$out/environment.txt" 2>&1
source "$out/venv/bin/activate"

scope_nodes=(tests/test_s2_scope.py::test_s2_production_history_matches_independent_eng_identities
    tests/test_s2_scope.py::test_s2_production_history_pins_have_canonical_digest_format
    tests/test_s2_scope.py::test_s2_historical_exact_five_and_reject_replacement)
custody_nodes=(tests/test_s2_trusted.py::test_E01_actual_documentary_filename_shape
    tests/test_s2_trusted.py::test_E02_historical_membership_artifact_mismatch_rejected)
run_checks() {
    local entry=$1 source_commit=$2 test_commit=$3
    shift 3
    (
        cd "$out/$entry"
        export PYTHONPATH="$PWD/src:$PWD/tools"
        python -c 'from pathlib import Path; import thesis_lab; assert Path(thesis_lab.__file__).resolve().is_relative_to(Path.cwd()/"src")'
        printf 'Source commit %s\nTest commit %s\n' "$source_commit" "$test_commit"
        printf '%q ' python tools/run_s2_trusted_checks.py "--basetemp=$out/pytest-$entry" "$@"
        printf '\n'
        local status=0
        python tools/run_s2_trusted_checks.py "--basetemp=$out/pytest-$entry" "$@" || status=$?
        printf 'Pytest exit %s\n' "$status"
        exit "$status"
    ) > "$out/$entry.txt" 2>&1
}
cp "$out/new/tests/test_s2_scope.py" "$out/old/tests/test_s2_scope.py"
status=0
run_checks old "$old" "$new" "${scope_nodes[@]}" || status=$?
test "$status" -eq 1
rg -q '3 failed in' "$out/old.txt"
run_checks new "$new" "$new" "${scope_nodes[@]}" "${custody_nodes[@]}"
rg -q '7 passed in' "$out/new.txt"
rg -q '0 protected access attempts' "$out/old.txt"
rg -q '0 protected access attempts' "$out/new.txt"

install_profile runtime-venv . > "$out/runtime-environment.txt" 2>&1

# Compute a canonical runtime projection and validate the old hash against the
# central q02 runtime. This calls the pure verifier only, never the guest main.
(
    cd "$out/new"
    PYTHONPATH="$PWD/src:$PWD/tools" "$out/runtime-venv/bin/python" - "$out" <<'PY'
from pathlib import Path
import sys
from run_s1_trusted import WHEEL_BUNDLE, dependency_inventory
from run_s2_trusted import verify_code_runtime
from thesis_lab.s1_scope import canonical, sha
from thesis_lab.s2_scope import Settings

out = Path(sys.argv[1])
settings = Settings(*(Path('configs', f's{k}_prospective_settings.json').read_bytes() for k in (2,1)))
common = dict(schema='s2-c-runtime-v1', settings=settings.fingerprint, python='3.13.5',
              dependencies=sha(dependency_inventory()), wheels=WHEEL_BUNDLE, uid=2111, gid=2111,
              os='ubuntu-24.04-amd64', mounts='fixed-iso9660-ro-ext4-rw')
prior, corrected = ((out/f'{variant}.sha256').read_bytes() for variant in ('old', 'new'))
old = dict(common, code=sha(prior))
new = dict(common, code=sha(corrected))
assert sha(canonical(old)) == '001b27ec55710ddf67190ed45001be2fa9f03383ce9137ae732d2c9e8632dcc1'
verify_code_runtime(new, Path.cwd(), corrected)
try:
    verify_code_runtime(old, Path.cwd(), corrected)
except PermissionError:
    print('Pure verifier accepted corrected manifest/runtime and rejected old runtime with corrected manifest.')
else:
    raise SystemExit('old runtime unexpectedly accepted corrected manifest')
print('Prior documentary runtime SHA-256', sha(canonical(old)))
print('Corrected runtime projection SHA-256', sha(canonical(new)))
print('Unchanged settings fingerprint', common['settings'])
print('Unchanged dependency inventory hash', common['dependencies'])
PY
) > "$out/runtime.txt" 2>&1
cat "$out/"{new,runtime}.txt
```

</details>
