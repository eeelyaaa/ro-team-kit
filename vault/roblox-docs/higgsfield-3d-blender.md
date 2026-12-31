# Higgsfield for 3D, Blender, and Roblox
Checked: 2026-11-10 (re-check by about 2027-02-10)
Sources:
- https://higgsfield.ai/plugins/blender
- https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent
- https://rar.design/posts/higgsfield-blender-plugin-guide.md (third party)
- Higgsfield model catalog and `higgsfield` CLI 1.2.2, read directly

**Optional.** Nothing in this kit needs Higgsfield: build models in Blender or take them from the Creator Store. It costs money, so say the cost and ask the manager before generating.

Limits of this check: nothing here is verified against Roblox's mesh import limits.

## Three ways in
| Route | Needs | Use it for |
|---|---|---|
| **CLI** (`higgsfield generate create`) | The CLI, signed in | Generating models as files, without Blender open |
| **Blender add-on** | Add-on installed, signed in, Blender 5.1+ | A person working inside Blender: seven tabs for scene builder, 3D model, character animation, image, video, camera, and assets |
| **Higgsfield Bridge** (`https://bridge.higgsfield.ai/mcp`) | Add-on, plus a connector the manager signs in to | Agents building directly in the open Blender scene |

The Bridge is separate from the standard Higgsfield connector. Which connector can generate depends on your AI tool: check before relying on it.

## 3D models in the catalog
- **Text to 3D:** `tripo_3d` (cheapest of the three), `meshy_v6_text_to_3d` (dearer, low poly and textured), `hunyuan3d_v3_1_text_to_3d`.
- **Image to 3D:** `tripo_p2_image_to_3d` (GLB or FBX, face limit up to 50,000), `meshy_v7_image_to_3d` (low poly, PBR, rigging), `tripo_h3_1_image_to_3d`, `sam_3_3d`.
- **Fixing models:** `meshy_v5_remesh` lowers polygon count and `meshy_v5_retexture` changes textures.
- **Rigging and animation:** `meshy_rigging` adds a humanoid skeleton and can apply one of about 697 stock clips. Non-humanoids may rig poorly.
- **Sprites:** `autosprite` turns a character image into a sprite sheet.

## Costs
They change and depend on the plan. Check with `higgsfield generate cost <model> ...` and tell the manager before generating. 3D costs much more than a small image.

## Pipeline to Roblox (not tested end to end)
1. Approve a reference image first. It's far cheaper than iterating on 3D.
2. Generate a low-poly GLB or FBX with the CLI, with a face limit suited to phones.
3. Open it in Blender with a Python script (headless where possible): check scale and pivot, reduce polygons, and export FBX or GLB.
4. Review it with the manager, then import through Studio, holding the queue locks.
5. Check it beside a character for size, pivot, materials, and collision.

## Gotchas
- Generated meshes suit props and background items. Close-up hero assets need manual cleanup, according to a third-party guide.
- Sources disagree on the add-on's Blender version: the official page says 5.1 or later, and one guide says 4.2 to 5.1.
- Don't copy other games' or brands' characters in prompts.

## Seen in use (measured in one game, November 2026; limits change)
- A text-to-3D job took about 5 minutes and gave about 9,000 triangles, one mesh, a 2048 texture.
- About four image jobs run at once per account; the rest are refused with a rate limit.
- References hold a look where words drift: a render of the real model, an approved image, or a finished job's id as the reference.
- The content filter can refuse a harmless prompt. Stop after the second refusal.
- Text-to-3D can ignore asked-for parts and smear the back. For a blocky style, a scripted Blender build was crisper and cheaper. The prompt is capped at 600 characters.
- Transparent PNGs can keep colour under fully transparent pixels: zero it before resizing or it fringes.
- Generated sound effects can come back near silent. Measure peak and loudness, and check the licence for commercial use before uploading any generated audio.
