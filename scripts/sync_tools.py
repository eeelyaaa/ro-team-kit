#!/usr/bin/env python3
"""Make the kit work the same in Claude Code, Codex (ChatGPT), Antigravity (Gemini) and others.

Edit only the originals:  .claude/agents/  .claude/commands/  .agents/skills/roblox-*/
Then run:                 python scripts/sync_tools.py          (add --check to only look)

It writes, for the tools that look elsewhere:
  .claude/skills/            a copy of the Roblox skills           (Claude Code)
  .agents/agents/*.md        a copy of the roles                   (Antigravity)
  .codex/agents/*.toml       each role, pointing at its original   (Codex)
  .agents/skills/<command>/  each command as a skill, pointing at its original (Codex, Antigravity)
Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def head(path):
    m = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        k, _, v = line.partition(":")
        v = v.strip()
        out[k.strip()] = v[1:-1] if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'" else v
    return out


def wanted():
    out = {}
    commands = {p.stem: p for p in (ROOT / ".claude/commands").glob("*.md")}
    for p in (ROOT / ".agents/skills").rglob("*"):
        rel = p.relative_to(ROOT / ".agents/skills")
        if p.is_file() and rel.parts[0] not in commands:
            out[".claude/skills/" + rel.as_posix()] = p.read_bytes()
    for p in (ROOT / ".claude/agents").glob("*.md"):
        out[f".agents/agents/{p.name}"] = p.read_bytes()
        text = (f"name = {json.dumps(p.stem)}\ndescription = {json.dumps(head(p).get('description', ''), ensure_ascii=False)}\n"
                f"developer_instructions = \"Read .claude/agents/{p.name} and do the task in that role. Follow AGENTS.md.\"\n")
        out[f".codex/agents/{p.stem}.toml"] = text.encode("utf-8")
    for name, p in commands.items():
        text = (f"---\nname: {name}\ndescription: {json.dumps(head(p).get('description', ''), ensure_ascii=False)}\n---\n\n"
                f"Read `.claude/commands/{name}.md` in the kit's root folder and follow it step by step.\n"
                "Where it says `$ARGUMENTS`, use what the manager wrote after the command's name.\n")
        out[f".agents/skills/{name}/SKILL.md"] = text.encode("utf-8")
    return out


def problems():
    want, bad = wanted(), []
    for rel, data in want.items():
        p = ROOT / rel
        if not p.exists():
            bad.append(f"{rel}: missing")
        elif p.read_bytes().replace(b"\r\n", b"\n") != data.replace(b"\r\n", b"\n"):
            bad.append(f"{rel}: differs from its original")
    for folder in (".claude/skills", ".agents/agents", ".codex/agents"):
        for p in (ROOT / folder).rglob("*"):
            rel = p.relative_to(ROOT).as_posix()
            if p.is_file() and rel not in want:
                bad.append(f"{rel}: has no original")
    return [b + " (run: python scripts/sync_tools.py)" if "no original" not in b else b + " (delete it, or add the original)" for b in sorted(bad)]


def main():
    if "--check" not in sys.argv:
        for rel, data in wanted().items():
            p = ROOT / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
    bad = problems()
    print("\n".join(bad) if bad else "All AI tools see the same roles, commands and skills.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
