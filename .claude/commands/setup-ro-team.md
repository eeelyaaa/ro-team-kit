---
description: "Set up this kit on your computer: check what's missing, install it with your OK, connect Roblox Studio and FigCraft, and test it."
argument-hint: "[check]"
---

Set up this kit for the manager. They may have never used a terminal: explain in plain words, one step at a time, and do everything you can yourself. What they typed: $ARGUMENTS (`check` = only do step 1 and report).

**Second time here?** If you already have tools for both Roblox Studio and FigCraft in this chat, go straight to the test in step 5.

**Ask before every download, every install and before writing settings:** say what it is, where it comes from and roughly how big it is, then wait for a yes. Never sign in for them, never ask for a password or key, and never accept a license or change a security setting for them. If they say no to something optional, go on without it.

## 1. See what's here
Run `bash scripts/doctor.sh`. In PowerShell, plain `bash` can open WSL instead; use `& "C:\Program Files\Git\bin\bash.exe" scripts/doctor.sh`. If there is no Git Bash or no Python yet, check `git --version` and `python --version` (Mac: `python3`) in the shell you have. Then show a short list: ready, missing, optional.

| | Needed for | Must have? |
|---|---|---|
| Roblox Studio | Building and testing the game | Yes |
| Git | Saving steps you can go back to. On Windows it also brings the bash the team's scripts use | Yes |
| Python 3.9 or newer | The team's small helper scripts | Yes |
| FigCraft | Drawing the map and menus before they are built | Recommended. Without it the team makes simple sketches |
| Blender | Your own 3D models | Only when you want them. Don't offer it now, just mention it |

## 2. Install what's missing, one at a time
Use the official source, and check that each one works before the next.
- **Windows:** `winget install -e --source winget --id Git.Git` and `winget install -e --source winget --id Python.Python.3.13`. If winget shows license terms, show them to the manager and let them decide. Windows then asks to allow changes: on a family computer a parent may have to do that. No winget: open the official download page (https://git-scm.com/downloads, https://www.python.org/downloads/) and tell them what to click ("Add to PATH" for Python).
- **Mac:** `xcode-select --install` brings Git and Python 3. A window opens that they must confirm.
- **Roblox Studio:** they install it from https://create.roblox.com/ and sign in themselves.
- **FigCraft:** https://github.com/storytold/figcraft/releases/latest. Windows: the file ending in `windows-x64.msi` (`windows-arm64.msi` on an ARM computer). Mac: the `.dmg`, and the `figcraft-cli-...-macos-universal.zip`, which holds the part your AI talks to: unzip it into a folder that stays, such as `~/Applications/figcraft-cli`, and use `--figcraft` with that folder in step 4. If you download it for them, compare it with `SHA256SUMS.txt` on the same page before opening it. They click through the installer themselves.

A program that was just installed is often not found until the terminal or the AI tool is restarted. If that happens, say so, and that `/setup-ro-team` goes on where it stopped.

## 3. Turn on Studio's side
Only they can do this, in Studio with any place open:
1. Open **Assistant**, press **…**, then **Manage MCP Servers**.
2. Turn on **Enable Studio as MCP server**.
3. Click **MCP** at the bottom right, then **MCP Permissions**, and leave it on **Balanced**. This is where they decide what an AI may do in that game.

Tell them once: an AI tool connected to Studio can read and change any place they can open there, so save first and start in a test place.

## 4. Connect
1. Run `python scripts/connect_tools.py` (Mac: `python3`). It changes nothing and shows what it would write: settings for this folder only, for Claude Code, Codex and Antigravity.
2. Explain it in one or two sentences, and after their yes run it again with `--write`.
3. FigCraft not found although it is installed? Add `--figcraft` with the folder that holds `figcraft-cli`.

## 5. New chat, then test
Connections load when a chat starts. Tell them: start a new chat in this folder, say yes if it asks to trust the folder or allow the two servers, and type the setup command again.

In the new chat, prove it. Don't call it done from the settings alone:
- **Studio:** list the open Studios and name the place that is open. Change nothing in it. No place open? Ask them to open a new Baseplate, then look again. No Studio at all? Check the switch in step 3.
- **FigCraft:** draw one small shape in a new document, look at its picture, and don't save it.

Not there? Look at the server list (`/mcp` in all three tools), restart the AI tool, and check that Studio is open. Still nothing: https://create.roblox.com/docs/studio/mcp for Studio, `vault/roblox-docs/figcraft-mcp.md` for FigCraft.

## 6. Finish
Say what works, what was skipped, and what you couldn't test. Then show the next step: `/pitch <name> <their idea>` (in Codex, `$pitch`).
