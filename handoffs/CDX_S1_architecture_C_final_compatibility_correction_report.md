# CDX S1 Architecture C final compatibility correction

**Disposition** COMPLETE for bounded CDX implementation and generated verification. Independent ENG review and physical qualification remain pending.

**Branch** `cdx/s1-architecture-c-final-compatibility-correction`

**Implementation** `fa4934e42eca41827bc5906b7c817b6e8ff62504` on exact base `729ec363391a73c108d2f9d3820f02ccf0d3adc5`. The branch publication commit adds this handoff only. The prior 175 independent results remain historical at `2d54c1274d9e8020498fffacdc09f477c2750f17`. [Binding ENG amendment](https://github.com/bershaa0/thesis-agentic-semcom/blob/23dc4b4a8a5330a1726c77fe4a84230728826eca/handoffs/ENG_S1_architecture_C_final_compatibility_contract.md) · [Independent inventory](https://github.com/bershaa0/thesis-agentic-semcom/blob/eb4337d398f85edaaeb0fb9a5d25422997f16e80/handoffs/artifacts/ENG_S1_architecture_C_physical_integration_test_inventory.md)

## Changed-file inventory

| File | Change |
|---|---|
| `operational/s1/architecture_c/domain.xml` | Adds the four exact source DAC labels and the explicit single qcow2 backing declaration bound to the descriptor. |
| `tools/s1_trusted_controller.py` | Validates exact source labels and owner at each media observation. The approved platform record supplies an immutable emulator pin. Validates effective XML and PID/start before observation and rechecks the approved emulator hash and PID/start afterward. Only EACCES or EPERM from the exact executable link can use the corroborated argv0 evidence. Authenticates the immutable media and exact paused domain before durably recording the actual evidence method and activating the freshly paused guest. |
| `tests/test_s1_trusted.py` | Updates the affected regression fixtures and adds the six CP04/CP05 test groups. The authenticated 4,143-byte effective XML is embedded and its SHA-256 is checked. The previous historical XML is preserved separately. |
| `operational/s1/architecture_c/README.md` | Describes the continuous ownership requirement at sampled checks, narrow fallback assurance and the cumulative three-file refresh of a copy of the original immutable physical base. |
| This handoff | Separate documentation-only publication commit. |

There are no changes to scientific code, settings, dependencies, guest worker, ledger, shared controller or signed route. The migration is documented for use after final acceptance. The prior image was not mounted, refreshed or rebuilt. Formal P1–P3 and T1–T3 remain separate; no VM was launched, no signing key was generated, and no protected data was opened.

## Verified probe evidence

The researcher supplied the original five successful disposable probe records. The ZIP passed `unzip -t`, and all five members passed `sha256sum -c SHA256SUMS`. An independent comparison against amendment §1 matched every member with the pinned SHA-256. The original XML bytes embedded in the Python literal were independently checked for byte equality with the extracted member. The ZIP SHA-256 is `016fe69d69338ae1441af93fe8f02a9fd5c24dfcb53b1fdfbc2d0b944fcb24e9`. Only the effective XML was embedded. The remaining originals stay with the supplied transfer archive.

```text
865ec3be23ceeee4d8ea9debce3dc3f4c115fd8c1880fb58d2d2c0fdb7f3a50d 5733 DAC_SOURCE_PROBE_RESULT.json
444a2c37a9ef69c081ed1639087f7e3ab90f7c107fd958bd23395d821cf00d49 1581 fold0/domain.xml
a8c846ec38def6f3aaf5d9ef038a1e4ed1f29a199644d3a76abdbd72ddc50b41 4143 fold0/effective-domain.xml
793f06bda979db75d3602914be0ed7803226a9dd7cd2f8f418445a2ecfe6d9ed 77 fold0/media-acl-restored.json
a816f4adee7b7a3d91cd5166bcffb501e83eebb8847f05042663712d2fa416e4 1053 baseline.json
```

The generated-test adapter changes only the authorized generated paths, name, UUID and corresponding label values, with the original specific default-DAC omission case retained. The successful paused probe remains diagnostic. Formal P1–P3 must exercise the actual corrected controller with a separately approved disposable scope, and T1–T3 remain separately authorized.

## Actual targeted results

The run selected the exact 50 mandatory nodes, one conditional platform-pin node (its validated pin plumbing changed), and nine nodes covering the six new test groups. **60 passed, zero failed, zero skipped, zero deselected, and zero protected access attempts.** Pytest and the offline `pip check` both exited zero. All 57 exported archive members matched exact Git blob bytes. The run used CPython 3.13.5, the approved offline CP313 bundle with SHA-256 `8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105`, and the original SyntheticOnly guard with physical commands and key generation denied. The 124 unaffected historical nodes were retained by exact inventory comparison to the prior independent report.

| Group | Verified behavior |
|---|---|
| C-P04 | Exact rendered backing and source labels; authenticated effective XML; reject alternate, missing, duplicate, misplaced or populated source labels; reject foreign ownership across all six checked roles. |
| C-P05 | Prefer the kernel link, use corroborated argv0 only for exact executable-link EACCES/EPERM, reject other process or hash failures, enforce paused state and record scope-bound evidence before activation. Generated wrong evidence, owner drift and non-paused scenarios stop and clean up without retry. |

The initial evidence-limited run stays preserved at publication `c54e6a52516662bd4014c9d8fb86e1610fded506`. Its skips are superseded by this complete targeted run at the fixture-bearing pin. The cumulative three-file copy-refresh and rebinding instructions remain in the Architecture C runbook. [Migration instructions](../operational/s1/architecture_c/README.md#5-bounded-offline-migration-before-any-precommit)

### Exact hashes

```text
cab91e8a5c69cd673b45f445da36de574053b5937207b2ee6d9b42e9b48e26d2  source.zip
25494e45e068316153c952828408685a79598dc68460696d8c22373d6f035cfa  source.sha256
180ab396c719aad13472e9eb128503fb5aeda4544644f984dcce4e8d87ef6d32  selected.nodes
a9c569cbeeaece9069b26579679f073fcc820118a333c92643c9547bb87c0f1d  guard.py
bc5187ec360617d601b52fd5647d34afcd70a38b85dffc9ce72da2970072bb5a  environment.txt
5dec731082406329c577e498a8b7c17d6c832fecc5d44d30061690232845d08f  targeted.txt
133c909bdc7a8bc9997cc9c464ec836d2a42e99197a6ed9806e44e339bcf84bf  tools/s1_trusted_controller.py
8c6fb5c33c2e42295d899fea5abe8845320bf45b5033d829b4a10c1f2a601da3  operational/s1/architecture_c/domain.xml
4566ee5c8811cfc297f27ff181fb927ae8d1cbce9306dbc10677148913237d01  operational/s1/architecture_c/README.md
44f5ebb59652141d16b2d7a4161b66633bd788e6063d09af140246cb6874602a  tests/test_s1_trusted.py
```

## Pinned environment transcript

```text
Implementation fa4934e42eca41827bc5906b7c817b6e8ff62504
Python 3.13.5 (main, Aug 10 2026, 12:06:59) [GCC 14.2.0]
Linux 6.18.64 x86_64
glibc 2.41
OpenSSL 3.5.7 9 Jun 2026 (Library: OpenSSL 3.5.7 9 Jun 2026)
getfacl 2.3.2
setfacl 2.3.2
      1000          0          1
Looking in links: /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/pip-25.0.1-py3-none-any.whl
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/setuptools-80.9.0-py3-none-any.whl
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/wheel-0.45.1-py3-none-any.whl
Installing collected packages: wheel, setuptools, pip
Successfully installed pip-25.0.1 setuptools-80.9.0 wheel-0.45.1
Looking in links: /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels
Obtaining file:///tmp/archc-final-fa4934e.WvNQzW/source
  Checking if build backend supports build_editable: started
  Checking if build backend supports build_editable: finished with status 'done'
  Preparing editable metadata (pyproject.toml): started
  Preparing editable metadata (pyproject.toml): finished with status 'done'
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/numpy-2.5.5-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/pandas-3.1.1-cp313-cp313-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/scikit_learn-1.9.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/pyyaml-6.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/matplotlib-3.11.2-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/pytest-9.2.0-py3-none-any.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/contourpy-1.4.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/cycler-0.12.1-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/fonttools-4.69.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/kiwisolver-1.5.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/packaging-26.4-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/pillow-13.0.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/pyparsing-3.3.3-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/python_dateutil-4.0.0-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/iniconfig-2.3.1-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/pluggy-1.7.0-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/pygments-2.21.0-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/scipy-1.18.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/joblib-1.6.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/narwhals-2.29.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/threadpoolctl-3.8.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/cloudpickle-3.1.3-py3-none-any.whl (from joblib>=1.4.0->scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-final-fa4934e.WvNQzW/dependencies/wheels/tzdata-2026.6-py2.py3-none-any.whl (from python-dateutil>=2.7->matplotlib->thesis-lab==0.1.0)
Building wheels for collected packages: thesis-lab
  Building editable for thesis-lab (pyproject.toml): started
  Building editable for thesis-lab (pyproject.toml): finished with status 'done'
  Created wheel for thesis-lab: filename=thesis_lab-0.1.0-0.editable-py3-none-any.whl size=1359 sha256=d36bf8b45cd6e366c872c39d3b8612866a51efd7b25d59111a0e03055966ee2b
  Stored in directory: /tmp/pip-ephem-wheel-cache-s_3sjoco/wheels/f2/75/51/af22254f36860666f0a007196c97ebdf3aa57c17c67368a306
Successfully built thesis-lab
Installing collected packages: tzdata, threadpoolctl, pyyaml, pyparsing, pygments, pluggy, pillow, packaging, numpy, narwhals, kiwisolver, iniconfig, fonttools, cycler, cloudpickle, scipy, python-dateutil, pytest, joblib, contourpy, scikit-learn, pandas, matplotlib, thesis-lab
Successfully installed cloudpickle-3.1.3 contourpy-1.4.0 cycler-0.12.1 fonttools-4.69.1 iniconfig-2.3.1 joblib-1.6.0 kiwisolver-1.5.1 matplotlib-3.11.2 narwhals-2.29.0 numpy-2.5.5 packaging-26.4 pandas-3.1.1 pillow-13.0.0 pluggy-1.7.0 pygments-2.21.0 pyparsing-3.3.3 pytest-9.2.0 python-dateutil-4.0.0 pyyaml-6.0.4 scikit-learn-1.9.1 scipy-1.18.1 thesis-lab-0.1.0 threadpoolctl-3.8.0 tzdata-2026.6
No broken requirements found.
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
Verified exact allowlisted package import
```

## Exact selected node IDs and targeted transcript

```text
Exact tested commit fa4934e42eca41827bc5906b7c817b6e8ff62504
python -u guard.py -o addopts= -vv -rs (exact node IDs below)
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[root]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[fold]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[base]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[input]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[overlay]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[output]
tests/test_s1_trusted.py::test_PI06_contract_q35_shape_and_exact_process_identity[default-dac]
tests/test_s1_trusted.py::test_PI06_contract_q35_shape_and_exact_process_identity[omit-dac-require-pin]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-missing]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-duplicate]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-other-bus]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-source]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-attribute]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[audio-alsa]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[audio-duplicate]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[watchdog-none]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[watchdog-child]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[bad-index]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[duplicate-index]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[foreign-source]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[extra-backing]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[alias]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[address]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[usb]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[pci]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[emulator]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[boot]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[mac-none]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[image-profile]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[operator-dac]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[missing-readonly]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[interface]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[graphics]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[console]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[channel]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[filesystem]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[hostdev]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[extension]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[shared-memory]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[uid]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[gid]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[groups]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[complain]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[unconfined]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[uuid]
tests/test_s1_trusted.py::test_PI03_consume_burn_grants_pause_and_exact_immutable_media
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[xml]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[process]
tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[owner]
tests/test_s1_trusted.py::test_PI01_pinned_platform_tools_and_policy_are_exact
tests/test_s1_trusted.py::test_CP04_render_and_observed_source_dac
tests/test_s1_trusted.py::test_CP04_reject_source_dac_variants
tests/test_s1_trusted.py::test_CP05_kernel_exe_preferred
tests/test_s1_trusted.py::test_CP05_permission_denied_fallback
tests/test_s1_trusted.py::test_CP05_no_fallback_other_failures
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[valid]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[wrong-argv]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[owner-drift]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[nonpaused]
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/archc-final-fa4934e.WvNQzW/venv/bin/python
rootdir: /tmp/archc-final-fa4934e.WvNQzW/source
configfile: pyproject.toml
collecting ... collected 60 items

tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[root] PASSED [  1%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[fold] PASSED [  3%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[base] PASSED [  5%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[input] PASSED [  6%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[overlay] PASSED [  8%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[output] PASSED [ 10%]
tests/test_s1_trusted.py::test_PI06_contract_q35_shape_and_exact_process_identity[default-dac] PASSED [ 11%]
tests/test_s1_trusted.py::test_PI06_contract_q35_shape_and_exact_process_identity[omit-dac-require-pin] PASSED [ 13%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-missing] PASSED [ 15%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-duplicate] PASSED [ 16%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-other-bus] PASSED [ 18%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-source] PASSED [ 20%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-attribute] PASSED [ 21%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[audio-alsa] PASSED [ 23%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[audio-duplicate] PASSED [ 25%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[watchdog-none] PASSED [ 26%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[watchdog-child] PASSED [ 28%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[bad-index] PASSED [ 30%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[duplicate-index] PASSED [ 31%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[foreign-source] PASSED [ 33%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[extra-backing] PASSED [ 35%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[alias] PASSED [ 36%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[address] PASSED [ 38%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[usb] PASSED [ 40%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[pci] PASSED [ 41%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[emulator] PASSED [ 43%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[boot] PASSED [ 45%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[mac-none] PASSED [ 46%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[image-profile] PASSED [ 48%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[operator-dac] PASSED [ 50%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[missing-readonly] PASSED [ 51%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[interface] PASSED [ 53%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[graphics] PASSED [ 55%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[console] PASSED [ 56%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[channel] PASSED [ 58%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[filesystem] PASSED [ 60%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[hostdev] PASSED [ 61%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[extension] PASSED [ 63%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[shared-memory] PASSED [ 65%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[uid] PASSED [ 66%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[gid] PASSED [ 68%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[groups] PASSED [ 70%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[complain] PASSED [ 71%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[unconfined] PASSED [ 73%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[uuid] PASSED [ 75%]
tests/test_s1_trusted.py::test_PI03_consume_burn_grants_pause_and_exact_immutable_media PASSED [ 76%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[xml] PASSED [ 78%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[process] PASSED [ 80%]
tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files PASSED [ 81%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[owner] PASSED [ 83%]
tests/test_s1_trusted.py::test_PI01_pinned_platform_tools_and_policy_are_exact PASSED [ 85%]
tests/test_s1_trusted.py::test_CP04_render_and_observed_source_dac PASSED [ 86%]
tests/test_s1_trusted.py::test_CP04_reject_source_dac_variants PASSED    [ 88%]
tests/test_s1_trusted.py::test_CP05_kernel_exe_preferred PASSED          [ 90%]
tests/test_s1_trusted.py::test_CP05_permission_denied_fallback PASSED    [ 91%]
tests/test_s1_trusted.py::test_CP05_no_fallback_other_failures PASSED    [ 93%]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[valid] PASSED [ 95%]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[wrong-argv] PASSED [ 96%]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[owner-drift] PASSED [ 98%]
tests/test_s1_trusted.py::test_CP05_launch_fallback_and_terminal_rejection[nonpaused] PASSED [100%]

S0 guard: 0 protected access attempts
============================= 60 passed in 22.86s ==============================
Pytest exit 0
```

## Retained historical node IDs

```text
tests/test_s1_control.py::test_M02_reject_substituted_original_plan_and_stale_fit
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[foreign]
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[forged]
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[synthetic-to-real]
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[wrong-purpose]
tests/test_s1_control.py::test_O09_approval_receipt_rejects_tampering[wrong-signer]
tests/test_s1_control.py::test_O14_five_complete_generated_runs_permit_one_mock_test
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[b1]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[coverage]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[empirical]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[fit]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[manifest]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[mean]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[prereg]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[report]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[short]
tests/test_s1_control.py::test_O14_mock_later_gate_has_no_empirical_route[test-clearance]
tests/test_s1_noninterference.py::test_C02_created_but_unwitnessed_domain_can_be_cleaned_after_stop
tests/test_s1_noninterference.py::test_C02_input_preparation_failure_is_terminal
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[active]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[descriptor]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[disk]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[hash]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[iso]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[platform]
tests/test_s1_noninterference.py::test_C02_preflight_failure_burns_consumed_receipt[template]
tests/test_s1_noninterference.py::test_C02_uncertain_anchor_stays_quarantined_after_checkpoint_returns
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[result.json]
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[sealed.json]
tests/test_s1_noninterference.py::test_M01_crash_before_result_manifest_directory_sync_stops[sealed]
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[result.json]
tests/test_s1_noninterference.py::test_M01_durable_pair_rejects_a_changed_result_or_manifest[sealed.json]
tests/test_s1_noninterference.py::test_M03_earlier_sealed_outcomes_only_affect_administrative_history
tests/test_s1_noninterference.py::test_O02_O03_O04_default_deny_domain_boundary
tests/test_s1_noninterference.py::test_O06_O10_iso_package_and_seal_follow_consume
tests/test_s1_noninterference.py::test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest[False]
tests/test_s1_noninterference.py::test_O10_O15_attach_after_anchor_and_shutdown_before_readonly_harvest[True]
tests/test_s1_noninterference.py::test_O12_paired_worlds_foreign_data_administrative_history_no_local_feedback
tests/test_s1_noninterference.py::test_O13_unit_forbids_restart_interactive_input_and_implicit_launch
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[A]
tests/test_s1_pilot.py::test_C01_actual_refill_push_pull_and_cap[B]
tests/test_s1_pilot.py::test_M01_reject_self_consistent_outer_hash_with_fabricated_scientific_evidence
tests/test_s1_pilot.py::test_S1_actual_fit_first_admissible_and_complete_reporting
tests/test_s1_pilot.py::test_S1_actual_nonnegative_direct_contrast_cannot_pass
tests/test_s1_pilot.py::test_S1_coverage_distinct_engine_breadth_and_influence_are_exact
tests/test_s1_pilot.py::test_S1_reference_codec_fractional_debit_and_paid_free
tests/test_s1_pilot.py::test_S1_restricted_exhaustion_missing_training_class_is_inconclusive
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[bad-schema]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[duplicate]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[gap]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[nonfinite]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[truncated]
tests/test_s1_scope.py::test_O06_complete_canonical_trajectory_negative_cases[wrong-end]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[extra]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[modified]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[symlink]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[unsigned]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[wrong-receipt]
tests/test_s1_scope.py::test_O06_package_denies_unsafe_or_unbound_inputs[wrong-role]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[0.125]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[2/15]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad0]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad1]
tests/test_s1_scope.py::test_O07_exact_rational_encoding[bad2]
tests/test_s1_scope.py::test_O07_nested_schedule_is_frozen_and_has_no_protected_keys
tests/test_s1_scope.py::test_O08_protected_keys_bind_exact_generated_subset_only
tests/test_s1_trusted.py::test_A01_abort_cannot_replace_consumed_quarantine
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[failed-preflight]
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[interrupted-authorization]
tests/test_s1_trusted.py::test_G1_exact_scientific_payload_equivalence[False]
tests/test_s1_trusted.py::test_G1_exact_scientific_payload_equivalence[True]
tests/test_s1_trusted.py::test_G2_approval_hash_does_not_replace_actual_local_records
tests/test_s1_trusted.py::test_G2_distinct_schema_stage_role_and_no_signed_fallback
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[code-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[config-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[data-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[descriptor-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[fold-1]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[mode-empirical-pilot]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[run-retry]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[runtime-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[schedule-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa]
tests/test_s1_trusted.py::test_G2_foreign_release_denied_before_consumption[study-foreign]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[endpoint]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[extra]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[fake-consume]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[foreign-config]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[header]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[rows]
tests/test_s1_trusted.py::test_G2_reject_wrong_input_without_foreign_read[symlink]
tests/test_s1_trusted.py::test_G2_runtime_digest_and_precommit_records_are_rechecked
tests/test_s1_trusted.py::test_G2_tampered_result_still_fails_with_consistent_outer_digest
tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch
tests/test_s1_trusted.py::test_G3_never_open_package_before_durable_consume
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[after-result-files]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[launch]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[restored-db]
tests/test_s1_trusted.py::test_G3_validated_result_sealed_once_with_actual_private_files
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[default-acl]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[escaped]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[external-data]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[fifo]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[link]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[mount]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[policy]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[schema]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[symlink]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[unexpected]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[ambiguous]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[create]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-create]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-grant]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[partial]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[revoke]
tests/test_s1_trusted.py::test_PI05_pending_acl_intent_prevents_a01_journal_only_close
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold0/input.iso]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold1/sealed]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold2/media-acl-intent.json]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.claims]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.sqlite]
tests/test_s1_trusted.py::test_PI08_new_identities_reject_old_registry_schedule_and_header
tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science
tests/test_s1_trusted_noninterference.py::test_G4_sibling_sentinel_is_never_read_via_local_package
```
