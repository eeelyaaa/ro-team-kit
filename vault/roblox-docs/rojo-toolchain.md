# Rojo toolchain and Studio MCP setup
Checked: 2026-12-21 for Rojo 7.8.1 (re-check by about 2027-03-21); the Rokit, Wally and Studio MCP parts are from 2026-11-10
Sources:
- https://rojo.space/docs/v7/getting-started/installation/
- https://rojo.space/docs/v7/project-format/
- https://github.com/rojo-rbx/rojo/tree/v7.8.1 (plugin `ServeSession`, `Reconciler/`, `App/`, `Settings`, `ApiContext`; server `snapshot_middleware/`)
- https://github.com/rojo-rbx/rokit
- https://github.com/UpliftGames/wally
- https://create.roblox.com/docs/studio/mcp.md

Limits of this check: pages were read through a summarizing fetch tool. Rojo is optional: a game states in its `team/CLAUDE.md` how its code reaches Studio.

**Working in Studio through the MCP? Read the `roblox-studio-mcp` skill.** Since the Studio MCP update of 2026-12-15, `execute_luau` can't reach 127.0.0.1, so a sync that pulls from a local server fails and the files are pushed inside the call. (Tested in Studio.)

## Key facts
- Rokit is the toolchain manager Rojo recommends. It also works in projects that use `foreman.toml` or `aftman.toml`. Windows: see the Rokit README. Install on macOS: `curl -sSf https://raw.githubusercontent.com/rojo-rbx/rokit/main/scripts/install.sh | bash`.
- Add Rojo to a project: `rokit add rojo-rbx/rojo`, then `rokit install`.
- Studio plugin: `rojo plugin install`. Each major Rojo version has its own plugin, so use the Rojo 7 plugin.
- Project files are `*.project.json` with required `name` and `tree`. `$path` points an instance at a folder, and `$className` sets its class. `rojo serve` listens on port 34872 by default.
- Wally is the package manager. Dependencies live in `wally.toml`, and `wally install` installs them. Rokit is the recommended way to install it.

## What a sync does to the place (Rojo 7.8.1, read from its source; the metadata also measured from a running server)
- **Matching:** existing instances are paired by name and class, then updated in place. The wrong class is not converted: a new instance is made beside it, or instead of it where unknown instances are deleted.
- **Unknown instances:** `$ignoreUnknownInstances` defaults to `false` on a node with `$path`, else `true`. It covers that node's direct children only: every folder and script that comes from disk has `false`, so Rojo deletes unknown children inside them on Connect. Keep Studio-only content directly under a service that has the flag.
- **`servePlaceIds`:** the plugin refuses to connect to any other place.
- **First Connect:** the plugin lists the changes and waits for Accept or Abort (setting "Initial", the default: once per Studio session; an empty list is accepted without asking). Later file changes apply without asking. Two-way sync and auto-reconnect are off by default. A rename of the DataModel to the project's name is normal.
- **Script properties:** only `Source` (line endings turned into LF) and, on a `Script`, `RunContext` are written. Attributes the project doesn't name are left alone.
- **Require cache:** `Source` is changed in place, so edit-mode `require` keeps returning the old value. Run the current Source with `loadstring` and pass it its own `require`.
- **Several agents writing at once:** serve a staged copy, not `src/`: copy finished files into a gitignored folder after a syntax check. Measured with `rojo serve` on Windows: a file moved over another with `os.replace` on the same disk, a new folder and a deletion each reached the server's tree within 2 seconds.
- **Name the project like the place** (`game.Name`), or the first Connect lists a rename.
- **Never mix** with a sync that replaces instances: Rojo keeps writing to the destroyed ones and reports nothing.
- **Is it connected?** The plugin leaves no mark in the place by default (`__Rojo_ConnectionUrl` on Workspace is set only with playtest auto-connect on; `ServerStorage.__Rojo_SessionLock` only in Team Create). Look for Studio's connection to the port.

## Studio MCP
- Studio has a built-in MCP server. Turn it on in Assistant: the `...` menu, Manage MCP Servers, Enable Studio as MCP server. Then use Quick connect in Assistant Settings for Claude Code or Claude Desktop, and restart the client.
- The macOS command for manual setup is `/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP` over stdio. A green indicator shows connected clients.
- It exposes far more than the older separate server, including `screen_capture`, `execute_luau`, `multi_edit`, `script_grep`, `inspect_instance`, `search_game_tree`, `start_stop_play`, `get_console_output`, and simulated player input. `screen_capture` would let agents look at the game directly.
- It also exposes `upload_image`, `insert_asset`, and `save_place`. Agents upload only assets the manager has approved. Publishing stays manager-only.
- Roblox's older community server repo says effort has moved to the built-in server (seen in a search result, not read directly).

## Gotchas
- A `foreman` command on PATH may be the unrelated Ruby Procfile tool, not the Roblox one.
- The Rojo VS Code extension doesn't put `rojo` on PATH. Install the CLI separately.
- MCP calls time out when Studio isn't open, even though the server process is running.
- MCP clients can read and change open places. Connect only trusted clients.
