# FD001 V2 WRK-02 generated staging lane

On `rancher-server`, PID 1 dispatches each admitted generated job into an instance of `fd001-v2-wrk02-staging@.service` under `system.slice`. A short SentinelX operation can submit, inspect or cancel the job. The systemd instance continues independently of the submission call and its background limits.

The dispatcher accepts only the built-in `normal` and `long` Python workloads. The staging unit, code and state use dedicated paths. The original controller and the host's SentinelX agent service are outside this deployment.

## Policy and receipts

- One durable admission reservation covers each job until cleanup succeeds. An overlapping submission returns `busy` and starts no unit. Failed dispatch and unresolved cleanup retain the reservation.
- Each instance runs with `RuntimeMaxSec=2400s` and `Restart=no`. The timer is measured from the unit's systemd active-entry timestamp. Submission, main-process launch, and active entry are separately recorded. Systemd has a separate 15-second stop budget.
- The cancellation command records the target invocation before requesting a job-scoped stop. Explicit cancellation and expiry both run the same `ExecStopPost` verifier. It signals remaining members of that exact generated cgroup by pidfd, then checks cgroup membership and the recorded PIDs with their process start times.
- Each job records its request, process identities, result, cleanup times and any survivors in `/var/lib/fd001-v2-wrk02-staging/<job-id>/`. The status response includes the SHA-256 of the receipt on disk. A successful receipt precedes release of the reservation. A failed cleanup receipt and the matching reservation require operator reconciliation before admitting anything else.

## Fresh staging installation

Use an idle host with a systemd system manager, cgroup v2, Linux pidfds and Python 3. From this directory, as the authorized root operator, install only into an empty staging location.

```sh
install -d -m 0700 /opt/fd001-v2-wrk02-staging /var/lib/fd001-v2-wrk02-staging
install -m 0500 staging.py /opt/fd001-v2-wrk02-staging/staging.py
install -m 0644 fd001-v2-wrk02-staging@.service /etc/systemd/system/fd001-v2-wrk02-staging@.service
systemd-analyze verify /etc/systemd/system/fd001-v2-wrk02-staging@.service
systemctl daemon-reload
python3 -B qualify.py short
```

The published CI uses a disposable systemd runner for compilation, installation, overlap rejection, explicit cancellation and recovery. The full deadline qualification runs separately on the enrolled staging host.

## Inspect and cancel

```sh
python3 -B /opt/fd001-v2-wrk02-staging/staging.py submit long
python3 -B /opt/fd001-v2-wrk02-staging/staging.py status JOB_ID
python3 -B /opt/fd001-v2-wrk02-staging/staging.py cancel JOB_ID
```

To qualify the actual 40-minute deadline, call `python3 -B qualify.py start-deadline`. Save the job ID, `ActiveEnterTimestampMonotonic` and `InvocationID` from its output. Once the full deadline has elapsed, call `python3 -B qualify.py finish-deadline JOB_ID ACTIVE_ENTER_USEC INVOCATION_ID`. That check joins the original dispatch to the timeout receipt and submits a fresh recovery job.

## Rollback

Confirm that `active.json` is absent and no staging job is active before rolling back. Archive the dedicated unit template and code out of the systemd search path and run `systemctl daemon-reload`. Preserve the job state and receipts. The pre-correction revision is archived on the host for audit under `/opt/fd001-v2-wrk02-staging/rollback-v1`. Its cancellation test failed, so the rollback baseline for removing this staging deployment is the prior absence of the staging unit.
