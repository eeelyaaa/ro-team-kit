---
description: "Build a game from its approved plan, milestone by milestone, and hand the manager a game to playtest. Picks up where it stopped."
argument-hint: "<slug> [until M<n>]"
---

Build this game from its pack: $ARGUMENTS

You, the main chat, run the build. Read `vault/playbooks/autonomous-build.md` now and follow it; this file is only the order of steps.

Where a step says to launch a role, launch it as a helper (or do its work yourself from `.claude/agents/<role>.md`, one role at a time, if your tool can't launch helpers). If you can choose a model per helper, use your strongest where a mistake is costly or hard to see (saving, purchases, security) and a cheaper one for well-described work.

## 0. Where are we
1. If `projects/<slug>/team/build-state.md` exists, this is a resume. Read it, check it against the files, `git status` in the game's repo and `bash scripts/lock.sh status`, tell the manager in two lines where the build stands, and continue from "Next action".
2. Otherwise this is a fresh start. Read `pitches/<slug>/`. If there is no pack, offer `/pitch`. If `approval.md` doesn't say `Status: APPROVED`, don't build. Show the manager which files to look at and ask them to reply **approve** or say what to change. When they approve, go through `approval.md` with them (`/pitch` step 6), then start.
3. Check that `map/map.md` holds the manager's approval of the map plan. If it doesn't, ask for it, and start with work that places and models nothing (code, UI, sound).
4. Check the "before the build starts" steps in `build-plan.md` (the place open in Studio, the Studio MCP connected). Say which aren't done, and start with the work that doesn't need them.

## 1. Setup (M0)
1. Make the game's folder: clone the repo into `projects/<slug>/` if the manager gave a URL; otherwise make the folder and run `git init` in it. Never create an online repo yourself. Add the game to `projects.md`.
2. Copy the pack to `projects/<slug>/team/pack/` and note in `pitches/<slug>/decisions.md` that the build started. From here on the team reads the copy.
3. Launch the `tech-lead` role to write `team/` from the pack: `CLAUDE.md` (with `Mode: autonomous` and what the approval covers), `brief.md`, `style-guide.md`, `sound-direction.md`, `board.md`, `decisions.md`, `lessons.md`, `assets.md`, `manager-todo.md`, `requirements/`, `verification/` and `audits/`. It chooses how code reaches Studio, lays out `src/`, and proves the sync with a script that prints from the server.
4. Write `team/build-state.md` from `vault/templates/build-state.md`.

## 2. Milestones
For each milestone in `team/pack/build-plan.md`, in order, until the handoff or the `until M<n>` the manager gave:
1. Launch the `producer` role to plan it onto the board.
2. Launch the roles in waves, side by side where their files don't overlap. Look at the results on screen yourself, and send the manager pictures of what is new ("Send pictures as you work" in `AGENTS.md`). The world and models are built to the approved map (`team/pack/map/`); a change to its layout is a question for the manager, not a team call.
3. Run the milestone's gate from the playbook and fix what it finds.
4. Commit locally if the approval allows it. Update `build-state.md`. Go on.

Settle open choices with the decision ladder in the playbook. Don't stop on a question while other work can go on.

## 3. Handoff
1. Launch `live-ops` and `art-director` for the game page: icon and thumbnails from real screenshots of the built game, title and description.
2. Write `team/handoff.md` from `vault/templates/handoff.md`.
3. Release every lock. Ask the manager to save the place.
4. Add lessons to `team/lessons.md` and suggest `/retro <slug>` after their playtest.
