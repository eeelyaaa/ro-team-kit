#!/usr/bin/env python3
"""Rebuild the pattern catalog and check the vault for broken links.

Usage: scripts/vault_index.py [--check]

Writes vault/patterns/INDEX.md (with --check it writes nothing): every pattern grouped by area, with its evidence
level, status, roles, and genres. Agents read the index to find techniques; the
pattern files hold the detail. Don't edit INDEX.md by hand.

Also reports (and with --check exits 1 on):
  - patterns with missing or unknown frontmatter values
  - evidence links to observation files that don't exist
  - observations with no line in vault/curation-log.md
  - playbook links to pattern, docs or reference files that don't exist
  - docs digests missing from vault/roblox-docs/README.md, or without a "Checked:" line
  - agent, command and skill files whose frontmatter needs quoting or lacks a required key

Notes only (never fail --check):
  - observations not yet in the curation log
  - patterns a playbook links to that are still `candidate` (unless `unverified`,
    which stay candidate as the manager's conventions): the approved proposal was
    applied but the pattern's status wasn't set to `promoted`

Standard library only.
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT / "vault"
PATTERNS = VAULT / "patterns"

STATUSES = {"candidate", "promoted", "retired"}
LEVELS = {"unverified", "multi-source", "own-dev", "own-game", "docs"}
LEVEL_ORDER = {"own-game": 0, "docs": 1, "own-dev": 2, "multi-source": 3, "unverified": 4}

# A pattern lands in the first area that one of its topics maps to, reading its topics in order.
AREAS = [
    ("Process and ideation", {"process", "ideation", "prototyping", "playtesting", "scope", "innovation", "concept"}),
    ("Core loop and fun", {"core-loop", "simple-loops", "depth", "tension", "fun", "decisions"}),
    ("Onboarding and first session", {"onboarding", "ftue", "first-session", "lobby", "tutorial"}),
    ("Retention and progression", {"retention", "progression", "session-length", "quests", "goals", "curiosity"}),
    ("Social play", {"social", "trading", "co-play", "player-interaction", "community"}),
    ("Monetization and economy", {"monetization", "economy", "dev-products", "game-passes", "shop", "season-pass", "ads"}),
    ("Live-ops and updates", {"live-ops", "events", "cadence", "updates", "seasonal"}),
    ("UI and UX", {"ui", "ux", "figma", "mobile", "shop-ui", "hud", "scaling"}),
    ("Juice and game feel", {"juice", "game-feel", "feedback", "vfx", "sound", "animation"}),
    ("Art direction, world and lighting", {"art-direction", "environment", "level-design", "lighting", "atmosphere", "world", "color", "props"}),
    ("Launch, discovery and marketing", {"launch", "marketing", "discovery", "virality", "thumbnails", "video-hook", "growth"}),
    ("Code and architecture", {"architecture", "scripting", "server-authority", "data"}),
    ("Market and benchmarks", {"rating", "genre", "benchmarks", "market"}),
]


# Agent, command and skill files whose frontmatter fails to parse are skipped without a warning,
# so the role or command is just missing from the session. Flag the usual cause.
TEAM_FILES = [
    (".claude/agents", "*.md", ("name", "description")),
    (".claude/commands", "*.md", ("description",)),
    (".claude/skills", "*/SKILL.md", ("name", "description")),
    (".agents/skills", "*/SKILL.md", ("name", "description")),
]
BLOCK_SCALARS = {">", "|", ">-", "|-", ">+", "|+"}
RISKY_START = tuple("[{>|*&!%@`")


def team_file_problems() -> list:
    out = []
    for folder, pattern, required in TEAM_FILES:
        for path in sorted((ROOT / folder).glob(pattern)):
            rel = path.relative_to(ROOT).as_posix()
            m = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
            if not m:
                out.append(f"{rel}: no frontmatter block closed by `---`")
                continue
            keys = set()
            for line in m.group(1).splitlines():
                km = re.match(r"([A-Za-z][\w-]*):\s*(.*)$", line)
                if not km:
                    continue
                key, value = km.group(1), km.group(2).strip()
                keys.add(key)
                quoted = len(value) >= 2 and value[0] == value[-1] and value[0] in "'\""
                if not value or quoted or value in BLOCK_SCALARS:
                    continue
                if ": " in value or " #" in value or (key == "description" and value.startswith(RISKY_START)):
                    out.append(f"{rel}: quote the value of `{key}` (an unquoted colon or special character can stop the file loading)")
            for key in required:
                if key not in keys:
                    out.append(f"{rel}: frontmatter is missing `{key}`")
    return out


def skill_sync_problems() -> list:
    """The copies made for each AI tool match their originals."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import sync_tools
    return sync_tools.problems()


def digest_problems() -> list:
    """Every docs digest is listed in the folder's README and says when it was checked."""
    folder = VAULT / "roblox-docs"
    readme = folder / "README.md"
    listed = readme.read_text(encoding="utf-8") if readme.exists() else ""
    out = [f"vault/roblox-docs/README.md: lists {n}, which doesn't exist" for n in re.findall(r"^- `([\w.-]+\.md)`", listed, re.M) if not (folder / n).exists()]
    for path in sorted(folder.glob("*.md")):
        if path.name == "README.md":
            continue
        if f"`{path.name}`" not in listed:
            out.append(f"vault/roblox-docs/{path.name}: not listed in vault/roblox-docs/README.md")
        if not re.search(r"^Checked: \d{4}-\d\d-\d\d|^# .*\(checked \d{4}-\d\d-\d\d\)", path.read_text(encoding="utf-8"), re.M):
            out.append(f"vault/roblox-docs/{path.name}: no `Checked: YYYY-MM-DD` line")
    return out


def frontmatter(text: str) -> dict:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    out = {}
    if not m:
        return out
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            value = [v.strip().strip("'\"") for v in value[1:-1].split(",") if v.strip()]
        out[key.strip()] = value
    return out


def area_for(topics) -> str:
    for topic in topics or []:
        for name, keys in AREAS:
            if topic in keys:
                return name
    return "Other"


def main() -> int:
    problems = []
    notes = []
    rows = {}
    pattern_fm = {}
    for path in sorted(PATTERNS.glob("*.md")):
        if path.name == "INDEX.md":
            continue
        text = path.read_text(encoding="utf-8")
        fm = frontmatter(text)
        rel = path.relative_to(ROOT)
        for key in ("name", "topics", "roles", "status", "evidence_level", "updated"):
            if not fm.get(key):
                problems.append(f"{rel}: frontmatter is missing `{key}`")
        if fm.get("status") and fm["status"] not in STATUSES:
            problems.append(f"{rel}: unknown status `{fm['status']}`")
        if fm.get("evidence_level") and fm["evidence_level"] not in LEVELS:
            problems.append(f"{rel}: unknown evidence_level `{fm['evidence_level']}`")
        if fm.get("status") == "promoted" and fm.get("evidence_level") == "unverified":
            problems.append(f"{rel}: promoted but evidence_level is unverified")
        for ref in set(re.findall(r"vault/(?:observations|roblox-docs|patterns|reference)/[\w.\-/]+\.md", text)):
            if not (ROOT / ref).exists():
                problems.append(f"{rel}: links to missing file {ref}")
        rows.setdefault(area_for(fm.get("topics")), []).append((fm, path.name))
        pattern_fm[path.name] = fm

    log = (VAULT / "curation-log.md").read_text(encoding="utf-8") if (VAULT / "curation-log.md").exists() else ""
    for obs in sorted((VAULT / "observations").glob("*.md")):
        if obs.name != "README.md" and obs.name not in log:
            notes.append(f"vault/observations/{obs.name}: not in vault/curation-log.md yet (new, run /curate)")

    for book in sorted((VAULT / "playbooks").glob("*.md")):
        for ref in sorted(set(re.findall(r"vault/(?:observations|roblox-docs|patterns|playbooks|reference)/[\w.\-/]+\.md", book.read_text(encoding="utf-8")))):
            if not (ROOT / ref).exists():
                problems.append(f"vault/playbooks/{book.name}: links to missing file {ref}")
                continue
            fm = pattern_fm.get(Path(ref).name) if ref.startswith("vault/patterns/") else None
            if fm and fm.get("status") == "candidate" and fm.get("evidence_level") != "unverified":
                notes.append(f"{ref}: cited by vault/playbooks/{book.name} but status is still `candidate` (set `status: promoted` with a dated History line)")

    problems += team_file_problems()
    problems += skill_sync_problems()
    problems += digest_problems()

    total = sum(len(v) for v in rows.values())
    lines = [
        "# Pattern catalog",
        "",
        f"Generated by `scripts/vault_index.py` on {date.today().isoformat()}. Don't edit by hand; edit the pattern files and run the script again.",
        "",
        f"{total} patterns. Open the pattern file for what it is, why it works, how to apply it in Roblox, what to watch out for, and its evidence.",
        "",
        "**How to use this.** These are techniques to draw on when the manager asks for ideas, when a requirement lists optional suggestions, and when an audit looks for gaps. They never replace what the manager asked for. Evidence levels, strongest first:",
        "",
        "- `own-game`: confirmed with real players in the manager's own game.",
        "- `docs`: stated in the official Roblox documentation.",
        "- `own-dev`: measured or reproduced in Studio during development. Technical facts only; says nothing about players.",
        "- `multi-source`: three or more independent sources agree. Still other people's experience.",
        "- `unverified`: one or two sources, or an inference. A prompt for a test, not a rule.",
        "",
        "`promoted` patterns have an entry in a role playbook. `candidate` patterns are ideas with their evidence attached. An empty Genres cell means any genre. `retired` patterns are kept so the team remembers what failed.",
        "",
    ]
    order = [name for name, _ in AREAS] + ["Other"]
    for area in order:
        items = rows.get(area)
        if not items:
            continue
        items.sort(key=lambda r: (LEVEL_ORDER.get(r[0].get("evidence_level"), 9), str(r[0].get("name", "")).lower()))
        lines += [f"## {area}", "", "| Pattern | Evidence | Status | Roles | Genres |", "|---|---|---|---|---|"]
        for fm, name in items:
            roles = ", ".join(fm.get("roles") or [])
            genres = ", ".join(g for g in fm.get("genres") or [] if g != "cross-genre")
            title = str(fm.get("name", name)).replace("|", "/")
            lines.append(f"| [{title}]({name}) | {fm.get('evidence_level', '?')} | {fm.get('status', '?')} | {roles} | {genres} |")
        lines.append("")
    check = "--check" in sys.argv
    if not check:
        with (PATTERNS / "INDEX.md").open("w", encoding="utf-8", newline="\n") as out:
            out.write("\n".join(lines))

    print(f"{'Checked' if check else 'Wrote'} vault/patterns/INDEX.md ({total} patterns in {len([a for a in order if rows.get(a)])} areas)")
    for n in notes:
        print("  NOTE  " + n)
    for p in problems:
        print("  FIX   " + p)
    if not problems:
        print("No problems found.")
    return 1 if (check and problems) else 0


if __name__ == "__main__":
    sys.exit(main())
