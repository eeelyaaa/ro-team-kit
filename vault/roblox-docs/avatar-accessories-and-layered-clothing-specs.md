# Avatar accessories and layered clothing: official specs (Blender workflow)
Checked: 2026-12-20
Sources (all read on the checked date; each fact below names its page):
- Rigid specs: https://create.roblox.com/docs/art/accessories/specifications (also served at /docs/avatar/rigid-accessories/specifications)
- Layered specs: https://create.roblox.com/docs/art/accessories/clothing-specifications and https://create.roblox.com/docs/avatar/layered-accessories/specifications
- General mesh specs: https://create.roblox.com/docs/art/modeling/specifications
- Export: https://create.roblox.com/docs/art/modeling/export-requirements
- Textures: https://create.roblox.com/docs/art/modeling/texture-specifications
- Project and template files: https://create.roblox.com/docs/art/modeling/project-files
- Cages: https://create.roblox.com/docs/art/modeling/cage-meshes/create-cages
- Layered tutorial: https://create.roblox.com/docs/art/accessories/creating/modeling-setup and https://create.roblox.com/docs/art/accessories/rig-and-cage-existing-models
- Rigid tutorial: https://create.roblox.com/docs/art/accessories/creating-rigid (and /creating-rigid/importing, /creating-rigid/converting)
- Accessory Fitting Tool (AFT): https://create.roblox.com/docs/avatar/accessory-fitting-tool
- 3D Importer: https://create.roblox.com/docs/art/modeling/3d-importer
- Validation: https://create.roblox.com/docs/marketplace/validation-system and https://create.roblox.com/docs/art/validation-errors
- Old Blender validation add-on: https://create.roblox.com/docs/art/accessories/validation-tool
- Classic clothing: https://create.roblox.com/docs/art/accessories/classic-clothing
- Layered overview: https://create.roblox.com/docs/avatar/layered-accessories
- WrapLayer: https://create.roblox.com/docs/reference/engine/classes/WrapLayer
- Blender plugin: https://create.roblox.com/docs/art/modeling/roblox-blender-plugin

Note: pages were read through a summarising fetcher, so numbers were copied from its extraction. Spot-check any number you build a pipeline on against the live page. Two pages 404'd or came back thin (`/art/accessories/creating-3d-clothing`, `/cage-meshes/caging-best-practices`); gaps are listed at the end.

## Summary

- Two avatar item families. **Rigid** accessories (hats, hair, face, neck, shoulder, front, back, waist) do not deform: one single mesh on one attachment. **Layered** clothing (shirt, T-shirt, sweater, jacket, pants, shorts, dress/skirt, shoes; also layered hair) is skinned to the R15 rig and wraps over bodies through an inner cage and an outer cage.
- Both are capped at **4,000 triangles**, one mesh, watertight, no backfaces, quads preferred, no 5+ sided faces.
- Studio runs the **UGC validation** at upload (and via the AvatarCreationService), and the **Avatar Setup tool** and **Accessory Fitting Tool (AFT)** do the conversion from an imported mesh into an `Accessory` object with attachments and WrapLayer. Roblox says assets meant only for use inside your own experience do not have to pass validation, but running it still helps debugging.
- The Blender-based "Validation Tool" add-on is marked no longer in active development. Use Studio's validation, and the optional "Visualizing UGC Validation" beta plugin (File > Beta Features).
- Roblox supplies the cage and rig templates (zip files, see Templates). Never build your own cages and never add or delete cage vertices or change cage UVs.
- Classic 2D shirts and pants are the cheap alternative: a PNG/JPG on a template, 80 Robux per upload, but many user avatars do not support them.

## Templates and downloads (project-files page)

Base `https://prod.docsiteassets.roblox.com/assets/`:
- `modeling/meshes/reference-files/Rig_and_Attachments_Templates.zip` (R15 rig and attachment template)
- `modeling/meshes/reference-files/Clothing_Cage_Templates.zip` (full-body inner and outer cages; the tutorial refers to `Clothing_Cage.blend`)
- `modeling/meshes/reference-files/Body_Cage_Templates.zip` (15 body-part cages for bodies)
- `modeling/meshes/reference-files/Combined_Templates.zip` (rig + body cages + attachments)
- Mannequins (Classic, Rthro, Rthro Slender, with and without cages): `art/reference-files/ClassicMannequin.fbx`, `RthroMannequin.fbx`, `RthroSlenderMannequin.fbx` (plus `_With-Cages` variants; the caged FBX "may not import correctly without modification")
- `accessories/reference-files/Tshirt-model.fbx` (uncaged example), `Additional-FBX-assets.zip`, `Caging-examples.zip`
- Character templates (round, square, muzzle, semi-realistic, anime heads, etc.) under `art/reference-files/*.zip`
- Blender add-ons: Studio upload plugin (GitHub `Roblox/roblox-blender-plugin`), the old Validation Tool, and the Calisthenics skinning-check tool (`modeling/skinned-meshes/calisthenic-tool/CalisthenicsTool.zip`).

## Hard limits (table)

| Limit | Value | Source |
|---|---|---|
| Triangles, rigid accessory | 4,000 max | art/accessories/specifications |
| Triangles, layered accessory | 4,000 max | art/accessories/clothing-specifications |
| Triangles, any ordinary mesh | 20,000 max (avatar items have their own, lower budgets) | art/modeling/specifications |
| Mesh count | exactly one mesh per accessory | both spec pages |
| Faces | quads where possible, no 5+ sided faces | both spec pages |
| Geometry | watertight, no exposed holes, no backfaces, no zero thickness | spec pages, modeling/specifications |
| Bone influences per vertex | 4 max; no weight on the root bone; keep symmetric | clothing-specifications, modeling/specifications |
| Bones/joints transforms | frozen: scale 1,1,1, rotation 0,0,0; root at 0,0,0 | modeling/specifications |
| Max size, layered clothing (shirt, T-shirt, sweater, jacket, pants, shorts, dress/skirt) | 8 x 8 x 8 studs centred on attachment | clothing-specifications |
| Max size, eyebrow/eyelash | 1.5 x 0.5 x 0.5 studs | both spec pages |
| Max size, rigid, Normal (Rthro) body: Hat | 1.87 x 2.5 x 1.87 | art/accessories/specifications |
| Hair | 1.87 x 3.12 x 2.18 (off-centre: up 1.25, down 1.875, front 0.9375, behind 1.25) | same |
| Face | 1.87 x 1.25 x 1.25 | same |
| Neck | 2.95 x 3.68 x 2.16 | same |
| Shoulder | NeckAttachment 6.90 x 3.68 x 3.24; Collar 2.95 x 3.68 x 3.24; Shoulder 2.67 x 4.40 x 3.09 | same |
| Front | 2.95 x 3.68 x 3.24 | same |
| Back | 9.86 x 8.59 x 4.87 (Z: 1.623 front, 3.246 behind) | same |
| Waist | 3.94 x 4.29 x 7.57 (Y: 1.842 up, 2.457 down) | same |
| Max size, rigid, Slender body | Hat 1.78x2.5x1.78; Hair 1.78x3.12x2.08; Face 1.78x1.25x1.18; Neck 2.59x3.39x1.92; Front 2.59x3.39x2.88; Back 8.64x7.91x4.32; Waist 3.76x3.29x6.73 | same |
| Max size, rigid, Classic body | Hat 3x4x3; Hair 3x5x3.5; Face 3x2x2; Neck 3x3x2; Shoulder(Neck) 7x3x3, others 3x3x3; Front 3x3x3; Back 10x7x4.5; Waist 4x3.5x7 | same |
| Minimum attachments | at least 1 per accessory | both spec pages |
| Marketplace instance settings | Material Plastic, Transparency 0, VertexColor (1,1,1), no extra Scripts/Parts inside the Accessory | both spec pages |
| UV sets | one UV set only; all UVs in 0..1; overlap allowed | modeling/texture-specifications |
| Materials per mesh | one | modeling/texture-specifications |
| Texture formats | png, jpg, tga, bmp | texture-specifications |
| Texture size, general | up to 4096x4096 in general; Marketplace layered/rigid textures max 2048x2048 | texture-specifications; spec pages |
| PBR maps | Albedo RGB 24-bit; Normal RGB 24-bit, OpenGL-style tangent space only; Roughness, Metalness, Emissive mask single-channel 8-bit | texture-specifications |
| Emissive maps | allowed only for creators in the Trusted Creator Program | validation-errors |
| Cage names | `<Mesh>_InnerCage`, `<Mesh>_OuterCage` | clothing-specifications |
| Cage UVs off-template | layered: error above 100 off-template UVs; full-body cage: above 7 | validation-errors |
| Outer cage distance | error if more than 0.60 units from the mesh; error if over 30% of outer cage vertices lie inside the mesh | validation-errors |
| Animation export | one animation track per file | modeling/specifications |
| Classic clothing | T-shirt square image (e.g. 512x512); shirt/pants on the template; 80 Robux per upload | classic-clothing |

Body scale mapping (Importer Rig Scale to AvatarPartScaleType): Normal = Rthro = ProportionsNormal; Slender = Rthro Narrow = ProportionsSlender; Classic = Default = Classic.

Texture size discrepancy (see "Not verified"): the validation page lists per-map limits for SurfaceAppearance as ColorMap up to 1024 px and Normal/Metalness/Roughness up to 256 px, which is lower than 2048. Plan for the lower numbers.

## Attachment names

| Accessory type | Attachment name(s) |
|---|---|
| Hat | HatAttachment |
| Hair | HairAttachment |
| Face, eyelash, eyebrow | FaceFrontAttachment, FaceCenterAttachment |
| Neck | NeckAttachment |
| Shoulder | Right/LeftShoulderAttachment, Right/LeftCollarAttachment, NeckAttachment (shoulder ones move with the arm, collar ones do not) |
| Front | BodyFrontAttachment |
| Back | BodyBackAttachment |
| Waist | WaistFrontAttachment, WaistCenterAttachment, WaistBackAttachment |
| Layered tops (shirt, T-shirt, sweater, jacket) | BodyFrontAttachment |
| Layered bottoms (pants, shorts, dress/skirt) | WaistCenterAttachment |

The AFT generates the correct hierarchy and attachment names for you. The 3D Importer also recognises mesh objects with an `_Att` suffix as attachment points, but only on meshes that carry cage data (clothing-specifications). The docs do not describe `_Att` for rigid accessories.

## Checklist: rigid accessory (hat, hair piece, glasses, back, waist, shoulder, neck, face, front)

1. Pick the type and body scale first (Normal/Rthro, Slender, Classic). Read its size row above. Model to fit the smallest bounding box that applies to all three scales if it will sell, otherwise one is enough for in-game use.
2. Model one mesh, under 4,000 triangles. Quads; no n-gons of 5+ sides; closed (watertight); no zero-thickness shells; no interior hidden faces; no stray vertices.
3. Keep the mesh centred near the origin at the accessory's attachment position. Validation fails "not centered" and "position outside bounds" otherwise.
4. Apply all transforms (location, rotation, scale) and delete history before export. No armature, no bones: a rigid accessory with skinning data fails.
5. UV unwrap one UV set, everything within 0..1.
6. One material only. Texture: albedo (and optional normal/roughness/metalness). Keep textures opaque (colour and normal maps must have no transparent pixels). Use at most 1024 px ColorMap to be safe, 2048 hard cap for the Marketplace.
7. Remove vertex colours, or set them to pure white (1,1,1, alpha 1).
8. Export FBX from Blender: Path Mode Copy, Embed Textures on, Apply Scalings = FBX Unit Scale, Add Leaf Bones off, Bake Animation off.
9. Studio: Home > Import. Check the preview and the importer messages. The asset arrives as a Model with textures on MeshPart.TextureID, or a SurfaceAppearance for PBR.
10. Avatar tab > Accessory (AFT): select the MeshPart, choose Accessory and the attachment location (for example Hat, Back), adjust position/scale/rotation inside the bounding box (it turns red when out of bounds), click Generate MeshPart Accessory. The tool creates the Accessory hierarchy, sets AccessoryType, and creates the attachment.
11. Equip it on test characters (all three body types), then run the validation (Avatar Setup / upload flow). Set Material Plastic, Transparency 0, no extra objects.

## Checklist: layered clothing (shirt, jacket, pants, skirt, shoes)

1. Start from Roblox's `Clothing_Cage.blend` (Clothing_Cage_Templates.zip). Save-as your own project. Never create your own cage meshes.
2. Duplicate the template InnerCage as the starting render mesh, clear its parent keeping the transform. Name it, for example, `LongSleeve`. Rename the template cages `LongSleeve_InnerCage` and `LongSleeve_OuterCage` and hide them.
3. Delete the `colorSet1` colour attribute (Object Data > Color Attributes) from your render mesh so helper vertex colours do not clash with the texture.
4. Model the garment over the mannequin: trim, add and smooth geometry, sculpt folds, close all holes so it is watertight. Stay under 4,000 triangles. Stay within 8 x 8 x 8 studs. Avoid clustering vertices (a "maximum vertex density" check exists) and coplanar overlapping faces.
5. Unwrap one UV set inside 0..1. Texture as for rigid accessories.
6. Rig: use the R15 rig template armature (Rig_and_Attachments_Templates). Parent the mesh to the armature with Automatic Weights, then weight-paint where limbs bend. At most 4 bones per vertex, and no weight on the root bone. Do not skin to joints outside the R15 set.
7. Cages: the render mesh sits over the InnerCage. Reshape only the OuterCage so it fully covers the garment, as close to it as possible, with even face sizes and symmetry. Do not add or delete cage vertices, do not touch cage UVs. Both cages keep the template UV layout. Cage names must be exactly `<MeshName>_InnerCage` and `<MeshName>_OuterCage`.
8. Check the outer cage against the garment: no garment vertices poking outside the outer cage, no cage more than about 0.60 units away from the mesh, not more than 30% of outer cage vertices inside the mesh.
9. Freeze bone transforms (scale 1, rotation 0). Remove unused data (orphan data, leftover keyframes, extra objects).
10. Export render mesh, both cages and the armature together in one FBX: Path Mode Copy, Embed Textures on, Apply Scalings = FBX Unit Scale, Add Leaf Bones off, Bake Animation off.
11. Studio 3D Importer: confirm Uses Cage is enabled (cages detected), Rig Type R15 and the right Rig Scale. Cage meshes become a WrapLayer inside the MeshPart (an outer-cage-only mesh becomes a WrapTarget).
12. AFT: Clothing > pick the AssetType. Test on several bodies and over other layered items. Adjust cage vertices with the Cage Editing tools for small fixes only (large fixes go back to Blender). Choose the auto-skinning mode (EnabledPreserved keeps your skin weights, EnabledOverride transfers skinning from the avatar). Generate.
13. Validation: WrapLayer MaxSize and Offset must be zero.

Shoes: the validation page has extra shoe checks (cage must modify the correct foot region, render mesh must overlap the modified cage region). Treat shoe cages as needing a clear, visible deformation around the foot.

## Checklist: hair, beards, brows

1. Rigid hair: follow the rigid checklist, type Hair, attachment `HairAttachment`, size row "Hair" (note the asymmetric off-centre limits). Beards and moustaches are face accessories: `FaceFrontAttachment` or `FaceCenterAttachment`, "Face" size row.
2. Eyebrows and eyelashes: max 1.5 x 0.5 x 0.5 studs. They cannot be uploaded alone; they must ship bundled with a body or makeup asset, with the objects named `EyebrowAccessory`, `EyelashAccessory`, `HairAccessory`.
3. Brows and lashes must use skinning transfer: WrapLayer AutoSkin set to EnabledOverride, weighted fully to the transfer joints (RBX_Leader / RBX_Follower), and not to Head or Neck. Eyelash vertices on RBX_Leader must be near the eye landmarks of the inner cage.
4. Layered (wrapping) hair follows the layered checklist (cages, 4k tris, R15 skinning). The docs give no extra hair-specific cage rules or hair-specific numeric limits for layered hair; the hair size table is for rigid hair.
5. Hair sections that overlap thinly (cards, planes) risk "not opaque enough from a view direction" and zero-thickness failures. Give hair volume (closed shells), do not rely on single-sided planes.

## Checklist: classic 2D clothing (cheapest option)

1. Download the shirt/pants templates from the classic clothing page. Regions: 128x128 torso front/back, 64x128 torso sides and limbs, 128x64 torso top/bottom, 64x64 limb ends. T-shirt is a single image, for example 512x512, on the front of the torso.
2. Export PNG or JPG. Test in Studio on a block avatar with Shirt / Pants / ShirtGraphic objects (free). Upload via Creator Dashboard > Avatar Items > Classics (80 Robux).
3. Caveat from the docs: many marketplace avatars do not support 2D classic clothing, so it will not show on them.

## Fails validation (problem, how to detect in Blender, how to fix)

| Problem (validation wording, abbreviated) | Detect in Blender | Fix |
|---|---|---|
| Backfaces / exposed holes / not watertight | Overlay > Face Orientation (red = back); Edit mode, Select > Select All by Trait > Non-Manifold; 3D-Print toolbox | Recalculate Normals Outside (Shift+N), fill holes, close open boundaries. The 3D Importer has "Invert Negative Faces" (off by default) as a rescue, but fix at the source. Docs name watertight/no backfaces as a hard rule |
| Non-manifold / zero-thickness | Select Non-Manifold; thin flat sheets | Solidify planes; add real volume ("Meshes cannot have zero thickness") |
| Zero-area triangles in mesh ("zero-area triangle in model mesh") | Select by Trait > Faces by Sides, Mesh > Clean Up > Degenerate Dissolve preview; Merge by Distance | Dissolve degenerate geometry, Merge by Distance |
| Coplanar intersecting triangles | Z-fighting in viewport, duplicate faces | Delete duplicate or overlapping faces, merge vertices, avoid layered flat shells at the same plane |
| N-gons (5+ sides) / non-quads | Select by Trait > Faces by Sides, Greater Than 4 | Triangulate or rebuild as quads (the docs ask quads where possible) |
| Unapplied transforms / not centered / position outside bounds / mesh scale too small or large | Object properties show non-1 scale or rotation; N panel; dimension readout | Ctrl+A > All Transforms, centre geometry at the intended origin, scale to the size row. Bones: freeze to scale 1, rotation 0 |
| Stray/loose vertices inflate bounds ("sparse geometry") | Select > Select All by Trait > Loose Geometry | Delete loose verts and floating micro-geometry |
| UV outside 0..1 or zero-area UV triangles | UV Editor, enable "Display Stretch", look for points outside the tile | Pack/scale UVs inside the 0..1 tile, spread collapsed UV islands. One UV set only |
| Cage UVs or vertices changed | Compare to template; vertex count changed | Re-append cages from the official template, redo the fit using vertex moves only |
| Vertex colours not white ("Invalid vertex color") | Object Data > Color Attributes; delete `colorSet1` and any others | Delete colour attributes or set them to white, alpha 1 |
| Too many materials / TextureID plus SurfaceAppearance both set / none set | Material slots count; Studio MeshPart properties | One material; use either TextureID or a SurfaceAppearance, not both, not neither |
| Texture too large / not opaque | Image resolution in Image Editor; alpha channel | Resize to stated limits (aim for 1024 or less); remove alpha from colour and normal maps. Normal map must be OpenGL convention |
| Weights: more than 4 influences, weight on root bone, skinned to non-R15 joints | Weight Paint mode; Vertex Groups > Limit Total 4, Normalize All | Limit Total to 4, remove root weight, delete non-R15 vertex groups |
| Rigid accessory has skinning data | Armature modifier or vertex groups present | Remove vertex groups, armature and modifiers before export |
| Layered mesh lacks cages / WrapLayer | Outliner: no `_InnerCage`/`_OuterCage` objects | Append template cages and rename to match the mesh exactly |
| Outer cage too far (over 0.60), intersects mesh (over 30% inside) | X-ray view of cage over mesh | Move outer cage vertices outward/inward as a sculpt, keeping topology |
| Layered garment too big when deformed / vertices cluster | Visual on mannequin; dense areas | Shrink outer cage, redistribute dense vertices |
| Asset not opaque enough from a view direction / mesh invisible | Look at orthographic views from all 6 sides | Add surface area facing every direction (thin flat meshes fail) |
| Bounding box too big or too small for body scale | Dimensions panel versus size table | Rescale mesh, move closer to the attachment |
| Attachment wrong name, missing, or far from surface | Check names against the attachment table | Let AFT generate attachments; keep them on or near the mesh surface |
| Non-zero Transparency, wrong material, extra objects/tags | Studio properties | Transparency 0, Plastic, remove scripts, extra parts and tags |
| Emissive map used | SurfaceAppearance contents | Remove, unless in the Trusted Creator Program |

Blender-side helper: the old Roblox Validation Tool add-on checks layers, transforms, unused data, keyframes, attachment points, intersection of geometry with cages, and texture format. It is no longer in active development, so Studio validation is the authority.

## Export and import settings

- Blender FBX (export-requirements page): Path Mode Copy; Embed Textures enabled; Transform > Apply Scalings = FBX Unit Scale; Armature > Add Leaf Bones disabled; Bake Animation disabled unless exporting animation. The page gives no up-axis setting and no glTF settings.
- cages doc: export render mesh and cages together as one .fbx or .gltf; for FBX, Apply Scalings = FBX Unit Scale.
- 3D Importer: Scale Unit default is Studs; World Up Top and World Forward Front by default; Merge Meshes off (keep off for avatar items so cages stay separate); Invert Negative Faces off by default; Use Imported Pivot on; Keep Zero Influence Bones off by default; Uses Cage turns on when cages are detected; Rig Type R15 with Rig Scale Default/Rthro/Rthro Narrow; "Validate UGC Body" opens the Avatar Setup tool. glTF files import with extra Model layers; delete them. A node and mesh sharing a name get a `_Node` suffix.
- What each tool generates: Importer makes MeshParts, a rig, and WrapLayer/WrapTarget from cages; AFT builds the Accessory hierarchy with Handle, sets AccessoryType, and creates body attachments and WrapLayer for clothing; Avatar Setup can generate a Roblox-supported cage and runs the checks.

## Using these on NPCs inside an experience vs publishing

- Validation and Marketplace rules apply to publishing. The validation page states that assets used only inside your own experience do not have to pass, but running validation still finds problems.
- The accessory conversion page says a finished Accessory can be equipped through a HumanoidDescription or by placing it under a character Model, or saved to the Toolbox.
- The layered overview says layered accessories on non-standard character models are covered under Character appearance (`/docs/characters/appearance`, not read in this pass). For NPC rigs and layered clothing support, see `custom-characters-editable-image-layered-clothing.md`.
- Layered items need a body with an outer cage. A reference body "Lola.fbx" has no cage data and cannot equip layered clothing.

## Not verified / unclear in the docs

- Texture size limits conflict: 4096 (general), 2048 (Marketplace accessory textures), 1024 (UV map line) and per-map limits of 1024 colour and 256 for normal/metalness/roughness in the validation errors page. Not resolved; test by uploading.
- Rigid accessory pages do not mention Handle naming, `_Att` for rigid attachments, orientation or pivot convention coming out of Blender (axis, forward), or attachment orientation. The 3D Importer defaults are World Up Top, World Forward Front, Scale Unit Studs.
- Explicit rules for normals and vertex colours: the validation text covers "Invalid vertex color", but I did not see a dedicated "flipped normals" error; the watertight/no-backfaces rule is the only wording, and the last ~23k characters of the validation-errors page were not read.
- No glTF export settings are given on the export page.
- Per-garment triangle budget for shoes and the shoe-specific size limits were not stated; layered hair-specific limits are not stated.
- The mesh specs page does not say units, pivot, or orientation for ordinary meshes; the layered tutorial pages that cover trimming, texturing and caging steps (`/art/accessories/creating/trimming` and the following pages) were not read.
- Caging best practices page (404 at the guessed URL) and the Avatar Setup tool page were not read; WrapTarget details, layering order and maximum equipped layered items are not stated in the pages read.
- The 4k limit for all layered types is as stated; the Marketplace may also enforce a minimum bounding box ("meshes smaller than the minimum allowed") whose numbers are not in the pages read.
- Items 5 to 7 of the Visualizing UGC Validation plugin and Studio's validation run steps were not read in detail (the page was truncated).
- The Marketplace listing requirements (Roblox Plus or Premium, upload fee, publishing advance) are mentioned on the rigid tutorial intro page and not detailed here.
