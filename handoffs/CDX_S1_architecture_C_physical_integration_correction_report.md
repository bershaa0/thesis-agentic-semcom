# CDX S1 Architecture C physical integration correction

**Disposition** Bounded software correction prepared for independent ENG review. The dispositions below describe the generated run at the implementation pin. P1–P3 and T1–T3 remain NOT_RUN.

**Branch** `cdx/s1-architecture-c-physical-integration-correction`

**Implementation** `729ec363391a73c108d2f9d3820f02ccf0d3adc5`, directly based on `f57b718c82ded201425c752e439401c53f60727e`. The publication commit adds this handoff only; Git identifies that commit as the branch head.

The researcher authorized one bounded correction and supplied the two physical probe attachments for fixture use. The approved ENG specification and matrix were retrieved at `c9f9bcc4bc51694490638483ec2b833cf58b9d94`. Independent acceptance of 102 nodes at the original base is recorded at `2ee2455f8f6fb884d223d1dbb6f21c83a2a77275`. [Contract](https://github.com/bershaa0/thesis-agentic-semcom/blob/c9f9bcc4bc51694490638483ec2b833cf58b9d94/handoffs/ENG_S1_architecture_C_physical_integration_contract.md) · [Test matrix](https://github.com/bershaa0/thesis-agentic-semcom/blob/c9f9bcc4bc51694490638483ec2b833cf58b9d94/handoffs/ENG_S1_architecture_C_physical_integration_test_matrix.md) · [Historical independent verification](https://github.com/bershaa0/thesis-agentic-semcom/blob/2ee2455f8f6fb884d223d1dbb6f21c83a2a77275/handoffs/ENG_S1_architecture_C_correction_1_verification.md)

| Finding | Engineering change | Generated checks |
|---|---|---|
| C-P01 | A target-bound sibling media workspace with canonical media/tool policy, v2 descriptors, exact private permissions, disjoint local media identities and separate writable media. Durable intent after consume, ISO seal and launch burn precedes the temporary named-user grants. Normal harvest and terminal close require exact domain/process absence and restored baseline. Unknown owners, mounts, inodes or live identity block cleanup. | PI01–PI05 and the G2/G3/A01/G4 reruns |
| C-P02 | Closed effective Noble q35 XML validation accepts the observed inert PS/2, audio and watchdog devices and constrained libvirt disk/controller metadata. XML, actual process state and media are checked while paused. | PI06–PI07 and the affected G3 controller integration |
| C-P03 | Default DAC only, with the fixed QEMU service UID/GID `64055:993`, reviewed service groups and exact UUID AppArmor enforce. The operator’s static DAC identity is rejected. | PI02, PI04, PI06–PI07 |
| Artifact migration | Pre-precommit marker check, bounded copy refresh and exact downstream rebinding. Old approvals, schedule and reserve headers cannot authorize a revised target. | PI08 |

## Exact inventory

| File | Change |
|---|---|
| `tools/s1_trusted_controller.py` | Policy and platform validation, descriptor v2 and media path/ACL validation, exact disk chain, durable grant/cleanup and reconciliation, effective XML and PID-bound process checks, and read-only migration preflight. |
| `tests/test_s1_trusted.py` | New PI01–PI08 checks and adapted original G3 fixture. The original science, read-only harvest, duplicate denial and unexpected-device assertions are preserved. |
| `operational/s1/architecture_c/README.md` | Media/cleanup runbook and runnable bounded migration instructions for a refreshed copy of the exact old immutable base, five fresh descriptors and downstream approval rebinding. |
| `handoffs/CDX_S1_architecture_C_physical_integration_correction_report.md` | Documentation-only publication commit. |

The guest worker, ledger, shared controller, signed path, scientific settings and payload code, dependencies, and domain template are byte-identical to base. The template Git blob is `ec2a0e1c28de4ddeab44ed3ee4c8b078d104818d`. Historical scientific, signed and unaffected test evidence remains at its independent pin. The migration instructions were documented for future authorized use. This assignment performed no image refresh or real deployment. [Migration runbook](../operational/s1/architecture_c/README.md#5-bounded-offline-migration-before-any-precommit)

## Probe inputs and limitations

Both attached members matched the ENG SHA-256 pins. `after-manual-acl-effective.xml` is `ec15fbfd352b8348d9b8b28e33a11e9ddf66c1b15d47469be2654154743fd9f7` and is preserved byte-for-byte in the regression fixture. Each test checks the digest and adapts only the generated domain name/UUID, UUID-bound AppArmor strings, generated media paths and default DAC representation. The old static operator DAC is historical diagnostic evidence and also supplies the rejected identity in a negative case. `DEVICE_COMPATIBILITY.json` is `8e9bb2c9e914aa71e93e3acee20456e5ba54797a1ac463425e7150d52e23abd5`; it records offline PS/2 suppression schema rejection (exit 3). The template retains those implicit devices.

The software tests simulate virsh, PID/confinement observation, image tools and temporary phase failures. The Cloud user namespace maps only the fixture UID, so the generated ACL adapter translates the named QEMU entry to the mapped test UID for real scratch ACL/mask operations and back for controller validation. The tests exercise exact ACL parsing, transition order and cleanup and do not establish host access by UID 64055. Actual default DAC launch and owner restoration, safe process visibility without escalation, enforced AppArmor and handle disappearance require disposables P1–P3 under separate authority. If process observation, exact profile/identity, domain absence or owner restoration cannot be proved, admission or cleanup fails closed. Generated worker isolation and end-to-end target qualification still require T1–T3.

No signing keys were generated. No physical deployment, real FD001 access, actual allocation, empirical activation, merge, PREREG lock or Phase 3B took place. Operational B2 remains UNVERIFIED and D-013 remains dormant.

## Actual generated execution

| Batch | Selected | Passed | Failed | Guard attempts | Exit |
|---|---:|---:|---:|---:|---:|
| PI01–PI08 | 73 | 73 | 0 | 0 | 0 |
| Historical G2, G3 and A01 | 11 | 11 | 0 | 0 | 0 |
| Historical G4 | 2 | 2 | 0 | 0 | 0 |
| Total | 86 | 86 | 0 | 0 | 0 |

PI counts were 12, 6, 1, 8, 1, 2, 37 and 6 respectively. The 89 unexecuted historical IDs are listed below. No broader test inventory was reopened. One original G3 fixture was updated for descriptor v2 and the authentic observed structural fixture, preserving the original assertions. Earlier uncommitted development probes caught a reconstructed XML controller mismatch, differences in Cloud ACL UID mapping, and test fixture initialization gaps; the exact-pin results below are from the independently reconstructed offline test environment after those fixes.

The allowlisted test ZIP contains 57 named files checked byte-for-byte against matching Git blobs and the extracted bytes. Its SHA-256 is `f7060c79ed2df40df6b885539b625544dfd33bc203718a980a9d87f4a09c4efb`. The 32-member guest source manifest has SHA-256 `7bb412f7fc343f92aa4a48007941428b2a0a45c251aa614415d1332a34569c32`. The archive contains no FD001 paths, keys or credentials. The original source-access and canonical-loader guard was enabled. The supplementary audit hook prohibited the physical subprocesses and key generation.

### Exact source hashes

```text
1c90698e98990b18c85f679ee3dfb75df666b04710e159de241fb4ba88bf96d7  configs/s0_synthetic_fixture.json
c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62  configs/s1_prospective_settings.json
ec180be522ea126ddfaee57f04eb9a4c864545b5b9c20fb118ed314b6e6e7ef8  tests/test_s1_trusted.py
c1b392d28520278965f39605d5de2a5a2202d4d327abc16e9b5f02954b799f62  configs/s1_prospective_settings.json
23f8081d312f48a36d69290bfc6ee7174e1b33e4d4c36b42c45af1c912838894  handoffs/CDX_phase_2_correction_constraints.txt
16181225bfe2dbbf31619cfb2dfe8dbf0c6b1a0eb0e17d541219d181b2740461  operational/s1/architecture_c/README.md
ff0feed8d5dd7cf96d0db6328e5f55d83543b25a10af19d21dfa993dce6b8387  operational/s1/architecture_c/build_guest_base.sh
e6b80b48c7d65fbb5dab4e3bb35185ca31cdcbf96921e6b979fcb7c5274d1586  operational/s1/architecture_c/domain.xml
1c88c72ddff0d4f807fb5da4b0e3a6c84111429016565134ac54e20acfc5b58a  operational/s1/architecture_c/s1-trusted.service
d2ec77f850eb04ca4ee69fb0e9e6e41d0d33f485135f3ff851ac0e87cfd65ee2  pyproject.toml
5f1440049fc7d76b84ce8385a431a36efd1eeaf2205d8dddff0a18327ec880c5  src/thesis_lab/__init__.py
ea84add18b716bc34fa3de4bd7e193b4fa16a3b8f543e8066ce6e54dd8ca93bb  src/thesis_lab/a1.py
646e98fcd3ca28feb255f394ad5d6ee810677cea1a4b8dc01bdf2fe38c6d442d  src/thesis_lab/access.py
dd5e90ae5d64267537f4fd4830b370200ec84b1d415932fcc72bb841ae3b30de  src/thesis_lab/agent.py
a26c79450f1b8a958e90d1d473bb30dbe54365ee05d3931b669ef2f057c7ad8d  src/thesis_lab/b1.py
64c9f083e8696c53f4706521115162a1184206fbd4b13a0db2a27596625cda9f  src/thesis_lab/data.py
8265e6c1b36bfeca567e2e38fa63654ce052e97ae9bfd7a2feaffe3478c46bb5  src/thesis_lab/diagnostics.py
041232ab32d3e03d5751a60e454100c6990c034bfcd1d043d86afa93f37792a3  src/thesis_lab/messages.py
7799e56591af7d2b7638060d506fab1189530e39d12782b4ac928315aa2754b3  src/thesis_lab/policies.py
5642e18507b2a207914dc8494bdc35c4757e02fce3b33a7539311d0f186cc87f  src/thesis_lab/predictor.py
597cc858b31a3fa520a51f833f597fdfc747703eae3d8b70890f183f1483f74c  src/thesis_lab/replay.py
bb3e799f61f8c8563ad140b34f5b7439de61a35249924f206a3713500873f385  src/thesis_lab/s0_diagnostics.py
b8fbf8888832f766039bea0bd47c1ceaa3a367e055f71599a60ae4b88c62d816  src/thesis_lab/s0_replay.py
abb6bdcb51ba3b73f45fdad98bb19f52652dae4d8c202b21d2f780c2ef5f560e  src/thesis_lab/s0_training.py
d795225fd7fef6d85af3ade0a6c8b5d19153f0114b119c08e89004dd56f61f4a  src/thesis_lab/s0_workflow.py
c3eac20c5a4b2ce3fbf27b17b1a40493db7fb6279801f842342a256dede0357c  src/thesis_lab/s1_control.py
11df8c91ec20c12a464f474fef6e83ed47c2bb74673c7f75f68c600d30cea7fd  src/thesis_lab/s1_pilot.py
f5c5b658edf2f986e5f2080e888b394242372166634bf9bd19dcf37fc5cbd0ae  src/thesis_lab/s1_scope.py
f6334a7ddebdbbc4e95cc996f536660b2dda68f9bba6d12bffc470bbb3c42475  src/thesis_lab/s1_trusted.py
ce6dafa40b41b9a3554b4d90a7617aeae46a3838bae1916aacaa7e8eee5806f3  src/thesis_lab/scoring.py
89f577d19ed169669d48f5cc1a857cfa12ca2e023008e6246eecb158738de456  src/thesis_lab/stats.py
e465a244f4b261aa1f12285f5966f263ccd7299243827ae0385797bbca676ab9  tools/run_s1_pilot.py
46074aa9b3eb1958d4fde68171b927de3610d5f604e3c1cb66ad032dcc20d137  tools/run_s1_trusted.py
f6a747bdba68e59c16b2df747c1fbf966726c5db603650a7aeee3e9fcb24b6b0  tools/s1_controller.py
3e62975acb0ebb34c5d6dd1908dd12953746f98e4c34f83f2be5b4c388670385  tools/s1_trusted_controller.py
```

### Raw transcript hashes

```text
09b61e69bc842cbea1816e1c30764127c8cf0840c357314dfe5a06c17545f266  environment.txt
b0df4eadd61846eb701a632c8879739799a26745c7eb06a1fde27ef27a36c500  collection.txt
67c68ad2ce9a297113166d6414426a35cd6253680b6c1d7667ec47e89e07dce2  pi.txt
c1fc0050b428af71c3eb679194f46f92ccf0b62e34a2a44de0213f5336e47eae  g2-g3-a01.txt
8e8b0ee5543aa4af2d8b809574fdafc2ffbb61102330b5957f7b87b2c430e862  g4.txt
a9c569cbeeaece9069b26579679f073fcc820118a333c92643c9547bb87c0f1d  guard.py
```

## Reproduction from the allowlisted pin

Use a fresh private scratch directory on an approved CPython 3.13.5 Linux x86_64 environment. The following extraction uses Git only for the explicit source allowlist. It verifies the real offline wheel ZIP and uses the repository constraint file.

```bash
set -euo pipefail
code=729ec363391a73c108d2f9d3820f02ccf0d3adc5
out=$(mktemp -d)
mkdir "$out/source"
git archive --format=zip -9 "$code" -- pyproject.toml configs/s0_synthetic_fixture.json \
  configs/s1_prospective_settings.json src tests operational/s1 \
  tools/run_s0_checks.py tools/run_s1_operational_checks.py tools/run_s1_pilot.py \
  tools/s1_controller.py tools/run_s1_trusted.py tools/s1_trusted_controller.py \
  tools/run_s1_trusted_checks.py handoffs/CDX_phase_2_correction_constraints.txt > "$out/source.zip"
unzip -qt "$out/source.zip"
unzip -q "$out/source.zip" -d "$out/source"
printf '%s  %s\n' 8cff51bf09f5a57ebf80feabe1bdebebe3dc92b2083c0a341fe5a0f41222e105 \
  "${APPROVED_WHEEL_ZIP:?path to approved CP313 wheel ZIP}" | sha256sum --check
unzip -q "$APPROVED_WHEEL_ZIP" -d "$out/dependencies"
python3.13 -m venv --without-pip "$out/venv"
source "$out/venv/bin/activate"
wheelhouse="$out/dependencies/wheels"
export PIP_NO_INDEX=1 PIP_DISABLE_PIP_VERSION_CHECK=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 LC_ALL=C.UTF-8
cd "$out/source"
PYTHONPATH="$wheelhouse/pip-25.0.1-py3-none-any.whl" python -m pip --no-cache-dir install \
  --find-links "$wheelhouse" pip==25.0.1 setuptools==80.9.0 wheel==0.45.1
python -m pip --no-cache-dir install --find-links "$wheelhouse" --no-build-isolation \
  -c handoffs/CDX_phase_2_correction_constraints.txt -e '.[dev]'
python -m pip --no-cache-dir check
python -VV
python -m pip list --format=freeze
```

Save the following guard as `$out/guard.py`. In the logs below, the command lines enumerate each batch's exact nodes before pytest runs. From `$out/source`, collect PI nodes using `python -u "$out/guard.py" -o addopts= --collect-only -q tests/test_s1_trusted.py -k test_PI`. Run each recorded batch using `python -u "$out/guard.py" -o addopts= -vv --basetemp="$out/tmp-GROUP"` followed by the respective exact node IDs as quoted arguments. The collection filter intentionally leaves 34 nodes unselected from that file; 11 named nodes then run in their separate regression batch. No other historical tests run under this pin.

```python
import os
from pathlib import Path
import runpy
import sys
import pytest

guard = runpy.run_path("tools/run_s0_checks.py")["SyntheticOnly"]()
forbidden = {"ssh-keygen", "virsh", "qemu-system-x86_64", "qemu-img", "xorriso", "guestfish", "mkfs.ext4"}

def no_physical_audit(event, args):
    if event == "subprocess.Popen":
        exe, argv = args[:2]
        if Path(exe).name in forbidden or "genpkey" in argv:
            guard.attempts.append("physical tool or key generation")
            raise PermissionError("fixture-only run forbids physical tools and key generation")
    guard.audit(event, args)

sys.addaudithook(no_physical_audit)
sys.path.insert(0, str(Path("tests").resolve()))
sys.exit(pytest.main(["-p", "no:cacheprovider", *sys.argv[1:]], plugins=[guard]))
```

## Environment and full pip check transcript

```text
Implementation 729ec363391a73c108d2f9d3820f02ccf0d3adc5
Python 3.13.5 (main, Aug 10 2026, 12:06:59) [GCC 14.2.0]
Linux 6.18.64 x86_64
glibc 2.41
OpenSSL 3.5.7 9 Jun 2026 (Library: OpenSSL 3.5.7 9 Jun 2026)
getfacl 2.3.2
setfacl 2.3.2
      1000          0          1
Looking in links: /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/pip-25.0.1-py3-none-any.whl
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/setuptools-80.9.0-py3-none-any.whl
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/wheel-0.45.1-py3-none-any.whl
Installing collected packages: wheel, setuptools, pip
Successfully installed pip-25.0.1 setuptools-80.9.0 wheel-0.45.1
Looking in links: /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels
Obtaining file:///tmp/archc-pi-729ec36.9FrSJE/source
  Checking if build backend supports build_editable: started
  Checking if build backend supports build_editable: finished with status 'done'
  Preparing editable metadata (pyproject.toml): started
  Preparing editable metadata (pyproject.toml): finished with status 'done'
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/numpy-2.5.5-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/pandas-3.1.1-cp313-cp313-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/scikit_learn-1.9.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/pyyaml-6.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/matplotlib-3.11.2-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/pytest-9.2.0-py3-none-any.whl (from thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/contourpy-1.4.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/cycler-0.12.1-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/fonttools-4.69.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/kiwisolver-1.5.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/packaging-26.4-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/pillow-13.0.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/pyparsing-3.3.3-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/python_dateutil-4.0.0-py3-none-any.whl (from matplotlib->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/iniconfig-2.3.1-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/pluggy-1.7.0-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/pygments-2.21.0-py3-none-any.whl (from pytest->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/scipy-1.18.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/joblib-1.6.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/narwhals-2.29.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/threadpoolctl-3.8.0-py3-none-any.whl (from scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/cloudpickle-3.1.3-py3-none-any.whl (from joblib>=1.4.0->scikit-learn->thesis-lab==0.1.0)
Processing /tmp/archc-pi-729ec36.9FrSJE/dependencies/wheels/tzdata-2026.6-py2.py3-none-any.whl (from python-dateutil>=2.7->matplotlib->thesis-lab==0.1.0)
Building wheels for collected packages: thesis-lab
  Building editable for thesis-lab (pyproject.toml): started
  Building editable for thesis-lab (pyproject.toml): finished with status 'done'
  Created wheel for thesis-lab: filename=thesis_lab-0.1.0-0.editable-py3-none-any.whl size=1356 sha256=218c22c943264ca03869efa09211ddaa3b6b5ad10468598934fb4253e5c3f844
  Stored in directory: /tmp/pip-ephem-wheel-cache-71hjler9/wheels/e8/e0/c6/d4cb4dbc493dfee2b9b80a754bee500905b184e8db86637565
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

## Execution transcript for pi

```text
Exact tested commit 729ec363391a73c108d2f9d3820f02ccf0d3adc5
python -u guard.py -o addopts= -vv --basetemp=tmp-pi (exact node IDs below)
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[policy]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[schema]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[escaped]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[symlink]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[link]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[fifo]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[owner]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[default-acl]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[unexpected]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[mount]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[external-data]
tests/test_s1_trusted.py::test_PI01_pinned_platform_tools_and_policy_are_exact
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[root]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[fold]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[base]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[input]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[overlay]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[output]
tests/test_s1_trusted.py::test_PI03_consume_burn_grants_pause_and_exact_immutable_media
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[partial]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[create]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[xml]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[process]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-grant]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-create]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[revoke]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[ambiguous]
tests/test_s1_trusted.py::test_PI05_pending_acl_intent_prevents_a01_journal_only_close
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
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.sqlite]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.claims]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold0/input.iso]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold1/sealed]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold2/media-acl-intent.json]
tests/test_s1_trusted.py::test_PI08_new_identities_reject_old_registry_schedule_and_header
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/archc-pi-729ec36.9FrSJE/venv/bin/python
rootdir: /tmp/archc-pi-729ec36.9FrSJE/source
configfile: pyproject.toml
collecting ... collected 73 items

tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[policy] PASSED [  1%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[schema] PASSED [  2%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[escaped] PASSED [  4%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[symlink] PASSED [  5%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[link] PASSED [  6%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[fifo] PASSED [  8%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[owner] PASSED [  9%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[default-acl] PASSED [ 10%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[unexpected] PASSED [ 12%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[mount] PASSED [ 13%]
tests/test_s1_trusted.py::test_PI01_exact_policy_descriptor_and_disjoint_private_media[external-data] PASSED [ 15%]
tests/test_s1_trusted.py::test_PI01_pinned_platform_tools_and_policy_are_exact PASSED [ 16%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[root] PASSED [ 17%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[fold] PASSED [ 19%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[base] PASSED [ 20%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[input] PASSED [ 21%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[overlay] PASSED [ 23%]
tests/test_s1_trusted.py::test_PI02_exact_acl_mask_owner_group_and_named_user[output] PASSED [ 24%]
tests/test_s1_trusted.py::test_PI03_consume_burn_grants_pause_and_exact_immutable_media PASSED [ 26%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[partial] PASSED [ 27%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[create] PASSED [ 28%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[xml] PASSED [ 30%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[process] PASSED [ 31%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-grant] PASSED [ 32%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[interrupt-create] PASSED [ 34%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[revoke] PASSED [ 35%]
tests/test_s1_trusted.py::test_PI04_exact_quarantine_cleanup_and_no_resume_on_invalid_paused_state[ambiguous] PASSED [ 36%]
tests/test_s1_trusted.py::test_PI05_pending_acl_intent_prevents_a01_journal_only_close PASSED [ 38%]
tests/test_s1_trusted.py::test_PI06_contract_q35_shape_and_exact_process_identity[default-dac] PASSED [ 39%]
tests/test_s1_trusted.py::test_PI06_contract_q35_shape_and_exact_process_identity[omit-dac-require-pin] PASSED [ 41%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-missing] PASSED [ 42%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-duplicate] PASSED [ 43%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-other-bus] PASSED [ 45%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-source] PASSED [ 46%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[ps2-attribute] PASSED [ 47%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[audio-alsa] PASSED [ 49%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[audio-duplicate] PASSED [ 50%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[watchdog-none] PASSED [ 52%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[watchdog-child] PASSED [ 53%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[bad-index] PASSED [ 54%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[duplicate-index] PASSED [ 56%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[foreign-source] PASSED [ 57%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[extra-backing] PASSED [ 58%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[alias] PASSED [ 60%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[address] PASSED [ 61%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[usb] PASSED [ 63%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[pci] PASSED [ 64%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[emulator] PASSED [ 65%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[boot] PASSED [ 67%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[mac-none] PASSED [ 68%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[image-profile] PASSED [ 69%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[operator-dac] PASSED [ 71%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[missing-readonly] PASSED [ 72%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[interface] PASSED [ 73%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[graphics] PASSED [ 75%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[console] PASSED [ 76%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[channel] PASSED [ 78%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[filesystem] PASSED [ 79%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[hostdev] PASSED [ 80%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[extension] PASSED [ 82%]
tests/test_s1_trusted.py::test_PI07_closed_effective_xml_declines_unobserved_variants[shared-memory] PASSED [ 83%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[uid] PASSED [ 84%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[gid] PASSED [ 86%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[groups] PASSED [ 87%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[complain] PASSED [ 89%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[unconfined] PASSED [ 90%]
tests/test_s1_trusted.py::test_PI07_reject_wrong_actual_process_identity[uuid] PASSED [ 91%]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.sqlite] PASSED [ 93%]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[host.claims] PASSED [ 94%]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold0/input.iso] PASSED [ 95%]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold1/sealed] PASSED [ 97%]
tests/test_s1_trusted.py::test_PI08_migration_rejects_journal_or_uncertain_historical_media[fold2/media-acl-intent.json] PASSED [ 98%]
tests/test_s1_trusted.py::test_PI08_new_identities_reject_old_registry_schedule_and_header PASSED [100%]

S0 guard: 0 protected access attempts
============================= 73 passed in 10.83s ==============================
Batch exit 0
```

## Execution transcript for g2-g3-a01

```text
Exact tested commit 729ec363391a73c108d2f9d3820f02ccf0d3adc5
python -u guard.py -o addopts= -vv --basetemp=tmp-g2-g3-a01 (exact node IDs below)
tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files
tests/test_s1_trusted.py::test_G3_never_open_package_before_durable_consume
tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[launch]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[after-result-files]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[restored-db]
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[interrupted-authorization]
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[failed-preflight]
tests/test_s1_trusted.py::test_A01_abort_cannot_replace_consumed_quarantine
tests/test_s1_trusted.py::test_G2_runtime_digest_and_precommit_records_are_rechecked
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/archc-pi-729ec36.9FrSJE/venv/bin/python
rootdir: /tmp/archc-pi-729ec36.9FrSJE/source
configfile: pyproject.toml
collecting ... collected 11 items

tests/test_s1_trusted.py::test_G3_generated_controller_attaches_launches_and_harvests_only_bound_files PASSED [  9%]
tests/test_s1_trusted.py::test_G3_never_open_package_before_durable_consume PASSED [ 18%]
tests/test_s1_trusted.py::test_G3_concurrent_consume_and_duplicate_attach_launch PASSED [ 27%]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[consume] PASSED [ 36%]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[launch] PASSED [ 45%]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[after-result-files] PASSED [ 54%]
tests/test_s1_trusted.py::test_G3_restart_and_stale_copy_cannot_reuse_consumed_scope[restored-db] PASSED [ 63%]
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[interrupted-authorization] PASSED [ 72%]
tests/test_s1_trusted.py::test_A01_exact_preconsume_abort_closes_with_earlier_seal[failed-preflight] PASSED [ 81%]
tests/test_s1_trusted.py::test_A01_abort_cannot_replace_consumed_quarantine PASSED [ 90%]
tests/test_s1_trusted.py::test_G2_runtime_digest_and_precommit_records_are_rechecked PASSED [100%]

S0 guard: 0 protected access attempts
============================= 11 passed in 25.62s ==============================
Batch exit 0
```

## Execution transcript for g4

```text
Exact tested commit 729ec363391a73c108d2f9d3820f02ccf0d3adc5
python -u guard.py -o addopts= -vv --basetemp=tmp-g4 (exact node IDs below)
tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science
tests/test_s1_trusted_noninterference.py::test_G4_sibling_sentinel_is_never_read_via_local_package
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /tmp/archc-pi-729ec36.9FrSJE/venv/bin/python
rootdir: /tmp/archc-pi-729ec36.9FrSJE/source
configfile: pyproject.toml
collecting ... collected 2 items

tests/test_s1_trusted_noninterference.py::test_G4_earlier_sealed_foreign_outcomes_do_not_change_target_science PASSED [ 50%]
tests/test_s1_trusted_noninterference.py::test_G4_sibling_sentinel_is_never_read_via_local_package PASSED [100%]

S0 guard: 0 protected access attempts
============================== 2 passed in 48.65s ==============================
Batch exit 0
```

## 89 retained historical independent nodes

Derived by removing the 13 executed existing IDs from ENG’s exact 102-ID independent inventory. [ENG inventory](https://github.com/bershaa0/thesis-agentic-semcom/blob/921ea01f9ed55e266301bf595e903f35bfa5b890/handoffs/artifacts/ENG_S1_architecture_C_correction_1_test_inventory.md)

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
tests/test_s1_trusted.py::test_G2_tampered_result_still_fails_with_consistent_outer_digest
tests/test_s1_trusted.py::test_G3_validated_result_sealed_once_with_actual_private_files
```
