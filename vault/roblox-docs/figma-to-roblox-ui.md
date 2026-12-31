# Getting a design into Roblox
Checked: 2026-11-10 (re-check by about 2027-02-10)
Sources:
- https://create.roblox.com/docs/ui/styling
- https://create.roblox.com/docs/ui
- https://create.roblox.com/docs/ui/9-slice
- https://create.roblox.com/docs/reference/engine/classes/ImageLabel
- https://create.roblox.com/docs/projects/assets
- https://create.roblox.com/docs/projects/assets/manager
- https://create.roblox.com/docs/studio/importer
- https://create.roblox.com/docs/cloud/guides/usage-assets
- https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/

Limits of this check: pages were read through a summarizing fetch tool. The steps work with any design tool; for FigCraft see `figcraft-mcp.md`.

## If you design in Figma (tested 2026-11-10)
- The remote MCP server is `https://mcp.figma.com/mcp`. `use_figma` creates and edits, `upload_assets` puts images into a file (up to 10 MB each, 60 per call; SVGs become vectors), `get_screenshot` returns a PNG. Free plans have a limited number of calls.
- **`download_assets` `export` flattens transparency** onto whatever is behind the node. Never use it for art that needs transparency.
- `download_assets` `rawImages` returns uploaded images unchanged.
- `get_screenshot` with `contentsOnly: true` keeps transparency on a frame with no fill, at the node's natural size: build the frame at the final pixel size.
- `node.exportAsync` in `use_figma` keeps transparency and can scale, but returns base64 through the tool, so it only suits small images.

## Key facts: Roblox
- UI objects: ScreenGui, Frame, TextLabel, ImageLabel, TextButton, ImageButton, TextBox.
- Studio's importer accepts .png, .jpg, .gif, .tga, and .bmp for images.
- Bulk import: in the Asset Manager, press the import button and select several files. Review the queue, confirm each file's checkbox, and press Import.
- Copy an ID: right-click the asset in the Asset Manager and choose Copy Asset ID. Scripts and properties take it as a content id (`rbxassetid` URL with that number).
- Imported assets pass moderation before players can see them, usually within a few hours. Assets are private by default.
- Open Cloud can create Image and Decal assets with an API key (the manager's to create and hold), up to 20 MB and under 8000x8000. The tested route is Studio's Asset Manager.
- 9-slice: set `ScaleType` to Slice and define `SliceCenter`, or use Studio's 9-Slice Editor. Corners don't scale, edges stretch one way, and the center stretches both ways. The editor's pixel offsets are not the same numbers as `SliceCenter`.

## Mapping (common practice, not from the docs)
| Design tool | Roblox |
|---|---|
| Frame | Frame |
| Auto Layout | UIListLayout with UIPadding |
| Grid | UIGridLayout |
| Fixed-ratio element | UIAspectRatioConstraint |
| Corner radius | UICorner |
| Stroke | UIStroke |
| Gradient | UIGradient |
| Text | TextLabel, never baked into an image |
| Icon or painted art | ImageLabel or ImageButton |
| Stretchable panel | ImageLabel with `ScaleType` Slice |
| Variants | Button states driven by code |

## When to use a design tool and when Studio
- The official Roblox UI guidance names no design tool. This is a choice based on what each can do.
- A design tool is for what Studio is bad at: custom art (shapes, depth, shine, icons), trying layouts quickly, components with states, one place for the palette, and a picture the manager can approve.
- Studio is for what a design tool can't do: Scale and constraints, the device emulator, scrolling and safe areas, motion and sound, real text, and anything in the 3D world.
- A painting tool or image generator (if you have one) comes first for heavily stylized, textured art.
- Skip the design step for small fixes, for UI built from parts that already exist, and for rough UI that only tests whether a loop is fun.

## Building UI art for Roblox (common advice, not measured)
- Build from frames, not shape tools. Roblox has no native shape beyond a rounded rectangle; anything else is an exported image.
- Set strokes to outside (Roblox strokes sit outside) with round joins when corners are rounded. Avoid per-side strokes.
- Keep icons as vectors so they can be recolored.
- The "depth" look: a gradient with the brighter color on top, a darker copy offset downward behind it, an outside stroke, a clipped highlight, and an inner edge highlight.
- Roblox downscales large images; exporting under 1024 pixels is a safe habit.
- UIStroke thickness is in pixels and doesn't scale with the screen. A stroke tuned on desktop is too thick on a phone unless it is scaled in code.

## The Roblox styling system (read 2026-11-10, not tried)
- https://create.roblox.com/docs/ui/styling documents `StyleSheet`, `StyleRule` (a selector plus properties), `StyleLink` (attaches a sheet to a ScreenGui), and `StyleDerive`.
- Tokens are attributes on a token sheet, referenced with a `$` prefix. Themes are sheets with the same token names and different values. Selectors cover classes, tags, names, states such as hover, and modifiers such as UICorner and UIStroke.
- Only one StyleSheet applies to a given tree.
- The Style Editor was called a Studio beta in 2025; the docs page read here doesn't say whether it still is.
- Why it matters: it is the Roblox-side match for a design tool's variables, so a palette could be defined once on each side under the same names. Try it on a throwaway screen before a game depends on it.

## Gotchas
- Size and Position must be converted to Scale from the design's frame. Don't carry over pixel values as Offsets.
- No maximum displayed image size was stated on the pages read. Check imported art in Studio at phone size.
- Importer plugins exist (Figma Importer Assistant, FigBloxUI, UILint, Bloxig, others). They are third-party, some are paid, and forum threads report scaling and placement problems. None has been tested here, and imports often need repair by hand. Building native UI from exported art keeps you in control.
