# Custom characters: EditableImage painting, sectioned meshes, layered clothing, loading Roblox items
Checked: 2026-12-19 (re-check by about 2027-03-19; these APIs changed often in 2024-2026)
Sources:
- https://create.roblox.com/docs/reference/engine/classes/EditableImage
- https://create.roblox.com/docs/reference/engine/classes/EditableMesh
- https://create.roblox.com/docs/reference/engine/classes/AssetService
- https://create.roblox.com/docs/reference/engine/classes/InsertService
- https://create.roblox.com/docs/reference/engine/classes/MeshPart
- https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance
- https://create.roblox.com/docs/reference/engine/classes/Bone
- https://create.roblox.com/docs/reference/engine/classes/WrapTarget
- https://create.roblox.com/docs/reference/engine/classes/WrapTextureTransfer
- https://create.roblox.com/docs/art/characters/specifications
- https://create.roblox.com/docs/characters/appearance
- https://create.roblox.com/docs/avatar/in-experience-creation-makeup
- https://create.roblox.com/docs/avatar/makeup/specifications
- DevForum (staff/announcements, not docs): https://devforum.roblox.com/t/editableimages-do-not-support-server-to-client-replication/3473981 , https://devforum.roblox.com/t/experiences-using-marketplace-items-policy-update/2605893

Limits of this check: pages read through a summarizing fetch tool, not line by line; nothing run in Studio. Community Standards (help.roblox.com) refused automated reading.

## Key facts
**EditableImage / EditableMesh**
- EditableImage max 1024x1024, can't be resized. Strict client-side memory budgets (server, Studio and plugins unlimited); create calls return `nil` when the device budget is exhausted. A 1024² image is about 4 MB (forum).
- Both fail by default in published games: enable "Enable Mesh / Image APIs" (Creator Dashboard) or "Allow Mesh / Image APIs" (Studio Experience Settings). Forum (Roblox announcement): creators must be **ID-verified** to publish experiences using them and opt in to terms.
- They **do not replicate** (staff: intentional). Draw on each client; send compact stroke data if others must see it.
- Show one on a MeshPart with `MeshPart.TextureContent = Content.fromObject(image)`; live-updates. SurfaceAppearance content can also hold one.
- Loading an image asset into one: must be owned by/associated with the experience's creator, or made in the experience.
- Drawing: DrawCircle, DrawLine, DrawRectangle, DrawImage, DrawImageTransformed, DrawImageProjected/SampleImageProjected (projection source: EditableMesh or WrapTextureTransfer), Read/WritePixelsBuffer.
- EditableMesh: 60,000 vertices / 20,000 triangles; fixed-size uses less memory.

**MeshPart, SurfaceAppearance, Bone**
- A MeshPart's mesh can't be set at runtime; use `MeshPart:ApplyMesh(otherMeshPart)` or `AssetService:CreateMeshPartAsync`. Texture can change at runtime. `DoubleSided` suggested for hair/cloth cards.
- SurfaceAppearance `Color` is a script-settable tint over the ColorMap; most other SurfaceAppearance properties can't be changed by scripts.
- `Bone.Transform` is writable like `Motor6D.Transform`; bones are not replicated.

**Bodies, clothing, makeup**
- R15 body: 15 `_Geo` meshes, standard attachment names, an `_OuterCage` per part; cage vertices/UVs must not be changed. Marketplace budgets: dynamic head 4,000 tris, torso parts 1,750, each limb 1,248, body total 10,742; textures ≤2048.
- Layered clothing on any model: target meshes need a WrapTarget, items a WrapLayer, and the target's outer cage must share UV maps with the item's cages. R15 + Humanoid gets the weld automatically; otherwise add a Weld.
- `Humanoid:ApplyDescription` can target any Humanoid, NPCs included (but it also sets body parts; avoid on custom bodies — memory, unproven).
- Makeup (avatar) is R15 + MeshPart heads only; a player's head is read via `WrapTextureTransfer:PrepareProjectionMeshDataAsync` then `DrawImageProjected`. Makeup is a Decal with a WrapTextureTransfer; in-game creation texture limit 4K, Marketplace upload 1K; eyebrows/eyelashes are layered accessories ≤4k tris.

**Loading Roblox items**
- `InsertService:LoadAsset`: assets owned by the game creator, shared, or Roblox-owned; shirts, pants and avatar accessories are `OpenUse` and load from any game.
- `AssetService:LoadAssetAsync` with "Allow Loading Third Party Assets" also loads free public Creator Store assets, sandboxed without script capabilities.
- 2023 "Experiences using Marketplace Items" rule for unaffiliated avatar items (purchase prompt on equip, no off-sale items) was announced then paused; check current Community Standards before using other creators' items.

## Gotchas
- Plan a fallback for every EditableImage feature: device budget can return `nil` at any time.
- To change a part's shape in game, pre-model the steps and swap them with `ApplyMesh`; recolour with `SurfaceAppearance.Color`.
- Build custom bodies by reshaping Roblox's body cage template if they should ever wear Roblox layered clothing.

## Added 2026-12-23: EditableMesh, letting go of memory, native code (create.roblox.com)
- EditableMesh sits behind the same "Allow Mesh / Image APIs" switch and client memory budget as EditableImage. Limit 60,000 vertices, 20,000 triangles. A mesh made from nothing needs no asset permission; `BatchSetValues` moves many points at once.
- An editable that no longer changes can become plain content with `AssetService:CreateDataModelContentAsync`, then be destroyed to free its budget. Tested in Studio for a mesh and a picture; not tried in a published game.
- `MeshPart:ApplyMesh` copies TextureContent too, so set the texture again after a swap.
- `--!native` on clients: Android only (page updated 2026-12-18).
