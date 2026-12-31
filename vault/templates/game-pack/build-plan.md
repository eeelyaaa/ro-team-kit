# <Game name>: build plan

## How this game is built
- Mode: **autonomous** (`vault/playbooks/autonomous-build.md`) or **hands-on**.
- Code reaches Studio by: <Rojo | the project's sync script | decided by the tech-lead at setup>.
- UI is built: <in code (the default for an autonomous build, so the place can be rebuilt) | as instances in the place>.
- The world is placed by: <build scripts in the repo (default) | by hand in Studio>, built to the approved map plan in
  `map/`. No world building or modeling starts before the map is approved.
- Stops for the manager: <only at the final handoff | also after milestone N>.

## Milestones
| # | Milestone | Done when | Roles |
|---|---|---|---|
| M0 | Setup | Repo, `team/` files, sync working, an empty place the team can run | tech-lead |
| M1 | Core loop, plain | The action and the loop work end to end with plain gray parts, laid out to the map plan; play-mode checks pass | scripter, builder |
| M2 | All version 1 systems | Every system in the brief works and saves; first session flows from spawn | scripter, data-engineer, game-designer |
| M3 | World and UI | Map built to `map/` and checked against its plan, models, lighting, and every screen built from the UI kit | builder, modeler-3d, lighting-specialist, gui-designer |
| M4 | Feel and sound | Every action answers back; sound map covered | animator-vfx, audio-specialist |
| M5 | Quality passes | Friction walk-through on a phone, Look review, audit, exploit and performance review; no must-fix left | gui-designer, game-designer, art-director, auditor, qa-exploit-reviewer, performance-optimizer |
| M6 | Release kit and handoff | Game page copy, icon and thumbnails from real screenshots, playtest script, `team/handoff.md` | live-ops, art-director, producer |

Adjust the rows to the game; keep M0, M5 and M6.

## Asset list
Every model, icon, image, animation and sound to be made, with its source and cost. Uploading anything on this
list is covered by the approval; anything not on it needs a yes.

| Asset | Kind | Source (made in Studio, Blender, Creator Store, the manager's file, a generator) and licence | Cost | Milestone |
|---|---|---|---|---|

Every model the map plan calls for is on this list.

Estimated total for paid tools: <amount, or "nothing">.

## The manager's steps
**Before the build starts** (do these, then use `START-PROMPT.md`):
1. Open an empty place in Studio and save it to Roblox.
2. Connect the Studio MCP (steps in the kit's `README.md`).
3. If the game saves data, allow Studio to use API services in the game's security settings.

**During the build** (the team keeps working; these wait in `team/manager-todo.md`):
1.

**Only at the end:** playtest with `team/handoff.md`, publish, game settings, Robux prices.

## Team calls expected
Areas the brief leaves open on purpose, where the team decides and logs it (for example: exact tuning numbers,
names of minor items, layout details inside an approved screen).

## Risks
Exploits, performance on phones, moderation, policy, anything unproven the game depends on.
