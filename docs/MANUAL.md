# MANUAL: how to create and run Chats and Works (and which model level for each)
Last verified against OpenAI help pages: 2026-11-30. OpenAI renames models and moves limits often (a Chat/Work shared-usage change was announced for December 2026). **Trust your own model picker over this file** and update section 9 when it changes.

## 1. Vocabulary
| Term | Meaning here |
|---|---|
| **Chat** (ChatGPT "Chat" toggle) | Fast conversation. You paste context, it answers. Cheapest. Use for thinking, design, review, writing. |
| **Work** (ChatGPT "Work" toggle) | Agent for longer multi-step jobs that returns a finished deliverable. It can use project context and, on desktop, a local folder. Uses far more of your allowance than a chat. |
| **Codex** (desktop app) | Coding agent that works inside a local folder (your repo). Work and Codex share one usage pool on Plus. |
| **Lane** | One of 5 roles: PLAN, DATA, COMMS, EXP, WRITE (see HOWTO.md). |
| **Level** | The thinking setting in the model picker: Instant < Medium < High (< Extra High / Pro, not on Plus). |
| **Bundle** | The context file built by `tools/make_context.py`. |

## 2. The one decision rule
> **Is this something to *answer* or a *job to hand off*?**
> - Answer, discuss, review, design, draft -> **Chat**
> - Edit many files, run tests, run an experiment grid, produce a finished artifact -> **Work / Codex**, with a stop condition

Never start in Work to "think". Think in Chat, then hand a precise brief to Work.

## 3. Which level for which question (Plus plan)
Start at the lowest level that fits; escalate only after one failed retry.
| Task type | Surface | Level |
|---|---|---|
| Reformat, commit message, tidy STATE.md, rename, small regex | Chat | Instant |
| Write/fix one function, write a pytest, explain an error, edit one thesis paragraph | Chat | Medium |
| Leakage review, experiment design, stats choice, agent/expected-loss design, related-work gap argument, debugging a budget-overspend bug | Chat | **High** |
| Implement a phase across several files and run tests | Codex/Work (repo folder) | Medium |
| Run a budget x policy grid and save tables/figures | Codex/Work (repo folder) | Medium |
| Anything needing Extra High or Pro | Not on Plus. Split the problem into smaller Chat steps at High instead. |

Notes: on Plus, Instant does **not** switch itself to Thinking for hard questions, and "think harder" in the prompt does not change the level. Pick the level in the picker yourself. If you hit a thinking limit, ChatGPT may fall back to another model, so recheck the picker before pasting big context.

## 4. Lane matrix (also printed by make_context.py as "RUN WITH")
| Lane | Default surface | Default level | Escalate when |
|---|---|---|---|
| `[PLAN]` | Chat | High | (already High) |
| `[DATA]` | Chat for design; Codex on repo for code | Medium | leakage or calibration doubts -> High |
| `[COMMS]` | Chat for design; Codex on repo for code | Medium | policy logic or budget bugs -> High |
| `[EXP]` | Codex/Work to run; Chat to plan stats | Medium (run) / High (plan) | stats or pre-reg questions -> High |
| `[WRITE]` | Chat | Medium | gap/novelty argument -> High; polish -> Instant |

## 5. How to create a CHAT (3 minutes)
1. In ChatGPT open Project **Thesis**, choose **Chat**.
2. Terminal: `python tools/make_context.py --role <lane> --task "<one line>" --files <1-2 files>`
   It prints `RUN WITH` (surface + level) and the token estimate. Over ~6k tokens: drop files.
3. Set the level in the model picker as printed.
4. Paste `.context_out/<lane>.md`, **deleting the "RUN WITH" block**, as the first message.
5. Rename the chat `[LANE] short task`.
6. Work in small steps. Ask for diffs/functions + pytest for named files.
7. Finish: type `handoff`. Paste the block into `context/01_STATE.md` (rewrite) and `02_DECISIONS.md`, commit.
8. Close the chat. Do not reuse it for a different task. Open a new one after ~15-20 turns.

## 6. How to create a WORK task (agent job)
Work can run long and spend a lot of allowance, so brief it like a contract.
1. Make sure the Chat step has produced a clear plan (design done in Chat).
2. ChatGPT -> toggle **Work** (desktop: top-left menu ChatGPT, then toggle). The toggle appears on a **new** task; you generally cannot convert an existing chat into Work.
3. From Project **Thesis** choose **Work** (so it gets project context). On desktop open the **repo folder** as the local folder.
4. Pick the model/effort in the composer (Plus: Medium; High only for hard logic).
5. Paste the brief below. Keep it short; the repo files carry the rest.
6. Review the result, run `pytest` yourself, `git diff`, then commit. Never merge agent output unreviewed.

**Work brief template**
```
LANE: <DATA|COMMS|EXP>        PHASE: <n>
GOAL: <one sentence>
READ FIRST: context/00_CONTEXT.md, context/01_STATE.md, configs/default.yaml
YOU MAY EDIT: <exact paths>
DO NOT TOUCH: configs/default.yaml values, scoring windows, predictor (frozen), anything under data/
DELIVERABLE: <files + tests passing + a 10-line summary>
STOP WHEN: all tests pass OR after <N> attempts; if a frozen choice must change, STOP and ask.
LOG: append a handoff block at the end (context/templates/handoff.md).
```
**Example (Phase 1):** GOAL: implement `load_cmapss` sanity check script `tools/check_fd001.py` verifying 100 engines and 20631 rows. YOU MAY EDIT: tools/check_fd001.py, tests/test_data.py. STOP WHEN: tests pass.

## 7. Questions this manual answers (lookup)
| Question | Answer |
|---|---|
| Which model for planning a hypothesis test? | Chat, High |
| Which for writing the byte ledger test? | Chat, Medium (or Codex Medium if multi-file) |
| Which for checking my split for leakage? | Chat, High, send only data.py |
| Which for running all policies at 4 budgets? | Codex/Work, Medium, with a stop condition |
| Which for the literature section? | Chat, Medium to draft, High for the gap argument; verify every citation yourself |
| Which for fixing a typo or formatting a table? | Chat, Instant |
| Should I use Work to brainstorm? | No, use Chat |
| Should I keep one long chat for the whole thesis? | No, one chat per task, handoff then close |
| It forgot a rule mid-chat | Start a new chat with a fresh bundle |
| I hit a usage limit | Drop to Instant for trivial work, shorten bundles, move big runs to a later window |

## 8. Token and usage rules
- Bundle size target: 1.5-3k tokens. Files, not repo dumps. Never paste raw data.
- Work/Codex spend most. Use them only for multi-file or run-and-verify jobs; plan in Chat first.
- Put numbers in `configs/default.yaml`; chats read one source of truth.
- Prefer many short tasks over one giant one: each ends with handoff + commit.
- Plus is an individual plan; keep the repo private and check your university's AI policy and data rules.

## 9. Model sheet (UPDATE THIS SECTION when ChatGPT changes) - verified 2026-11-30
- Picker levels in Chat: Instant, Medium, High, Extra High, Pro. Which appear depends on plan and rollout.
- Plus (per OpenAI help pages): Medium and High included; Extra High and Pro in Chat not included. Pro-tier GPT-6 Pro is on Pro/Business/Enterprise.
- GPT-6 is rolling out to Plus; if it is absent from your picker, the GPT-5.6 family is the fallback. Names in the picker win.
- Work and Codex on Plus include limited GPT-6 Astra usage; GPT-6.1 Terra is a Work/Codex option, not in Chat. Work/Codex usage is metered separately now and is scheduled to be shared with Chat from December 2026.
- Rule of thumb that survives renames: **Instant = trivial, Medium = default, High = reasoning/design/review.**
- Official sources: help.openai.com articles "GPT-6 and other models in ChatGPT" and "ChatGPT Work and Codex".
