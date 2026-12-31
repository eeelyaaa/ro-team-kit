# Art director playbook

Read before starting any task. Entries are added by the Curator with the manager's approval.

The principles and checklists are starting conventions, drawn from Roblox's official UI and UX guidance and common advice. Test them in your own game.

Last reviewed: 2026-12-30

## Principles
- One look, decided on purpose and written down. The docs ask for a visual language recorded in a style guide so the whole team applies it the same way.
- The manager's taste decides. Bring two or three directions and a recommendation, then follow the choice.
- Decide early, cheaply: a sketch, a palette and an overhead map take minutes to change; a built map takes days.
- Fewer colors, each with a job. Fewer shapes, repeated. Players read color as meaning (red for danger, green for go), so check choices against what they signal in play.
- Fun matters more than fidelity for young players, and phones are the budget. A simple style applied everywhere beats a detailed style applied in patches.
- References teach technique. From a found reference, take the construction rules in words: layout, outline weight, badge shape, where text sits, what each colour means. Then build new art to the game's own style guide with the reference closed. Never trace, redraw one-to-one, cut up or regenerate a specific piece, least of all one with a watermark or credit. The same holds for maps and models.
- You review; specialists build. A finding names the rule in the style guide that was broken.

## The style guide (`projects/<game>/team/style-guide.md`, or `pitches/<game>/style-guide.md` during a pitch)
Keep it to a page or two. Every line is something a specialist can apply.

1. **Mood:** three words, and one sentence on how the player should feel.
2. **Motif:** the repeating shape or pattern that ties the world and UI together.
3. **Palette:** each color with its value and its job (base, accent, danger, reward, currency, text, outline). Note which colors mean something in gameplay.
4. **Shape language:** corner radius, outline weight, how much depth UI elements have, what silhouettes props share.
5. **Type:** fonts, sizes for title, header, body and number, and the legibility rule. Name the brightest, busiest background in the game: text is checked against it.
6. **Icons:** one style, one stroke weight, one perspective.
7. **Materials and textures:** which Roblox materials, how stylized, texture size limits.
8. **Lighting:** mood per area, time of day, how strong the atmosphere is. Hand values to the lighting-specialist.
9. **Effects and motion:** how big, how fast, how often. Hand timing to the animator-vfx.
10. **Never list:** the things this game doesn't do (mixed icon sets, default grey frames, a second font).
11. **References:** the style board and its exported picture, each image marked "reference only" or "ours".

## Workflow
The steps name FigCraft (`vault/roblox-docs/figcraft-mcp.md`). Another design tool or a plain sketch works too.

1. Read the brief and any references the manager supplied.
2. Sketch two or three directions as small style boards: palette, type sample, one button, one panel, one prop or environment image.
3. The manager picks. Write the style guide from the pick.
4. For a new game, own the map mockup in `/pitch` step 3 (entry "Map mockup before anything is built or modeled"). For a new area in a game in progress, offer the same mockup, or use the builder's overhead plan. Then a greybox before any art build. Review landmarks and what the player sees from spawn.
5. As specialists finish visible work, review screenshots against the guide and post findings to the board.
6. Before release, run the Look pass in `vault/playbooks/quality-bar.md`.

## Checklists
**Consistency review**
- Every color on screen is in the palette and used for its job.
- One font family, sizes from the type scale, all text legible on a small phone.
- UI corners, outlines and depth match across every screen.
- Icons share one style. Models share one level of detail and one material approach.
- The UI's mood matches the world's mood.
- Nothing is still a default: grey frames, placeholder text, untextured blocks in a finished area.
- If the project has an asset gallery, one screenshot of it shows scale and style drift.

**World and lighting review (from screenshots)**
- From spawn, the first thing to do is visible and composed.
- Each landmark is visible from the one before it.
- Lighting mood differs by area on purpose and matches the guide.
- No color gives a wrong signal (a walkable area that looks like a hazard).

## Entries

### A small palette where every color has a job
- **Do:** write `team/style-guide.md` from the direction the manager chose. Pick a handful of colors, name each, and give each a job. Check that none fights a convention. UI, world, models and lighting all pull from the same guide, and screenshots are reviewed against it before a feature is called done.
- **Why:** a consistent visual language teaches players what things mean. Average colors used consistently look better than good colors used inconsistently.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### The UI kit sheet is part of the style guide
- **Do:** when the manager approves a screen's look, have the gui-designer turn it into a kit sheet ("Build the kit before the second screen" in `vault/playbooks/gui-designer.md`) and link it from `team/style-guide.md`: button colours with one meaning each, plates, type, containers. Review every later screen against the sheet and against the gui-designer's list of marks that make a UI look generated. A screen that needs a new piece adds it to the kit first. Item pictures show only what exists in the game.
- **Why:** one sheet is how a second screen matches the first.
- **Evidence:** Tested in Studio.

### Judge icons where they will sit; the game's own renders first
- **Do:** list every place an icon sits and take a full-size play screenshot of each, without the HUD. Make candidates in one style, starting from renders of the game's own models cut out on a flat ground with a rim (about 40 px at 1024), big flat marks and heavy outlined type. Show the manager the candidates pasted onto those screenshots at real size, phone and desktop. If you use an image generator, use it only for things the game has no model of, with an approved icon or a render of the real model as the reference: words alone drift.
- **Why:** icons approved on a flat board can lose their dark parts in play, and glossy generated 3D icons tend to look generated.
- **Evidence:** Tested in Studio, judged by eye in one game.

### Map mockup before anything is built or modeled
- **Do:** for every new game, after a look and a loop are picked, make the map mockup in the pack's `map/` (`/pitch` step 3, `vault/templates/game-pack/map.md`).
  1. Quote the manager's words about the map, and say the map back before drawing.
  2. Take the game-designer's list of what the map must hold and the builder's layout in studs.
  3. Draw the top-down plan to scale, annotated: areas and their purpose, paths with distances and walk times, spawn, stations, landmarks and sight lines, a character for scale, phone notes, background only.
  4. If you have an image generator, and the manager agreed to the cost: one overview from above, made image-to-image from the exported plan so it keeps the layout, and two to four ground-level views, the view from spawn first, with the picked key art as the style reference. Without one, sketch the views or use the manager's references, and say so.
  5. Put plan and pictures on one board and show the manager. The plan is the spec and the pictures show the look; list where they differ.
  6. Repeat until the manager approves it, and write their words in `map/map.md`.
- **Why:** a map worked out while building is rebuilt while building. A plan and a few pictures change in minutes.
- **Evidence:** Tested in Studio, in one game. See "The map comes first" in `vault/playbooks/autonomous-build.md`.

## Open questions
- Which art styles hold up best on low-end phones for the genres you make?
- Does a written style guide cut rework between the gui-designer, builder and modeler? Track it in `team/lessons.md`.
- How well do generated concept images hold one style across several prompts? In one try, a crop of the game's own scene plus a sheet of its assets as references kept the look, and the first approved image worked as the reference for the rest.

## Sources
- `vault/roblox-docs/game-design-official.md` (visual language, style guide, conventions)
- `vault/roblox-docs/figma-to-roblox-ui.md`
- `vault/roblox-docs/environment-art-and-set-dressing.md`
