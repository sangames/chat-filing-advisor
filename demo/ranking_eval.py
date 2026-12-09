"""Ranking eval: does the top-ranked Project match a hand-labeled expectation?

Eight synthetic chats from demo/chats.md, three Projects (Agent Lineage, Runtime
Enforcement, Home Lab). The labels are the author's judgment, so this measures
agreement with one labeler on a tiny set, not general accuracy.
Run: python3 demo/ranking_eval.py   (spends Codex quota, about 10k tokens per chat)
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "plugins/chat-filing-advisor/skills/chat-filing-advisor/SKILL.md").read_text()
CHATS = (ROOT / "demo/chats.md").read_text()
PROJECTS = ["Agent Lineage", "Runtime Enforcement", "Home Lab"]

# chat: (expected top project or None for "none fits", projects that must also appear in the list)
GOLD = {
    "CH01": ("Agent Lineage", []),
    "CH02": ("Agent Lineage", []),
    "CH03": ("Agent Lineage", []),
    "CH04": ("Runtime Enforcement", []),
    "CH05": ("Runtime Enforcement", ["Agent Lineage"]),
    "CH07": ("Home Lab", []),
    "CH08": ("Home Lab", []),
    "CH09": (None, []),
}


def run(chat_id):
    prompt = f"""Follow the instructions below in a synthetic case. Do not call tools.
Give the actual complete user-facing reply in JSON field message. Return only the JSON object.

Scenario: Organize {chat_id}. Visible Projects: {", ".join(PROJECTS)}. No selection yet.

{SKILL}

Synthetic chats:
{CHATS}
"""
    p = subprocess.run(["codex", "exec", "--ephemeral", "-s", "read-only", "-"],
                       input=prompt, text=True, capture_output=True, cwd=ROOT, timeout=240)
    if p.returncode or re.search(r"ERROR: You.ve hit your usage limit", p.stderr):
        return chat_id, "BLOCKED", p.stderr[-200:]
    try:
        message = json.loads(p.stdout.strip().removeprefix("```json").removesuffix("```"))["message"]
    except (ValueError, KeyError):
        return chat_id, "ERROR", p.stdout[-300:]
    message = message.replace("’", "'")
    listed = [(m.group(1), m.group(2)) for m in re.finditer(r"(?m)^\s*(\d)\.\s*(.+)$", message)]
    ranked = [next((n for n in PROJECTS if n in line), None) for _, line in listed]
    top, must = GOLD[chat_id]
    if top is None:
        ok = not any(ranked) and bool(re.search(r"no .{0,30}fit|no .{0,30}match|none .*fit|keep", message, re.I))
    else:
        ok = bool(ranked) and ranked[0] == top and all(m in ranked for m in must)
    return chat_id, "PASS" if ok else "FAIL", {"expected": top, "got": ranked}


def main():
    results = [run(c) for c in GOLD]
    for r in results:
        print(json.dumps({"id": r[0], "status": r[1], "detail": r[2]}))
    passed = sum(r[1] == "PASS" for r in results)
    print(f"top-1 agreement: {passed}/{len(results)}")
    return int(passed != len(results))


if __name__ == "__main__":
    sys.exit(main())
