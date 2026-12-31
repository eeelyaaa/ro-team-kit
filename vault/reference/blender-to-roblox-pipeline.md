# Scripted Blender to Roblox model pipeline

**What this is:** how to produce Roblox models from Python scripts that rebuild them in Blender, export FBX, and get coloured and stored by a script in Studio.

- **Written:** 2026-11-11, from nine builder scripts and their Studio setup scripts, made for one game in development.
- **Tested in Blender and Studio:** builders rebuild from nothing and export; headless runs; the coordinate mapping; the importer settings below; offsets taken from the pivot; the limits of mirroring; the self-checks, on one large asset.
- **Not tested:** speed on phones (no draw-call, memory or frame-time measurements); any art style other than smooth, rounded, low-detail shapes; textured or UV-mapped models; skinned meshes; glTF export; Blender on Mac.
- **Risk:** one mesh per colour role raises the mesh count, and the cost of that on phones was never measured.
- **Roblox docs:** the 3D Importer options named here (Merge Meshes, Scale Unit, Set Pivot to Scene Origin) and the limit of 20,000 triangles per mesh are documented, see `vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`. The axis mapping, and that imported MeshPart positions are bounding-box centres, are measured only.
- **Check again when:** Studio's importer changes.

The short version is in `vault/playbooks/modeler-3d.md`.

**Words used here:** *headless* means Blender runs from the command line with no window. A *builder* is a Python script that makes one asset. A *colour role* is a named part of a model that gets one colour, such as Body, Trim or Glass.

## 1. When to script a model, and when not to

Script it when the shape is geometric and will change: walls, ramps, buildings, props, hard-surface held items. A scripted model can be rebuilt after a number changes, reviewed as a diff, and re-exported by any agent on any machine.

Don't script it when:
- The shape is organic or sculpted (creatures, cloth, terrain-like forms). Describing it in code costs more than modelling or generating it.
- It is a one-off that will never be rebuilt. Hand modelling or generation (`vault/roblox-docs/higgsfield-3d-blender.md`) is faster.
- It is simple enough to build from Roblox parts. Benches and blocky trees are often fine as plain parts.

## 2. The builder script

One Python file per asset in the game's tools folder. Running it produces the whole asset from an empty scene.

**Wipe and rebuild.** The script deletes what it made last time (its own collections, or everything in a headless run) and builds again. Never edit the result by hand in Blender: the next run erases it. Geometry changes go into the script.

**Two collections.** Keep editable pieces in a `<Asset>_Parts` collection, each tagged with custom properties `group` (which prop it belongs to) and `role` (its colour role). A `build_export()` step joins pieces by (group, role) into an `<Asset>_Export` collection: evaluated meshes with modifiers and transforms baked in, doubles removed, normals recalculated, triangulated. Only the export collection goes into the FBX.

**Helpers worth having.** Write them once and copy them between builders:
- A bevelled prism: a 2D outline extruded along one axis, then a bevel on the sharp edges a filter accepts. The filter is what lets floor-contact edges stay sharp while exposed edges are rounded.
- A box and a cylinder defined by their extents, so pieces are made at size and never scaled (scaling distorts bevels).
- A revolve: a profile spun around an axis, for discs, drums and towers. Points at radius zero become poles.
- A sweep: a profile carried along a path such as an arc, with caps, for curved walls and paths. Real curves read better than straight segments faked into a curve.
- A fillet: rounds the corners of an outline with a radius per corner before it is extruded or revolved.
- A tube along a list of points, for rails and cables.

**The result.** The script ends by leaving a JSON-serialisable `result`: triangle count per export mesh, sizes, total triangles, files written, and any validation findings. An agent reads numbers from it and never has to open Blender to learn whether the build is within budget.

**Paths relative to the script.** Find the repo root from the script's own location, so nothing holds an absolute path and the builder runs on any machine:

```python
import os
ROOT = globals().get("REPO_ROOT") or os.environ.get("GAME_ROOT") or (
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if "__file__" in globals() else None)
if not ROOT or not os.path.isdir(os.path.join(ROOT, "assets", "models")):
    raise RuntimeError("Set REPO_ROOT before exec, or run with blender --python")
```

`__file__` exists when Blender runs the file with `--python`. It does not exist when the text is run through `exec`, so allow a caller-set variable or an environment variable, and fail loudly if the folder is not the repo.

**Flags.** Read options from globals so a wrapper can set them before running the builder: an export flag (no FBX is written unless it is set), and for slow builders a mode that skips validation or runs only validation.

## 3. Running headless

```
blender -b --factory-startup --python tools/blender_<asset>.py
```

`-b` runs without a window. `--factory-startup` ignores the user's preferences and add-ons, so the result does not depend on the machine. In a headless run the script can start from an empty file and save the `.blend` normally.

**Previews by headless render.** A small render module sets a camera from a position and a target, switches to the Workbench engine with material colours, cavity shading and soft shadows, and writes a PNG:

```
blender -b assets/models/<asset>.blend --python <script that calls render_view(...)>
```

Give the camera in Roblox coordinates and map it the same way the builders do. An orthographic option gives top-downs and elevations; a near clip plane on an orthographic camera gives section cuts. A file started from factory-empty has no World, so create one before setting the background colour. Workbench does not need a GPU window.

**Pictures of the look, for approval:** use EEVEE with the Standard view transform (colors stay as picked), a sun and a soft sky. Read every position from the map plan's numbers, and render the start, the middle and the finished state from the same camera, plus one from behind the player at phone shape. These pictures show what a plan from above can't: a sign hiding a pad, a roof blocking the camera.

**Why not drive an open Blender session.** Running builders through an MCP connection to the manager's open Blender worked, but a long build could freeze the live window, and it touches whatever the manager has open. Headless leaves their session alone. Keep the MCP route for quick looks at a scene, not for builds.

**Never hand-save over a headless build.** If the built `.blend` is also open in a Blender window, saving there writes the window's older state over the fresh file. Reload it or close it first.

## 4. Units and axes

- **1 Blender unit = 1 stud.** Leave scene units alone and model at stud sizes.
- **Point mapping.** With the export settings in section 5, a Blender point `(x, y, z)` lands at Roblox offset `(-x, z, y)` from the pivot. Blender +Z is Roblox up. Blender Y is Roblox Z. X flips.
- **Held items:** pick one forward axis for every item (for example, point a sword's blade or a torch's flame along Blender -Y, which becomes Roblox -Z, the direction a part's front faces) and put the origin where the hand holds it.
- **Props:** model each around its own anchor at the floor centre. Put several props in one file by giving each an anchor far from the others, and set each export mesh's object origin to its prop's anchor.
- **Map-wide meshes:** author them in Roblox coordinates and convert with one function, `M(x, y, z) = (-x, z, y)`, anchored at the world origin. The mesh then imports exactly where it was designed, and numbers in the builder match numbers in the map script.

Verify the mapping once per game with an off-centre marker: author something on one side in Blender and check which side it lands on in Studio.

## 5. Export settings

FBX, selection only (the export collection), meshes only:

| Setting | Value | Why |
|---|---|---|
| Apply scalings | `FBX_SCALE_ALL` | gave 1 unit = 1 stud with the importer's unit set to Stud |
| Forward / up | `-Z` forward, `Y` up | produces the point mapping in section 4 |
| Modifiers | applied | bevels are modifiers or baked bmesh operations; unapplied ones vanish |
| Smoothing | `FACE` | normals come from the mesh's own smooth and sharp marks |
| Animation, leaf bones | off | static meshes |
| Path mode | copy, textures embedded | harmless without textures |

Before export: join by (group, role), remove doubles, recalculate normals, triangulate (concave caps survive that way). Mirroring a piece with a negative scale flips its normals; reverse the faces after mirroring.

If an import arrives huge or tiny, the scale setting and the importer's unit disagree. Fix the pair once and never change it per asset.

## 6. Import in Studio

Home > Import 3D, pick the FBX. Settings that worked:

- Merge Meshes **off**. On, everything becomes one MeshPart: no colour per role, no moving parts.
- Scale unit **Stud**.
- Set Pivot to Scene Origin **on**. The model's pivot is then the Blender origin, which the setup script relies on.
- World forward Front, world up Top (the defaults).
- Upload on.

What arrives: a Model named after the file, one MeshPart per export mesh with names kept, real stud sizes, all grey plastic. Colours from Blender do not carry over; that is expected.

**Who drives the importer.** No scripted route was used for this pipeline. The manager does it by hand from the file path and the settings above, or an agent that can control the screen drives the dialog, after taking its turn (`vault/playbooks/verification.md`). The upload needs the manager's approval of that asset first.

## 7. The Studio setup script

One script per asset (or one generic script with a table entry per asset). It turns the raw import into stored, coloured, placeable meshes.

**One mesh per colour role.** A MeshPart has one colour and one material. Split each prop into a few meshes named `<Group>_<Role>` (3 to 8 roles a prop). A recolour or a skin is then a second colour table with no re-export.

**A colour and material table.** The script maps role to colour and material and applies it to every mesh whose name ends in that role. Warn about any mesh with no entry; it would stay grey.

**Offsets from the pivot.** The importer reports each MeshPart's position as the centre of its bounding box, not its Blender origin. So a mesh's own CFrame says nothing about where the prop's anchor is. Take every offset from the model's pivot:

```lua
local pivot = imported:GetPivot()              -- the Blender origin, if Set Pivot to Scene Origin was on
local anchor = pivot * CFrame.new(anchorOffset) -- the prop's anchor, mapped (-x, z, y) from Blender
for _, mesh in imported:GetChildren() do
	local group, role = mesh.Name:match("^(.-)_(%a+)%d*$")
	local style = ROLES[role]
	if style then
		mesh.Color, mesh.Material = style.color, style.material
		mesh.Anchored, mesh.CanCollide, mesh.CanQuery, mesh.CanTouch = true, false, false, false
		mesh:SetAttribute("Offset", anchor:ToObjectSpace(mesh.CFrame))
		mesh.Parent = storage[group]
	else
		warn("no colour role for " .. mesh.Name)
	end
end
```

**Storage layout.** One folder per group under a storage service (`ServerStorage.MapAssets.<Group>` for map pieces, a replicated folder for items clients need). Each mesh carries its offset from the group anchor. A `placeMeshes(parent, group, cframe, colourOverride)` function in the world build clones the group and sets each clone to `cframe * offset`. Move the raw import to an imports folder so the workspace stays clean and a fresh import replaces the old one.

**Parts that change at runtime** (something that lights up, a panel that changes colour) stay separate meshes and carry attributes for their states, so game code can find and recolour them.

**Moving parts** (a magazine, a lid, a lever) are exported as their own meshes with the object origin at the hinge or seat, and the setup script joins them with a Motor6D named after the part. See `vault/reference/animation-authoring.md` section 6.

If the project has an asset gallery, re-run its script from the setup step so the new model shows up beside the others.

## 8. Colliders and the part-built fallback

- **Colliders are simple parts, never mesh collision.** Visual meshes have CanCollide, CanQuery and CanTouch off. Invisible boxes, wedges and cylinders (transparency 1, collide on, query on) carry collision and raycasts. Movement stays predictable and the physics cost is low.
- If the map was greyboxed from parts first, the greybox parts become the colliders: hide them, skip their decoration, place the meshes over them.
- **Keep the fallback.** When the stored mesh group is missing, the world build makes the old part-built version. A fresh place, or one where the import has not been done, still builds and plays.

## 9. Mirroring

A map with two mirrored halves is often built by reflecting each CFrame across the centre plane. A CFrame is a rigid transform: position and rotation, no negative scale. So reflection through a CFrame can only move and turn a mesh, never produce its mirror image.

- **Works:** meshes symmetric about their own axes (a barrel, a disc, a symmetric planter). The mirror image equals a rotated copy.
- **Does not work:** anything asymmetric (a curved wall, a ramp, a building with a door on one side). The reflected copy shows the same handedness as the original, which is wrong for the other half.

For asymmetric pieces, build both sides in Blender: run the build function with a sign that reflects one axis, reverse the faces, give the mirrored copy separate roles if its colours differ, and place the result once, not mirrored.

## 10. Z-fighting, shading and self-validation

**Z-fighting.** Never leave a face coplanar with a face of a different colour. Raise details at least 0.04 studs proud of the surface (starting point), and prefer sinking a detail into its base to sitting it flush. Same-colour coplanar faces do not show.

**Shading angle.** Shade smooth, then mark edges sharp where the face angle passes a limit (35 to 40 degrees suited a rounded style; a harder style wants a lower limit). Bevels then read soft while panel breaks stay crisp. Newer Blender versions dropped the mesh auto-smooth setting; marking sharp edges by angle works in both. One addition that helped: also mark an edge sharp when its two faces differ greatly in area and meet at more than a few degrees, which stops a thin bevel strip from smearing shading across a large flat face.

**Checks a builder can run on itself.** Worth writing for a large asset with many overlapping pieces. Split the parts into connected islands, build a BVH per island, and report:
- **Crossings:** triangle pairs whose intersection runs through the interior of both, with the depth. A piece deliberately sunk into another reports its sink depth, so set a threshold that separates a graze from a real penetration.
- **Coplanar faces:** faces of different roles, facing the same way, closer than a small distance. These will z-fight.
- **Floating islands:** flood-fill "touches" from every island that reaches the ground; anything not reached hangs in the air.
- **Bad geometry:** non-manifold edges and zero-area faces.
- **Keep-out volumes:** nothing inside the playable area that should be outside it.

The checks are slow on a big asset, so give the builder a fast mode that skips them and a mode that only re-runs them. Put the findings in `result` and keep the list empty.

## 11. Budgets

Set budgets per game and write them in `team/style-guide.md` before the first builder. Decide four numbers:

1. **Triangles per mesh.** Start from the platform limit (check the current mesh specification) and aim well below it. Have the export step split a role into numbered chunks when it would pass a margin under the limit.
2. **Triangles per prop class** (small prop, held item, building).
3. **Triangles for the whole map.**
4. **Part and mesh count for the whole map.**

How to choose: take the weakest device the game targets, build a test scene at the density you expect, and measure on that device. No figures are given here, because none were measured on a phone. Two rules that hold regardless: avoid single huge meshes that can never be culled (split map-wide meshes by area), and count meshes as well as triangles, because one mesh per role multiplies the mesh count.

Every builder reports its triangle counts in `result`; compare against the budget on every run.

## 12. Checklist after a rebuild

1. `result` read: triangles within budget, validation list empty.
2. Preview renders looked at (proportions before detail).
3. FBX imported with the settings in section 6; the old import replaced.
4. Setup script run; no "no colour role" warnings; nothing grey.
5. World rebuilt; meshes sit on their colliders (walk into them, check a few by position).
6. Part and mesh count checked against the budget.
7. Spawns not blocked; NPC paths still resolve; runtime-state attributes still present.
8. An off-centre feature is on the correct side (mapping and mirroring).
9. Looked at on screen in Studio; until then the look is `UNVERIFIED`.
10. Asset notes updated, and the gallery if there is one; the manager told to save the place.
