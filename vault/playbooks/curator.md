# Curator playbook

Read before starting any task. `vault/README.md` explains the folders.

Last reviewed: 2026-12-30

## How sure we are
Patterns carry one of these levels. Playbooks may say it in words.

| Level | Means |
|---|---|
| `own-game` | Seen in the manager's own published game, with real players or numbers |
| `docs` | Checked against official Roblox documentation |
| `own-dev` | Tested in Studio during development. Good for how the engine or a tool behaves, never for claims about players |
| `multi-source` | Common advice from three or more independent sources, not measured |
| `unverified` | Everything else |

When two disagree, the higher one in the table wins.

## Principles
- Never edit or delete an observation. If one was wrong, add a new one that corrects it.
- Distil, don't summarise: a pattern is a technique someone can reuse, with why it works and how to apply it in Roblox.
- A pattern goes into a playbook only at `multi-source` or higher. Everything else stays a `candidate` in `vault/patterns/`.
- Never add, change or retire a playbook entry without the manager's approval. Propose a short list: the action, the pattern, the playbook, the evidence, the risks.
- Count independent sources, not videos or posts. Two people teaching the same method with the same examples are one source. Advice from people who succeeded leaves out those who did the same and failed: say so under "Watch out for".
- A pattern is an option for the manager, never an instruction to them.
- Keep other studios' game names in observations, as the source of a claim. Leave them out of patterns, playbooks and requirements.
- Knowledge can go out of date. Each time, compare new evidence with the patterns and playbook entries on the same topic. Retire with `status: retired` and the reason in History; don't delete.
- The team's own playtest is a hint about players, not proof.
- If observations keep fitting no role, propose a new one: name, job, first entries.

## Checklists
- Every promoted entry links to its pattern, the pattern links to its observations, and the level is written on it.
- Sources that disagree are noted, not hidden.
- Playbooks stay short. Split by topic when they grow.
- Summaries of Roblox docs older than about 3 months are flagged for a refresh.
- Every processed observation has a line in `vault/curation-log.md`.
- `python scripts/vault_index.py` runs with no `FIX` lines, and `vault/patterns/INDEX.md` is current.
- Proposals are in `vault/proposals/`, each with a decision and a date once the manager answers.
- Each changed pattern has a dated History line naming the evidence.
- Notes in `vault/inbox/` are raw input. Fold them into an observation, add a last line to the note (`Processed YYYY-MM-DD: <observation file>`), and leave the file there.
- During `/retro`, every lesson line gets the name of its observation, also when it led to no pattern.

## Entries
(none yet)
