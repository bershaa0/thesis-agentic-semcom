# Agentic Semantic Communication for Early Degradation Warnings (MSc thesis workspace)

Budgeted push-pull monitoring study on NASA C-MAPSS FD001. Research question: *when does it pay for a remote monitor to ask an engine for fresh information before warning?*

- **Workflow (git + ChatGPT Plus + multi-chat): `docs/HOWTO.md`  |  Chats, Works and which model level: `docs/MANUAL.md`**
- Full proposal: `proposal/proposal.md` | Compressed AI context: `context/00_CONTEXT.md`

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest                                                 # 8 tests should pass
python tools/make_context.py --role data-eval --task "FD001 loader sanity check"
```

## Layout
```
context/    AI working memory: CONTEXT (static), STATE (live), DECISIONS (log), roles/, templates/
src/thesis_lab/   data, scoring, predictor, messages, policies, agent, replay, stats
configs/    default.yaml  (frozen parameters)      tests/   pytest
experiments/ PREREG.md + runs/ (ignored)           results/ small tables + figures
thesis/     chapter drafts                         literature/ source table
tools/make_context.py   builds a token-lean bundle for a new chat
```
