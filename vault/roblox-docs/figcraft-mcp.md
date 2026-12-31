# FigCraft and its MCP server
Checked: 2026-12-31 (install and connection, FigCraft docs for 0.21); the rest 2026-11-11, Windows notes to 2026-12-07

Written from FigCraft's own docs (`docs/mcp.md` and the README in
https://github.com/storytold/figcraft, CLI 0.18.0). Re-check after a FigCraft update; the tool list is from the
running server. This is a tool digest, not Roblox documentation.

FigCraft is the design tool these guides are written for. Another design tool, or a plain sketch, works too.
Where older text says Figma, the same step can be done in FigCraft.

## What it is
A free, open-source interface design app (frames, auto layout, components, variants, variables, prototypes,
vector editing, export). Files are local `.figcraft` files. It can open `.fig`, FigJam `.jam`, Sketch, SVG and
images (best effort for the foreign formats).

## Where it installs
- Windows (default folder): app `C:\Program Files\ArtCraft\FigCraft\figcraft.exe`, CLI `figcraft-cli.exe` beside it.
- Downloads: https://github.com/storytold/figcraft/releases/latest. Windows: the `windows-x64.msi`. macOS: the `.dmg`, plus the separate `figcraft-cli-...-macos-universal.zip` for the CLI. Mac not tested.

## The MCP server
`/setup-ro-team` does this. By hand: `python scripts/connect_tools.py --write` writes it for this folder, for Claude Code,
Codex and Antigravity. Or register it yourself with these arguments (Claude Code form shown):
`claude mcp add -s user figcraft -- "C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe" mcp --headless --automation-read-root "<this folder>" --automation-write-root "<this folder>"`

Since CLI 0.19.0, headless `mcp` exits without the two folder arguments (it shows as "Connection closed"). The server
can only read and write inside those folders. `<this folder>` is the full path of the kit's folder. A session started before you registered the server does not have its tools: start a
new one. In Claude Code the tools appear as `mcp__figcraft__*`.

Two ways to run it:
- **Headless** (the command above): `figcraft-cli mcp --headless`. No window; one untitled document per session until a
  file is opened. Work is lost unless `save_file` is called.
- **In the open window** (from FigCraft's docs, not tested): in FigCraft, Preferences > Integrations > AI agents, the
  manager ticks **Let AI agents use this window**. Register the server without `--headless`, with FigCraft's agent folder
  (`Documents/ArtCraft/Agents/FigCraft`) as both folders, then restart the AI tool. The manager watches every change live.

Tools (19, listed by the server): `list_commands`, `run_command`, `batch`, `create_node`, `set_properties`,
`inspect_document`, `get_node`, `select`, `export`, `screenshot`, `open_file`, `save_file`, `undo`, `redo`,
`pointer`, `key`, `type_text`, `inspect_ui`, `wait_for_changes`. `run_command` reaches the app's 400+ commands;
`list_commands {filter}` finds them.

Conventions from its docs:
- Coordinates are page units, y down; `x`/`y` are relative to the parent frame.
- Children of an auto-layout frame are placed by the layout: set `layout`, `gap`, `padding`, `mainAlign`,
  `crossAlign`, `sizingH` / `sizingV` (`fixed` | `hug` | `fill`) instead of x/y.
- `batch` runs several commands as one undo step.
- `--automation-read-root DIR` and `--automation-write-root DIR` limit which files the server can reach.
- Fonts: the headless server uses FigCraft's built-in fonts plus the fonts installed on the machine.

## Coming from Figma
| Figma step | With FigCraft |
|---|---|
| A Figma file and its link | A `.figcraft` file saved in the game repo (suggested: `docs/ui/<screen>.figcraft`), plus exported PNGs beside it |
| `use_figma` | `create_node`, `set_properties`, `batch`, `run_command` |
| `get_screenshot` | `screenshot` (to look), `export` (png, jpg, svg, webp, pdf) for files |
| `upload_assets` | `open_file` on an image, or the `image.place` / `file.placeImage` commands |
| `download_assets` | `export {ids, format, path}` |
| Sending the manager the Figma link for approval | Send the exported PNG and the path of the `.figcraft` file; the manager opens it in the app |

## Tips (tested on one Windows PC, November 2026)
- **Fastest route for a large mockup:** write the layers as a JSON command script and run `figcraft-cli run script.json --out file.figcraft` (same commands as the MCP's `batch`), then `open_file` through the MCP to `screenshot` and `export`. No call limit was hit. `figcraft-cli export file --node <id> --scale 2 -o out.png` re-exports one frame; `info` lists top-level frame ids.
- **Frames clip their children by default,** and a frame's stroke draws over its own children. Set `clip: false` on non-root frames that hold outside strokes, glows or overhanging badges; make an overlapping badge a sibling.
- **Images:** `image.place` with a width and height crops to fill and gives no crop rectangle. To show part of an image, place it whole inside a small clipping frame and offset it. PNG alpha is kept.
- **Fonts:** Montserrat is built in; other fonts need downloads turned on (Text > Missing fonts). A font file (.ttf) can be loaded with the `text.loadFont` command, once per session; the command line's `export` uses a stand-in instead. A stand-in font changes widths; look at the exported PNGs, since a script's own width estimate was wrong. Round font sizes: a fractional size garbled a text outline in the CLI.
- **Rotation** is counter-clockwise positive (Roblox's is clockwise): Roblox `Rotation = -4` is `rotation: 4`.
- **Vectors:** a path is moved so its bounding box starts at 0,0. Draw in a box that starts at 0,0 and place the node, or the shape lands off-centre.
- **Text outline** (`stroke`, `strokeAlign: "outside"`) stands in for a UIStroke. An arc or ring is an ellipse with `arcInner`, `arcStart`, `arcSweep`. Gradient stops take 8-digit hex. A circle crop is a clipping frame with a corner radius of half its size.
- **Many frames at once:** `file.exportLayers` exports them in one call. Vertical text alignment is called `middle`. After a file was changed outside the open session, reopen it with `reload: true`; that is refused while there are unsaved changes.
- **Scripted checks on a mockup:** `figcraft-cli convert file out.json` dumps every node (size, transform, font size), so text-floor, touch-target and overlap rules run without Studio; a text box taller than 1.6 times its font size has wrapped.
- **Page layout:** a file built by script needs a layout helper for top-level frames (spacing, rows, labels) and an overlap check; boards landed on top of each other without one.
- **Git Bash:** export scripts needed `TMPDIR` set to a Windows path.
- Not tested: `.fig` import, working in the open window, the Mac.
