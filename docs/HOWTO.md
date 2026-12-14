# HOWTO: Git + ChatGPT Plus + multi-chat workflow

## 0. Core idea (why this is token-friendly)
ChatGPT chats do not share memory reliably, and long chats get expensive and sloppy. So:
**the repo is the memory, chats are disposable workers.** Each chat gets a small, fixed "context bundle" (~1.5-3k tokens), does ONE task, ends with a `handoff` block, and that block is committed back into the repo.

| Tier | What | Tokens | When it goes into a chat |
|---|---|---|---|
| 0 | `00_CONTEXT.md` + role + `01_STATE.md` (+ last 3 decisions) | ~1.5-2k | Always (via `make_context.py`) |
| 1 | The 1-2 files being edited | 0.5-3k | Only what the task touches |
| 2 | Full proposal, literature, old results | big | Never pasted. Reference by section |

## 1. One-time git setup
```bash
cd thesis-agentic-semcom
git init -b main
git add . && git commit -m "chore: initial workspace"
```
Create an **empty, PRIVATE** repo on github.com (no README/license), then:
```bash
git remote add origin https://github.com/<you>/thesis-agentic-semcom.git
git push -u origin main
# or with GitHub CLI:  gh repo create thesis-agentic-semcom --private --source=. --push
```
Keep the repository private until your university allows publishing. The canonical training file is checked in at `data/train_FD001.txt`. Verify its configured path and identity as described in `data/README.md`.

Python: `python -m venv .venv`, activate, `pip install -e ".[dev]"`, `pytest`.

## 2. One-time ChatGPT Plus setup
1. In ChatGPT create a **Project** named `Thesis`.
2. Paste `context/chatgpt_project_instructions.md` into the Project's instructions.
3. (Optional) upload `context/00_CONTEXT.md` as a project file. Still paste bundles into chats: that guarantees the chat sees the *current* STATE.
4. Project/memory features and limits change; check your current ChatGPT UI. The workflow below needs only "paste a message", so it works either way.

## 3. The five chat lanes (do not add more)
| Lane (chat prefix) | Role file | Phases | Open when |
|---|---|---|---|
| `[PLAN]` | planner | all | weekly, before supervisor meetings, any scope/decision question |
| `[DATA]` | data-eval | 1-2 | loader, splits, scorer, predictor |
| `[COMMS]` | comms-agent | 3-4 | packets, budgets, baselines, monitor agent |
| `[EXP]` | experiments | 5-6 | runs, stats, figures |
| `[WRITE]` | writing | all | one thesis section or lit review item per chat |

Rule: **one chat = one task.** Name it `[LANE] task`. When it ends, you close it. Never continue a finished task in the same chat; open a new one with a fresh bundle.

## 4. The daily loop
```bash
git checkout -b phase/1-data-scorer              # branch per phase/task
python tools/make_context.py --role data-eval --task "load FD001, verify 100 engines" --files src/thesis_lab/data.py
```
1. Open `.context_out/data-eval.md`, paste into a new chat inside the Project, as the first message. The tool prints the token estimate and warns above ~6k.
2. Work. Ask for code as full functions or diffs for named files + a pytest.
3. Copy code into the repo, run `pytest`. Fix with the SAME chat only while the task is the same.
4. When done type **`handoff`**. Paste the result into `context/01_STATE.md` (rewrite, don't append) and add any `D-xxx` entries to `context/02_DECISIONS.md`.
5. Commit:
```bash
git add -A && git commit -m "code: FD001 loader + sanity check (data-eval)"
git push
```
6. Task done on the branch -> `git checkout main && git merge phase/1-data-scorer && git tag phase-1-done && git push --tags`.

## 5. Token-saving rules
- Rewrite STATE.md each handoff; keep it < 400 tokens. Old history lives in git and DECISIONS.md.
- Send files, not the whole repo. Never paste data, logs or the full proposal; send a 20-row sample or a summary table.
- Start a new chat after ~15-20 turns, or when answers start forgetting rules.
- Ask for diffs, not full-file rewrites, once a file exists.
- Put stable facts in `00_CONTEXT.md` (edit it only when a frozen decision changes).
- Put numbers in `configs/default.yaml`, not in prose, so every chat reads one source.

## 6. Research-integrity rules (built into the workflow)
- **Frozen choices** (predictor, windows, splits, byte accounting) change only through a `DECISIONS.md` entry + commit.
- **Pre-register**: fill `experiments/PREREG.md`, commit, tag `prereg-locked` BEFORE final held-out runs.
- Save config, seed and `git rev-parse HEAD` with every run.
- Verify every citation against the original; the literature table has a `Verified?` column.
- Check your university's rules on AI assistance and disclose use as required. You are responsible for all code and text.

## 7. Commit prefixes
`code:` `exp:` `thesis:` `docs:` `state:` `fix:` e.g. `exp: periodic baseline b100 (comms-agent)`.

## 8. Suggested first week
1. Setup git + data. 2. `[DATA]` chat: real loader, 100-engine check, cycle-count sanity check. 3. `[PLAN]` chat: confirm "agentic" definition with supervisor, fill D-00x dates. 4. Tag `phase-1-done`.
