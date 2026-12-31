# 3D modeler playbook

Read before starting any task. Entries are added by the Curator with the manager's approval.

Last reviewed: 2026-12-30

## Principles
- The map comes first: in a new game no model is made before the manager has approved the map plan (`map/` in the game pack). World pieces follow its pictures and the style guide, at the sizes the plan gives.
- Phones are the budget: set a triangle limit before you start, and keep textures small.
- Models are Blender builds written as Python scripts, following a picture the manager approved. An image-to-3D or text-to-3D generator is optional: say what it costs and ask first, and get the picture approved before generating.
- Keep sources and scripts under `projects/<game>/assets/`.
- Don't copy other games' models or characters.

## Workflow
The scripted Blender route has been run from end to end: `vault/reference/blender-to-roblox-pipeline.md` and the entries below.

A generated model is quick for a rounded or organic shape and weak for exact parts. In one test, text-to-3D gave a single textured mesh that ignored the parts asked for and had a smeared back. If you use a generator (Higgsfield is one, `vault/roblox-docs/higgsfield-3d-blender.md`), plan for cleanup in Blender: split it, reduce it, make your own UVs and bake the colour across.

For hair, accessories, clothing or a character, read the sections for your item type in `vault/roblox-docs/avatar-accessories-and-layered-clothing-specs.md` (official limits) and `vault/roblox-docs/custom-characters-editable-image-layered-clothing.md`.

## Checklists
- Scale and pivot are correct next to a Roblox character.
- Triangle count fits the agreed budget.
- Materials survive the import.
- Collision fidelity is set deliberately.
- The manager approved the model before it is uploaded.

**Characters, also**
- Compare every feature with the reference pictures at the same angle and size, from hairline to neck, front and side. Fix the biggest difference first, before painting.
- Judge the outline of the head as a curve, without hair, from the front, a slight turn, a three-quarter view and the exact side. Widths can match while the chin is flat or the skull bulges. Measure left and right separately: two faults can cancel out in a total.
- Look at the whole face at phone size before measuring. If it looks sterner, older or blanker than the picture, fix that first.
- Test face poses in pairs, not only one at a time: eyes turned and shut, smiling and shut. Read the combined poses back with `EditableMesh:GetFacsCorrectivePoses` and compare both eyes. A wrong sign on one side shows only when poses combine.

## Entries

### Build models with scripts and run Blender headless
- **Do:** write one Python builder per asset that wipes the scene, rebuilds it, exports FBX, and reports triangle counts and sizes. Keep every mesh under Roblox's limit of 20,000 triangles, and well under it for phones. Find paths relative to the script. Run it with `blender -b --factory-startup --python <builder>` so any Blender window the manager has open is untouched, and render previews the same way. Model at 1 Blender unit = 1 stud. A Blender point (x, y, z) lands at Roblox (-x, z, y). Never save the open .blend by hand over a headless build.
- **Why:** a scripted model is changed by editing numbers and rebuilt at any time, and headless runs don't freeze a live Blender window.
- **Evidence:** Tested in Studio, with a clean low-detail style; it suits hard-surface and stylized props more than organic shapes. The triangle limit is from the Roblox docs (`vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`). The axis mapping is measured, not documented.

### One mesh per colour role, coloured by a Studio setup script
- **Do:** split each prop into a few meshes named `<Group>_<Role>`, one material each. Colours never come from Blender. In the 3D Importer, turn Merge Meshes off, set Scale Unit to studs, and keep Set Pivot to Scene Origin on. A setup script in Studio sets colour and material per role from a table and stores each mesh's CFrame relative to the group anchor. Take offsets as `pivot:ToObjectSpace(mesh.CFrame)`, because importer positions are bounding-box centres. Meshes don't collide; simple invisible parts do. Build asymmetric pieces for both sides in Blender, since reflecting a CFrame only mirrors symmetric meshes. Raise details at least 0.04 studs from the surface so they don't flicker.
- **Why:** a recolour or a skin becomes a colour table, and the setup can run again after every re-import.
- **Evidence:** Tested in Studio. The importer settings are in the Roblox docs (`vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`). Cost on phones was not measured, and one mesh per role raises the mesh count.

### The approved look wins over the budget; pictures come from one kept render script
- **Do:** compare each render with the approved concept before showing it. If the look doesn't fit the budget, try cheaper geometry that keeps it, then report the count and the options. Don't swap real detail for shading on your own. Keep the render script for item pictures beside the pictures, and run its check (size, margin, angle) before any upload: a concept render is not a shop picture. Render one colour table on every model it will be used on. Judge colours in play, from the player's view. Anchor imported MeshParts and turn collision off before a play test.
- **Why:** grooves replaced by shading look flat in the hand, and a stray concept render sits smaller and at another angle than the other shop pictures.
- **Evidence:** Tested in Studio, judged by eye in one game.

## Open questions
- Which image-to-3D generator gives the best low-poly result for Roblox for its price?
- Do generated, rigged characters import into Roblox and animate correctly?

## Sources
- `vault/reference/blender-to-roblox-pipeline.md`
- `vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`
- `vault/roblox-docs/avatar-accessories-and-layered-clothing-specs.md`
- `vault/roblox-docs/custom-characters-editable-image-layered-clothing.md`
- `vault/roblox-docs/higgsfield-3d-blender.md`
