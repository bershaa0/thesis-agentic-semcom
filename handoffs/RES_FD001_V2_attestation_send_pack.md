# PLNR / RES — FD001 V2 ready-to-send private message pack

**Prepared:** 2026-12-13  
**Repository:** private project repository  
**Branch:** `res/fd001-v2-attestation-reconciliation`  
**Purpose:** establish the V1 human access/recipient roster and obtain individual factual statements.  
**Status:** drafts only. No message is represented as sent or delivered.

## Sending order and status

| Order | Recipient | Can send now? | Missing prerequisite |
|---:|---|---|---|
| 1 | Project/system administrator who controls the V1 host/account audit records | YES, if you already have their approved private contact route | If no contact route is known, obtain it from the project owner; do not guess an email |
| 2 | ENG lead / team private channel | YES, if the existing ENG private channel is available | ENG must name each human reviewer/recipient and their private contact route |
| 3 | RES lead / team private channel | YES, if the existing RES private channel is available | RES must name each human reviewer/recipient and their private contact route |
| 4 | Amir — researcher statement | YES, self-completion; existing form is ready | Complete full identity, access period, evidence basis, signature/date; use approved private return channel |
| 5 | Amir — proposed custodian | NOT YET as an addressed attestation | Administrator/project owner must confirm appointment, authority, custody period and private contact route; researcher must confirm whether this is the same person as researcher |
| 6 | Amir — proposed iot operator/root administrator | NOT YET as an addressed attestation | Administrator must corroborate account/session-to-human mapping and access period; if more than one person, each receives a separate request |
| 7 | Each ENG/RES reviewer and every additional direct/onward recipient | NOT YET | Need each full natural-person identity, what they received, access/receipt period and verified private delivery route |

Do not send personal identity/access records through a public GitHub issue. Use the approved private project channel.

---

## 1. Message to project/system administrator

**Can send now:** YES, if you have the administrator's existing approved private contact route.

**Subject:** FD001 V1 — request to corroborate iot and privileged-access roster

Hello,

I am reconciling the custody and information-exposure record for the failed FD001 V1 SHIFT execution. Please help establish the actual human access roster using existing administrative records only. This is a documentary request; please do not open, extract, inspect or disclose protected scientific payloads or comparative outcomes.

The current researcher-provided lead identifies Amir as the person behind the Unix account iot and as the proposed custodian, but this is not yet corroborated. Please verify or correct it rather than treating it as established.

Please provide, through the approved private channel:

1. Every natural person who used, logged into, administered, supported, sudoed, or otherwise held root-equivalent or delegated privileged access to the relevant host/account during the V1 execution and subsequent quarantine period.
2. For each person: full name, role/authority, account(s) used, access start/end times with timezone, and the basis for mapping the account/session to that person. Please distinguish interactive login, service execution, sudo/root activity and delegated access where records permit.
3. The appointed V1 custodian's full identity, appointment/authority, custody period, any delegates, and the records that establish this.
4. Every human recipient/viewer of V1 operational metadata or evidence, including job/runner logs, dashboards, failure/progress status, filesystem/resource diagnostics, repository or issue handoffs, messages, exports, downloads, copies, backups and onward disclosures. Identify what each person received or could access and when.
5. The existing non-outcome records supporting the mapping: authentication/session logs, sudo/audit logs, host/account administration records, ACL and group history, dashboard/viewer access, repository/message recipient records, export/copy/backup records, runner/job access records, quarantine inventory/hash, quarantine ACL/read/copy history and retention records.
6. Whether folds 1–4 or TEST were ever staged, made accessible, released or accessed, and which records support that answer.

Please preserve original records and report retention gaps, missing logs, clock/timezone limitations and any account that cannot be mapped to a human. Do not infer that Amir was the only operator or recipient merely because that name was supplied as a lead.

Please return the records or a record index, identifying the source, date range, custodian and any limitations. No scientific payload or comparative result is requested.

Thank you.

---

## 2. Message to ENG lead

**Can send now:** YES, to the existing ENG private team channel or known ENG lead.

**Subject:** FD001 V1 — identify actual ENG human reviewers and evidence recipients

Hello ENG,

For the FD001 V2 custody/exposure reconciliation, please identify the actual natural persons (not role labels or GitHub account names) who performed ENG review or received V1 evidence/operational metadata.

For each person, please provide:

1. Full name and role at the time.
2. Whether the person was AI-assisted, an automated agent, or a human reviewer. If work was AI-assisted and no human reviewer performed the review, state that explicitly; do not invent a human reviewer. Identify every human who supplied instructions, operated the agent, supervised the work, received its outputs, or otherwise saw the material.
3. Exactly what the person or system received or could access: V1 handoffs, failure reports, job/runner status, logs, manifests, resource/filesystem diagnostics, dashboards, repository commits/issues, partial artifact metadata, or other material. Distinguish metadata from scientific payload/outcomes.
4. When they received or accessed it (date/time/timezone or best available period), and through which account, system, channel or repository.
5. Any forwarding, exports, copies, downloads, screenshots, backups or onward recipients known to ENG.
6. The approved private contact route for each human, or a statement that the route is unknown.
7. Existing records that corroborate review/receipt: review assignments, review comments, messages, access logs, tool/session records, delivery records and repository audit metadata. Please do not open protected scientific payloads or comparative outcomes.

Please distinguish a human who authored/approved a review from a person who merely received a later report. If the role was AI-assisted, state the agent/tool identity and identify the humans who actually interacted with or received its output.

Please return a person-by-person roster and identify unknowns. This is a factual access reconciliation, not a request to assert non-exposure without evidence.

Thank you.

---

## 3. Message to RES lead

**Can send now:** YES, to the existing RES private team channel or known RES lead.

**Subject:** FD001 V1 — identify actual RES human reviewers and evidence recipients

Hello RES,

For the FD001 V2 custody/exposure reconciliation, please identify the actual natural persons who performed RES review, received the V1 failure record, or handled any V1 operational metadata.

For each person, please provide:

1. Full name and role at the time.
2. Whether the work was performed by a human, AI-assisted workflow, or automated agent. If no human reviewer performed a particular review, state that explicitly. Identify all humans who instructed, operated, supervised or received the agent's output.
3. Exactly what was received or accessible: V1 failure disposition, ENG handoff, job/runner status, logs, manifests, resource/filesystem diagnostics, dashboards, repository commits/issues, partial artifact metadata, or other material. Distinguish operational metadata from scientific payload/outcomes.
4. Date/time/timezone or best available access/receipt period and the system, account, channel or repository used.
5. Any onward sharing, exports, downloads, copies, screenshots, backups or additional recipients known to RES.
6. The approved private contact route for each person, or state that it is unknown.
7. Existing review assignments, comments, correspondence, access/delivery records and other non-outcome evidence supporting the roster.

Please do not infer a person from the generic label RES or from GitHub commit authorship. Do not open protected scientific payloads or comparative outcomes. Return a person-by-person list and clearly mark unresolved facts.

Thank you.

---

## 4. Message for Amir — complete the existing researcher form

**Can send now:** YES, self-completion.

Existing form:
`handoffs/attestations/requests/RES_V2_request_Amir_researcher.md`

Private repository link:
https://github.com/bershaa0/thesis-agentic-semcom/blob/res/fd001-v2-attestation-reconciliation/handoffs/attestations/requests/RES_V2_request_Amir_researcher.md

**Message:**

I am completing the FD001 V1 researcher factual attestation for the V2 custody/exposure reconciliation. I will complete the existing form in my own name, state my actual access period and accounts, identify all V1 artifacts and operational metadata I personally accessed or shared, disclose any direct or indirect scientific outcome exposure and any decisions influenced by the information, identify all recipients and onward recipients known to me, and describe the factual basis for quarantine and TEST statements. I will mark unknowns explicitly, identify supporting non-outcome records, and sign/date the statement. I will not make claims about another person's access or sign on another person's behalf.

The form must be returned through the approved private channel. A Git commit of an unsigned template is not a returned attestation.

---

## 5. Individual addressed request — use only after identity and route are verified

**Can send now:** NO, not to an unnamed person. Once the administrator/ENG/RES identifies a person and supplies a verified private route, duplicate the relevant existing request form and replace the placeholders below.

**Subject:** FD001 V1 — individual factual custody and exposure statement requested

Hello [FULL NATURAL-PERSON NAME],

You have been identified by [SOURCE / ROLE OWNER] as a person who [SPECIFIC ROLE OR RECEIPT / ACCESS BASIS] in relation to the FD001 V1 execution and its operational evidence.

Please complete the attached individual request in your own name. The existing form is: [EXACT REQUEST FORM PATH / PRIVATE LINK].

Please state your full identity, role, accounts, exact access/receipt period with timezone, what you personally accessed or received, any copying or onward disclosure, whether you saw/heard/inferred/used comparative scientific outcomes, what operational metadata you saw and whether it influenced any decision, your knowledge of quarantine and TEST access, supporting records, exceptions and unknowns. Please do not sign for another person or make assumptions about another person's exposure.

Please return a signed and dated response through [VERIFIED APPROVED PRIVATE RETURN ROUTE] by [AGREED DATE, IF SET]. If you cannot verify a fact, state UNKNOWN and identify the records/person who may be able to establish it. Do not open protected scientific payloads or comparative outcomes to answer.

Please confirm receipt so the request can be tracked accurately.

Thank you.

### Required per-person delivery record

- Recipient full name: [VERIFIED]
- Role: [VERIFIED]
- What they received/accessed: [SPECIFIC]
- Access/receipt period: [VERIFIED OR UNKNOWN]
- Source identifying recipient: [RECORD / PERSON]
- Verified private delivery route: [VERIFIED]
- Request form: [ROLE-SPECIFIC FORM]
- Drafted: YES / NO
- Delivered: YES / NO — date/time/channel/evidence
- Returned: YES / NO — date/signature/evidence
- Contradictions or missing facts: [DETAILS]

---

## 6. Existing individual forms — ready as templates

- Researcher: `RES_V2_request_Amir_researcher.md`
- Proposed custodian: `RES_V2_request_named_custodian.md`
- Proposed iot operator/root administrator: `RES_V2_request_iot_operator_root_admin.md`
- Each ENG reviewer: `RES_V2_request_ENG_reviewer.md`
- Each RES reviewer: `RES_V2_request_RES_reviewer.md`
- Each additional direct/onward recipient: `RES_V2_request_each_additional_recipient.md`

All six are request templates, not evidence of delivery. Use one separate signed response per natural person, even if the same person held multiple roles. Do not collapse roles or statements.

## 7. Privacy, evidence and gate controls

- Send identities, access periods, session mappings, correspondence and signed forms only through the approved private project channel.
- The GitHub repository is private; do not copy this material into a public issue or public repository.
- Preserve source logs and timestamps. Do not alter, prune or overwrite records.
- Do not inspect protected scientific payloads, outcomes or V1 partial scientific artifacts to answer these questions.
- A missing log is a gap, not proof of no access.
- A role label, account name or researcher lead is not an authenticated natural-person mapping.
- No request is DELIVERED until there is evidence of delivery; no response is RETURNED until a signed, dated statement is actually received.
- V1 remains terminal STOP. V2 adoption, lock, custody release, registry approval and SHIFT remain separate HOLD decisions. TEST remains gated on accepted all-five SHIFT and separate clearance.
