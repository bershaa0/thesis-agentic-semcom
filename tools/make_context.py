#!/usr/bin/env python3
"""Build a token-lean context bundle to paste/upload into a new ChatGPT chat.

Usage:
  python tools/make_context.py --role data-eval
  python tools/make_context.py --role comms-agent --files src/thesis_lab/messages.py --decisions 5
Output: .context_out/<role>.md (also printed size). Token estimate = chars/4 (rough).
"""
import argparse, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUDGET_WARN = 6000

def read(p):
    return (ROOT / p).read_text(encoding="utf-8")

def last_decisions(n):
    txt = read("context/02_DECISIONS.md")
    entries = re.split(r"(?m)^(?=## D-\d+)", txt)
    entries = [e for e in entries if e.startswith("## D-")]
    return "".join(entries[-n:]) if n else ""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--role", required=True, help="file name in context/roles without .md")
    ap.add_argument("--files", nargs="*", default=[], help="extra repo files to include")
    ap.add_argument("--decisions", type=int, default=3, help="how many latest decisions to include (0 = none)")
    ap.add_argument("--task", default="", help="one-line task for this chat")
    a = ap.parse_args()

    parts = [("PROJECT CONTEXT", read("context/00_CONTEXT.md")),
             (f"ROLE: {a.role}", read(f"context/roles/{a.role}.md")),
             ("CURRENT STATE", read("context/01_STATE.md"))]
    d = last_decisions(a.decisions)
    if d:
        parts.append(("LATEST DECISIONS", d))
    for f in a.files:
        parts.append((f"FILE: {f}", "```\n" + read(f) + "\n```"))
    if a.task:
        parts.append(("TASK FOR THIS CHAT", a.task))
    try:
        r = json.loads(read("context/routing.json")).get(a.role)
    except Exception:
        r = None
    if r:
        parts.insert(0, ("RUN WITH (for you, delete before sending)", f"Surface: {r['surface']} | Level: {r['level']} | Escalate: {r.get('escalate','-')} | {r['note']}"))
    out = "\n\n".join(f"<<< {t} >>>\n{b.strip()}" for t, b in parts)
    out_dir = ROOT / ".context_out"; out_dir.mkdir(exist_ok=True)
    path = out_dir / f"{a.role}.md"; path.write_text(out, encoding="utf-8")
    tok = len(out) // 4
    print(f"wrote {path.relative_to(ROOT)}  ~{tok} tokens")
    if r:
        print(f"RUN WITH -> Surface: {r['surface']} | Level: {r['level']} | Escalate: {r.get('escalate','-')}")
    if tok > BUDGET_WARN:
        print(f"WARNING: bundle > {BUDGET_WARN} tokens. Drop --files or trim STATE.md.", file=sys.stderr)

if __name__ == "__main__":
    main()
