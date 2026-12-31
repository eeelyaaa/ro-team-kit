# Tech lead playbook

Read before starting any task. Entries are added by the curator with the manager's approval.

Last reviewed: 2026-12-30

## Principles
- Write a project's `team/CLAUDE.md` from reading the real repo, not from guesses: how code reaches Studio (a Rojo project file or the project's own script), where UI lives (code, or instances in the place), folders, naming, existing systems, packages, and how to run it.
- Say where client code, server code and shared code live, so the scripter and gui-designer don't collide.
- Write conventions down once: modules, names, remotes, saving, UI components.
- Record decisions in `team/decisions.md` with the date and the reason.
- Notes about one game stay in its `team/` folder. Lessons for every game go to the vault through `/retro`.

## Onboarding a project (`/new-project`)
1. Read `default.project.json` or the sync script, the `src/` layout, packages, and any README, `AGENTS.md`, `CLAUDE.md` and `docs/`. A game that already has notes keeps them: `team/CLAUDE.md` summarises and points to them.
2. Write `team/CLAUDE.md`: mode (hands-on or autonomous), genre, audience, devices, current features, structure, conventions, how to run and sync, known issues. If the game has skills of its own, list each `SKILL.md` path with one line on when to read it: AI tools start in the kit's folder and don't load a game's skills by themselves.
3. Create `team/brief.md`, `team/board.md`, `team/decisions.md`, `team/lessons.md`, `team/assets.md`, `team/manager-todo.md`, `team/requirements/`, `team/audits/` and `team/verification/`. Give `team/brief.md` a "Fairness line": in a competitive game, nothing sold gives an advantage over other players; in an obby or similar, paid skips and boosts can be fine. If the repo doesn't say, ask the manager.
4. Prove that the sync works with a script that prints from the server.
5. List what the manager needs to confirm.

## Entries
(none yet)

## Sources
- `vault/roblox-docs/rojo-toolchain.md`
