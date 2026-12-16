# FD001 V2 host watchdog candidate

This bundle is for ENG and PLNR review. It builds on PLNR candidate
`70b0470460ea15b26091abb35d7c40b01662c2c6`. The two unit templates
provide a 2,400-second outer deadline, 15-second stop grace, control-group
kill and no restart. The controller retains its inner 1,800-second ceiling.
The candidate assigns 5 GiB and four CPU equivalents to each controller or
cleanup unit. QEMU allocation and identity continue to be checked by the
Architecture C controller. There is one flock across folds and roles.

The dispatcher caches a durable lease before launching its child. A resource
rejection receives a durable terminal receipt and does not consume fold
authority. A timeout or controller failure triggers the independent cleanup
unit. It verifies the fold unit invocation, checks cgroup emptiness, acquires
the same lock and reconciles only the failed fold's exact pending media
intent. Unknown guest or media state leaves the lease blocking. Requests
survive reboot in a root-owned directory. If systemd has lost the original
invocation across reboot or cleanup has only partially committed, preserve
the request, lease, receipts and media records for exact operator
reconciliation. Neither the service nor the installer retries workloads.

## Review and disabled installation

From the repository root, `python operational/s2/host-watchdog/bundle.py dry-run`
checks all Git blob and SHA-256 identities, the 45-member controller export and
the template properties. The installation rehearsal uses an empty disposable
filesystem root owned by root.

```sh
bundle=operational/s2/host-watchdog/bundle.py
root=$(mktemp -d)
sudo python "$bundle" install-disabled --root "$root"
sudo python "$bundle" verify --root "$root"
systemctl --root="$root" is-enabled fd001-v2-fold@.service
systemctl --root="$root" is-enabled fd001-v2-cleanup@.service
sudo sh operational/s2/host-watchdog/rollback.sh --root "$root"
```

Both queries return `masked`. The installer retains template files under
`/opt/fd001-v2-watchdog/units` and places masks under
`/etc/systemd/system`. It does not reload, register, enable or start
units. The candidate lock definition remains beside the inactive templates.
Post-install verification compares files, modes, directory ownership,
masks and required unit directives. CI parses the exact templates and
exercises a separate generated systemd service with a shortened deadline.
An accepted live integration must additionally query the loaded units'
effective properties and rehearse the actual dispatcher-to-cleanup path.

The bundle does not supply an approved runtime manifest. The fields in
`runtime-prerequisites.json` are unresolved until ENG and PLNR issue the
exact bindings. An eventual disabled installation at `--root /` requires
a root-owned acceptance file and its externally verified SHA-256. It checks
the host name and SHA-256 of the raw `/etc/machine-id` bytes before
writing. The approval file binds the exact review receipts, base image,
pool, paths, Python and controller runtime. The prepared watchdog policy
is written exclusively as `policy.json.disabled` and must match its
approved hash. The current repository includes no acceptance file.

`prepare_runtime.py` is the separately invoked offline venv builder and
verifier. It checks the Python executable and system interpreter hashes,
Python version, a root-owned wheelhouse, the hash-pinned dependency lock,
runtime ownership, `pip check` and the installed dependency inventory
digest. The inventory digest is SHA-256 over the sorted compact JSON
array of lowercase distribution names and versions, without a trailing
newline. No Python environment or dependency inventory was inferred for
`rancher-server`.

Rollback checks exact ownership, content and masks before removing an
inert installation. It preserves deployments with runtime files,
resource proofs, requests, leases, receipts or unrecognized files for
reviewed operator rollback. Activation and custodian release are outside
this package.
