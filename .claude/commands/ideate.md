---
description: "Get options and improvement ideas for a game or feature, without changing what the manager asked for."
argument-hint: "<project> <feature, problem, or \"what next\">"
---

Run an ideation pass for: $ARGUMENTS

Where a step says to launch a role, launch it as a helper (or do its work yourself from `.claude/agents/<role>.md` if your tool can't launch helpers).

1. Confirm `projects/<project>/team/CLAUDE.md` exists; if not, run `/new-project` first.
2. Restate the manager's request in one or two lines as **the brief**. Nothing in this pass replaces it.
3. Launch the `game-designer` role (with `art-director` or `gui-designer` when it is about look or UI) to follow "Ideation pass" in `vault/playbooks/game-designer.md`. It reads the patterns for this topic and genre from `vault/patterns/INDEX.md`, and the game's `team/brief.md`, `team/board.md` and `team/lessons.md`, so the ideas fit the game that exists.
4. Show the manager:
   - **The brief, as given.**
   - **Options** (two to four) for how to build it: what the player does, the work it takes, the risk.
   - **Suggestions from the vault** (up to five), each marked optional: the pattern file, how sure we are of it (see `vault/README.md`), what it would add, what it would cost.
   - **Cautions:** anything a pattern or the Roblox docs warn about. Say it once, then follow the manager's call.
5. Wait for their picks. Hand the result to the `producer` role to write the requirement, listing the accepted suggestions so `/retro` can check them later.
6. Don't commit or push unless asked.

If the manager says no to a suggestion, drop it and note it in `team/decisions.md` so it isn't offered again for the same feature.
