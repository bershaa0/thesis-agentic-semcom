# S2 telemetry correction verification

Base commit `1053f859cc46086552d6b0f3e7c6c55cd3c6b734`.
Recovery01 job `job_b23b05ed7983` is the operator-reported failure.
The job and its private ledger were unavailable in this checkout.

## Export and transition

The staged Git archive and independent regression inventory both produced
45 members and GNU manifest SHA-256
`34a5ba6bfb7f7df09c6912b0e6cd5f40d8763f3219d30768e2d0b8290feef059`.
The previous export was
`89355aa3ce24c4a13524ba7b13c223b5d221b70aaed9d8b8e53aca6d5327ed47`.
The transition normalizes only the current s2_trusted.py entry to its
base digest for the embedded comparison. It requires the actual manifest
hash in runtime.json and reconstructs the original accepted runtime hash
by replacing only code. Obtain the new runtime hash from the real build.
Neither a dependency change nor a different freeze is authorized.

## Focused regression results

On the development container with Python 3.12.14, nine tests passed and
two were deselected. This selection excludes scientific execution.

```bash
PYTHONPATH=src:tools python -m pytest -q tests/test_s2_protected_controller.py::TelemetryTests \
  -k 'worker_units or exact_source or historical_shift or detached_inventory or observer_identity or cleanup_failure or quota_absence or code_only or recovery_requires'
```

These cover absent versus unlimited or finite quota, malformed readings,
required counters, worker identity, OOM, observer gaps, optional accounting,
detached inventory, cleanup, exclusive smoke launch, mixed input rejection,
recovery boundaries, missing receipt and source/runtime substitution.
The local Linux probe read real cgroup usage, memory events and procfs RSS,
computed the 2 MiB marker and rejected worker admission outside the service.

## Operational status

**Guest qualification pending.** This container has no KVM device, libvirt,
guestfish, running systemd manager or approved guest interpreter. No guest
receipt, Recovery01 readback or TEST admission is claimed. Use the single
[code-only smoke procedure](../operational/s2/architecture_c/README.md#recovery02-code-only-telemetry-smoke)
in the actual guest environment. Retain the receipt and completion witness
for review before proposing a new registry.
