---
description: "Check a game for what to improve (first session, screens, feel, look, security, speed) and turn the findings into tasks."
argument-hint: "<project> [focus, e.g. \"retention\" or \"UI\"]"
---

Audit this project: $ARGUMENTS

Where a step says to launch a role, launch it as a helper (or do its work yourself from `.claude/agents/<role>.md` if your tool can't launch helpers).

1. Confirm `projects/<project>/team/CLAUDE.md` exists; if not, run `/new-project` first.
2. Launch the `auditor` role, and the `qa-exploit-reviewer` role too if there is no focus or the focus includes security. Their reports go in `projects/<project>/team/audits/`.
3. Summarize for the manager: the scores, the top findings with the evidence behind each, the signs of a rushed game that were found, the questions only a playtest can answer, and the tasks added to `team/board.md` with their roles. Keep ideas that would change the brief in a separate list.
4. Ask which fixes to start with. Don't commit or push unless asked.
