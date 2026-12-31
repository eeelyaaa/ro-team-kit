---
description: "Write down what happened in a game after a playtest or release, so the team learns from it."
argument-hint: "<project> [what happened, e.g. \"playtest of the shop\", or paste numbers]"
---

Run a retro for this project: $ARGUMENTS

1. Confirm `projects/<project>/team/CLAUDE.md` exists; if not, run `/new-project` first.
2. Gather what happened: the manager's playtest notes or numbers, lines in `team/lessons.md` that aren't processed yet, notes in `vault/inbox/notes/` with no `Processed` line, and recent entries in `team/decisions.md`, `team/board.md` and `team/audits/`. If a published change has no numbers, ask the manager once for what the Creator Dashboard shows (retention, session length, purchases). No numbers is fine: carry on and mark the result less certain.
3. Launch the `curator` role (or do its work yourself from `.claude/agents/curator.md` if your tool can't launch helpers) to write observations in `vault/observations/` from `vault/templates/observation.md`, one per change or test worth learning from. Details that only matter to this game stay in its `team/`; lessons that could help any game go in the vault.
4. Mark every processed line in `team/lessons.md` with the observation's file name, including lines that led nowhere, and add a `Processed YYYY-MM-DD` line to each inbox note.
5. Continue with `/curate`: the curator compares patterns and playbook entries with the results and shows proposals. Apply only what the manager approves.
6. Report what the team learned and which files changed. Don't commit or push unless asked.
