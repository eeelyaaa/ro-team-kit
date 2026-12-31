---
description: "Turn new notes and playtest results into reusable techniques, and propose changes to the team's guides for the manager to approve."
---

Run a curation pass. It reads two things: observations in `vault/observations/` (written by `/retro`), and what the manager or the team dropped in `vault/inbox/notes/` (short text notes) and `vault/inbox/images/` (screenshots, designs). If all of it is empty or already processed, say so and stop: suggest `/retro` after a playtest, or dropping in a note.

1. Launch the `curator` role (or do its work yourself from `.claude/agents/curator.md` if your tool can't launch helpers) to:
   - turn each new note or picture into an observation (`vault/templates/observation.md`);
   - create or update patterns in `vault/patterns/`;
   - compare existing patterns and playbook entries with the new evidence;
   - list what it processed in `vault/curation-log.md`.
2. Have it write proposals to `vault/proposals/YYYY-MM-DD-<topic>.md`: promote, revise or retire; the pattern, the playbook, the evidence level, the risks. Changes to roles, commands or scripts go there too. Include earlier proposals that still wait for an answer.
3. Show the manager the proposals in plain words and wait. Apply only the approved ones. Set each promoted pattern to `status: promoted` with a dated History line, write every decision and its date in the proposal file, and say which files changed.
4. Run `python scripts/vault_index.py` to rebuild the catalog, and fix any `FIX` line. If a role or command changed, run `python scripts/sync_tools.py` so every AI tool gets the new version.
5. Don't commit or push unless asked.
