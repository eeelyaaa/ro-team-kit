---
description: "Add a game to the team, from a repo, a folder, a place in Studio, or nothing yet, and set up its folder and notes."
argument-hint: "<name> [repo URL or folder path]"
---

Add this game: $ARGUMENTS

1. Get a short name (lowercase, hyphens). Then find out which case this is; ask if you can't tell:

   | The game is | Do |
   |---|---|
   | **In a git repo** | `git clone <repo-url> projects/<name>` |
   | **In a folder on this computer** | Copy it to `projects/<name>/` and leave the original alone. Run `git init` there if it has no `.git` |
   | **Only a place in Studio** | Follow "Only a place in Studio" below |
   | **Just an idea** | Offer `/pitch`, which plans the game first; `/build` then makes the folder. If the manager would rather start small, make `projects/<name>/`, run `git init` in it, and write their idea, in their words, into `team/brief.md` |

   If `projects/<name>/` already exists, never overwrite it: use it as it is.
2. Add the game to `projects.md` in the kit's main folder (name, repo URL if any).
3. Launch the `tech-lead` role (or do its work yourself from `.claude/agents/tech-lead.md` if your tool can't launch helpers) to read what exists and write `projects/<name>/team/`: `CLAUDE.md`, `brief.md`, `board.md`, `decisions.md`, `lessons.md`, `assets.md`, `manager-todo.md`, `requirements/`, `audits/` and `verification/`. `team/CLAUDE.md` says the mode (hands-on unless the manager chose otherwise), how code reaches Studio, and whether there is an approved map plan.
4. Tell the manager what was found, what is uncertain, and the questions. If there is no approved map plan, ask once whether to make one (`/pitch` step 3) before any new world building or modeling, and write the answer in `team/decisions.md`.
5. Offer a first commit so there is something to go back to. Don't commit or push without a yes.

## Only a place in Studio
1. Ask the manager to open the place, connect the Studio MCP, and save a backup copy to a file. Wait until they say the backup exists.
2. Make `projects/<name>/` and run `git init` in it.
3. Read the place through the Studio MCP: the main folders, every script, the UI, the map. Change nothing.
4. Copy each script's text into `src/`, in folders named after where it lives (`ServerScriptService`, `ReplicatedStorage`, `StarterPlayer` and so on). Name them by type: `Name.server.luau` for a Script, `Name.client.luau` for a LocalScript, `Name.luau` for a ModuleScript. Count the scripts in the place and the files in `src/`: the numbers must match.
5. Ask where the code should live from now on. In `src/` (recommended: every change can be undone) the tech-lead sets up a sync, and tests it on the backup copy first, because a wrong first sync can overwrite scripts. If the manager prefers to keep editing in Studio, write that in `team/CLAUDE.md` and refresh the copy in `src/` after each change.
6. The map, models and UI stay in the place. Note in `team/CLAUDE.md` that they exist only there, so the manager must save it.

If the Studio MCP isn't connected, stop after step 2 and give the manager the steps to connect it (in the kit's `README.md`).
