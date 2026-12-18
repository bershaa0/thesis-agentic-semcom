# FD001 V2 Architecture C offline customization

The affected regression and authenticated source transfer cover implementation `37d4c15396efd3f6564c2915af40b8413a01f637`. Detached image customization awaits the separate owner authorization tracked by PLNR. The latest PLNR entry checked for this report records that the previous approval covered pool provisioning and original-image acquisition. The ENG review accepts candidate preparation and conditional offline readiness. [PLNR Issue #10 update](https://github.com/bershaa0/thesis-agentic-semcom/issues/10#issuecomment-7842824971) · [PLNR register](https://github.com/bershaa0/thesis-agentic-semcom/blob/8a9bf7dca13cd71b8dba3a32ae942d4dfb97fef9/evidence/plnr/fd001-v2-deployment-dependency-register.json) · [ENG review](https://github.com/bershaa0/thesis-agentic-semcom/blob/61866550ddecf10f72a67aeb1a0fb0fa10dfc6e0/handoffs/ENG_FD001_V2_architecture_c_deployment_review_20261218.md)

## Affected regression

Both suites ran from a detached checkout of the exact implementation with Python 3.13.5. Generated fixtures exercised the controller, runtime validation, guest output reserve, resource admission and custody, including synthetic Recovery02 inputs. The raw JUnit and command output record each suite; the runtime receipt identifies the local executable and packages. An additional `controller.config` check with the staged CPython validated the actual candidate runtime record and its exact controller manifest. [Regression index](../evidence/cdx/fd001-v2-offline-customization/regression.json) · [Staged runtime check](../evidence/cdx/fd001-v2-offline-customization/controller-runtime-v2.json)

| Suite | Passed | Runtime |
| --- | ---: | ---: |
| Controller, trust workflow and output reserve | 51 | 606.51 s |
| Guest runtime, admission and custody | 53 | 455.01 s |

## Authenticated host transfer

The authenticated checkout exported selective Git proofs to a 456,353-byte archive. On `rancher-server`, the unprivileged receiver checked the archive against the sender digest, verified the exact commit and 128 selected Git blobs, and rebuilt the 45-member controller export and the inert watchdog dry-run. The transfer contained code, configuration, tests and manifests.

| Identity | SHA-256 |
| --- | --- |
| Transfer archive | `a27d9704fdcd57239e8ffcf5fbefb6d91129ce5baf997a115dc38312d575310f` |
| Transfer member manifest | `d97b1f595bea6ccd3fe545073a167933f89d523134eb740339edd77fb45313e8` |
| Controller source manifest | `2e786fbd409fdd759e2d03cfda55c645d9f4f61d35d4926d7aa880c5bd6e3deb` |
| Watchdog bundle source manifest | `dc628906fee07801e59abf5aec87fd06c33667e426dba85ba8c06bb8754779c8` |
| Watchdog dry-run result | `3eabb4e8c93ea6d63018f92a404faf1b58679b89261b0357c993e68f7adb27b7` |

[Source transfer receipt](../evidence/cdx/fd001-v2-offline-customization/source-transfer.json)

## Offline build staging

The local workspace rechecked all 21 locked build inputs and verified every one of the 12,991 staged payload entries against the accepted manifest SHA-256 `8e8daeb48c1d3e527aa8900f65963debb1e1e30b6caf505ec1dee16d7f9199b3`. The real controller decoded and validated runtime record SHA-256 `dc3703298345e2d5ace3f0c5b20ba40d7e1305fba534052aa7a309713ac3f00b` using the pinned candidate interpreter. [Build input verification](../evidence/cdx/fd001-v2-offline-customization/local-build-inputs.json) · [Payload verification](../evidence/cdx/fd001-v2-offline-customization/local-payload-verification.json)

The first publisher download on `rancher-server` reached its timeout. The ranged transfer recovered using the same locked URLs, and the host independently verified all 21 complete artifacts by byte count and SHA-256. SentinelX job `job_74041e1a1ee9` reproduced the exact payload manifest and runtime, verified the disabled worker in the staged tree, and removed the partial inputs from the first attempt. Staging occupied 603,496,448 B. The host root filesystem had 683,699,994,624 B available out of 982,240,026,624 B after staging. These readings cover the unprivileged host staging tree. [Initial attempt](../evidence/cdx/fd001-v2-offline-customization/initial-host-staging-attempt.json) · [Host staging receipt](../evidence/cdx/fd001-v2-offline-customization/host-staging-receipt.json)

## Detached image

No candidate copy or attachment was created, and no existing image, pool or service was modified. ENG's independently verified pristine Canonical intake remains the reference, with SHA-256 `ce8aacfc51dca2628edf87901336f21d0443bb9961d8523e727f33d76c2c77e2`. The customized image SHA-256, filesystem geometry and allocation, guest ABI, file ownership and permissions, disabled worker, mask readbacks and mount/detach cleanup remain pending. After recorded authorization, the exact guest-runtime README governs customization of a fresh detached copy, including the 4 GiB allocated limit per copy and 20% host-wide free-space floor. HOLD01–HOLD04 remain CLOSED. No guest launch, protected data access, SHIFT, TEST, production activation or Minikube modification occurred. [Guest-runtime README](https://github.com/bershaa0/thesis-agentic-semcom/blob/37d4c15396efd3f6564c2915af40b8413a01f637/operational/s2/guest-runtime/README.md) · [Machine-readable status](../evidence/cdx/fd001-v2-offline-customization/customization-status.json) · [Evidence checksums](../evidence/cdx/fd001-v2-offline-customization/SHA256SUMS)
