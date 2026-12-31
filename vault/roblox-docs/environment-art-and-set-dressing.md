# Environment art and set dressing: Parts, meshes, ambient life, lighting, and Roblox's AI build tools
Checked: 2026-11-29 (re-check by about 2027-02-28)

Sources (all read 2026-11-29 through a summarizing fetch tool; numbers are as that tool reported them, so re-read the page before quoting a number into a spec):
- https://create.roblox.com/docs/performance-optimization/improve.md
- https://create.roblox.com/docs/art/modeling/specifications.md
- https://create.roblox.com/docs/art/modeling/texture-specifications.md
- https://create.roblox.com/docs/en-us/parts/solid-modeling.md
- https://create.roblox.com/docs/en-us/reference/engine/classes/PartOperation.md
- https://create.roblox.com/docs/en-us/parts/materials.md
- https://create.roblox.com/docs/en-us/parts/textures-decals.md
- https://create.roblox.com/docs/environment/global-wind.md
- https://create.roblox.com/docs/en-us/environment/atmosphere.md
- https://create.roblox.com/docs/en-us/environment/post-processing-effects.md
- https://create.roblox.com/docs/en-us/effects/beams.md
- https://create.roblox.com/docs/en-us/tutorials/curriculums/environmental-art/construct-your-world
- https://create.roblox.com/docs/en-us/assistant/guide.md (last updated 2026-11-24 per the page)
- https://create.roblox.com/docs/studio/texture-generator.md (English page says last updated June 2026)
- https://create.roblox.com/docs/en-us/studio/material-generator.md
- https://create.roblox.com/docs/en-us/studio/mcp.md
- https://create.roblox.com/docs/ai/accelerated-workflows.md
- DevForum, not official: https://devforum.roblox.com/t/optimization-for-roblox-environments/3844846 (a DevForum post, 2025-07-27, says it was reviewed by Roblox rendering staff), https://devforum.roblox.com/t/beta-cube-3d-model-updates-better-quality-and-bounding-box-control/3828156, https://github.com/boatbomber/WindShake

Evidence tags: `docs` = read on a create.roblox.com page. `devforum` = a creator's claim, unverified. `own-reasoning` = an inference, to be tested. Companion digests (not repeated here): `lighting-and-atmosphere.md`, `vfx-auras-particles.md`, `performance-identify-and-improve.md`, `instance-streaming.md`, `higgsfield-3d-blender.md`.

## 1. Parts, meshes, unions: what each costs
- `docs` Identical meshes batch into one draw call when their SurfaceAppearance or TextureContents match (and materials match when there is none). The performance page's own good example is one mesh asset reused 144 times. Each separately imported copy is a different asset, so importing a whole map as one file breaks batching. (improve.md)
- `docs` Set `RenderFidelity` to Automatic or Performance so meshes can fall back to simpler versions; Precise on many meshes is flagged as a common problem. Automatic switches by camera distance: under 250 studs highest, 250 to 500 medium, 500 and up lowest. Performance cannot be set on a PartOperation (union). (improve.md, PartOperation)
- `docs` Collision: Box has the lowest memory cost; Default and Precise cost more. Small anchored parts can use Box. (improve.md) `devforum` Turn collisions off on small decorative parts nobody touches. (a DevForum post)
- `docs` A single mesh import is capped at 20,000 triangles; geometry must be watertight, quads where possible, nonzero thickness. (specifications.md) `devforum` The importer was reported at 21k per mesh through the 3D Importer and 10k through other routes; the 20,000 on the docs page is the number to use, and the Studio import dialog is the final word.
- `docs` Unions: results over 20,000 triangles are simplified to 20,000; inputs must be watertight; in-game union operations are asynchronous, so do not run many. Solid modeling on meshes is behind a beta feature. `TriangleCount` is readable on a PartOperation. The docs give no triangle-per-union rule: measure with `TriangleCount`. (solid-modeling.md)
- `devforum` Parts vs meshes: the author of the rendering-team-reviewed optimisation post says prefer plain Parts where possible and keep meshes low-poly with detail in textures; other threads say there is no measurable difference. The official pages read give no per-part cost. Treat "Parts are cheap, a few thousand are fine" as common advice, not a Roblox statement: count your parts and measure (`performance-identify-and-improve.md`).
- `devforum` Draw-call budget of about 500 on low-end devices; transparent objects do not batch; many small SurfaceAppearances hurt (group by texture set); use one 1024 texture over four 512 ones; use MaterialService variants for tileable surfaces on non-hero assets. (a DevForum post)
- `docs` Texture streaming is automatic for MeshPart, Texture, Decal, SurfaceAppearance, MaterialVariant. Prefer individual textures over atlases unless the atlas is on batchable parts. A 1024 texture uses 4x the memory of a 512; minor images should be under 256x256. (textures-decals.md, improve.md)
- `docs` Texture sizes for meshes: a texture map suggestion of 256 for 5x5 studs, 512 for 10x10, 1024 for 20x20; PBR budget 1024 maximum at 8x8x8 units; one material and one UV set per mesh. Formats png, jpg, tga, bmp. The page has both a 4096 and a 1024 limit; target 1024. (texture-specifications.md)

## 2. Looks without meshes
- `docs` `Texture` (tiles, `StudsPerTileU/V`, `OffsetStudsU/V`, can be tweened) vs `Decal` (stretches to fit). A Texture can be scrolled with TweenService: a cheap way to animate water, conveyor, lava on a flat Part. (textures-decals.md)
- `docs` `MaterialVariant` in `MaterialService`: reusable tileable materials with Studs Per Tile and a Pattern, built on a base material; created with the Material Generator or by hand. Roblox also lists LeafyGrass, Grass, Sand, Sandstone, Slate, Snow, Glacier, Ice, CrackedLava, Basalt, WoodPlanks, Cobblestone, Pebble as base materials. Glass refraction is not supported on mobile. (materials.md)
- `docs` Atmosphere: Density, Offset, Haze, Color, Glare (needs Haze > 0), Decay (needs Haze and Glare > 0). Low Offset blends distance into the sky; high Offset gives a horizon silhouette. Post effects: Bloom, ColorCorrection (Brightness, Contrast, Saturation, TintColor), SunRays, DepthOfField, Blur. The pages give no mobile cost. (atmosphere.md, post-processing-effects.md) `devforum` Atmosphere does not show with the default skybox (a guide to lighting thread); SunRays were reported not to work on mobile in an old thread.
- `docs` Lighting style: `LightingStyle` (Realistic / Soft) and `PrioritizeLightingQuality` supersede `Technology`. See `lighting-and-atmosphere.md`.

## 3. Ambient life
- `docs` `Workspace.GlobalWind` (Vector3) drives terrain grass and dynamic clouds; a ParticleEmitter follows it only if `WindAffectsDrag` is on and `Drag` > 0; Fire and Smoke follow it by default. The page does not say it sways MeshParts, Parts or any foliage meshes, and it says nothing on mobile. Reduce Motion slows terrain grass. (global-wind.md) A search for "Leafy material sways on MeshParts" found no official statement: not confirmed.
- `devforum` WindShake (MIT licence): a module that shakes anything tagged `WindShake`; options `RenderDistance` (default 150), `MaxRefreshRate` (default 1/60 s), `MatchWorkspaceWind`; the author reports 77,750+ leaf meshes at 400+ FPS on their machine. Single-machine claim. A short sway module of your own also works; installing a third-party module is the manager's call.
- `docs` ParticleEmitter: 400 particles per second per emitter, 100 on mobile; particles do not batch well; changing emitter properties at runtime is costly. (`vfx-auras-particles.md`, improve.md) Slow dust "only provides micro motion" is the Roblox tutorial's own advice. (construct-your-world)
- `docs` Beam: Texture, Width0/Width1, `FaceCamera`, `TextureMode`, `CurveSize`, Transparency sequence. Test at lowest and highest Editor Quality Level. Good for light shafts, waterfalls, a flag-like ribbon. (beams.md)
- `docs` Lights: shadows disabled below graphics level 4; limit light count, range and angle. (improve.md) `devforum` Surface and Spot lights are cheaper than Point lights because point lights shadow in all directions; moving lights add cost. Neon parts give a glow without any light.
- `devforum` Particles as the main lever for "alive" (pollen, fireflies, falling leaves); layered random-interval sound over a bed (see `roblox-audio`). One thread warns decorative birds made of particles clip through objects and look wrong from some angles.

## 4. Composition and set dressing (official guidance)
From the Roblox environmental art curriculum ("Construct your world"), `docs`:
- Greybox first, then dress it; iteration between steps is normal. Modular kits (walls, corners, trim, door frames) are placed onto the greybox; pieces anchored once placed.
- Keep geometry that controls sight lines and engagement distances; crates and planters add cover and break up space.
- Wayfinding by colour and material: a colour theme per area, different floor materials for different spaces; neutral colours for neutral areas.
- Oversized landmarks (towers) give scale and intrigue about the wider world.
- Local lights give "points of reference and directionality"; surface lights mark routes; spotlights mark doorways.
- Set dressing gives "direct and indirect information about the world"; vary planters in shape, material and foliage so each feels distinct.
- Large slow foreground clouds between gameplay and the static background; keep particle speed slow.
- Delete unused greybox geometry and the baseplate; playtest on low-end devices before release.

Craft rules from creators (`devforum`, no source of strength; common advice, not measured): silhouette first, detail second; three-value read (dark mass, mid, light accent); big, medium, small shapes; one accent colour used small and often; clutter in clusters, not evenly; vary heights along the skyline.

## 5. Roblox's own AI tools in Studio (as of 2026-11-24)
- `docs` Assistant commands: `/generate_mesh <prompt>` makes a textured MeshPart from a text prompt or a reference image (not both in one request); optional bounding-box Part and a max triangle count, default 10,000. `/generate_procedural_model` makes a part-based model with adjustable attributes from a prompt or image (up to 50 per rolling 24 hours); `/segment_mesh` splits an imported mesh into up to five named parts (early preview; generated models up to eight parts); `/insert_asset`; Planning Mode (`/plan`, editable Markdown plan, runs only on Build); material generation (lightweight Material Generator) restyles existing parts; creates, edits and deletes instances and scripts; searches Creator Store and inventories. (assistant/guide.md)
- `docs` Texture Generator: needs a selected mesh; from the Model tab, Assistant `/generate_texture`, or the Studio MCP. Fast mode = 1K diffuse texture set on the MeshPart; Quality = 4K PBR through a SurfaceAppearance; 10 s previews. Do not describe geometry, reflectivity or transparency in the prompt. (texture-generator.md)
- `docs` Material Generator: text keywords to material tiles; Studs Per Tile and Organic (less repetition) sliders; Save & Apply Variant stores it in the Material Manager. Resolution not stated. (material-generator.md)
- `docs` Studio's own MCP server exposes tools to generate R15 animations, textured meshes, custom materials, procedural part-based models and avatars from text, search the Creator Store, insert assets by ID, load local images as references, run Luau in edit, client or server context, screenshots and video, input simulation, and `wait_job_finished` for generation jobs. Saving never publishes. (mcp.md) The `roblox-studio-mcp` skill covers the call surface; check which of these tools the connected server actually lists before planning around them.
- `devforum` Cube 3D mesh generation (the model behind `/generate_mesh`): Studio generations are saved to the creator's inventory; in-experience generations are not; no cost for the Mesh Generation API; open-source weights; the post does not say who owns the output and does not say whether the result is low-poly. Quality on complex models called weak by some commenters.
- Licence and ownership: the Assistant, Texture Generator and Material Generator pages say nothing on ownership. `accelerated-workflows.md` says generations follow Community Standards, you are responsible for content your generated material produces, and data-sharing preferences are on Creator Hub. A search found that the separate "AI-Based Tools Supplemental Terms" were reported folded into the main Roblox terms in April 2026 (third-party change log, not read in full). Roblox's own DevForum IP post says copyright for AI output is unsettled and that modifying output and combining it with assets you own strengthens your position. **Conclusion (our reading): using generated assets inside your own game looks fine; don't plan to resell them, and read the current terms before shipping many generated meshes.**

## 6. Image to Roblox build: limits that matter
- 20,000 triangles per mesh, watertight, one material, one UV set, 1024 textures as the practical ceiling; FBX can hold up to about 200 objects per file (devforum); OBJ imports as one mesh. Keep a prop to a few hundred to a few thousand triangles; import once and reuse the same MeshId for every copy.
- 3D generators (optional): see `higgsfield-3d-blender.md`. For blocky styles a scripted Blender build is often crisper. (Measured in one game.)
