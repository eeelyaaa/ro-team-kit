# Engine checks: asset ids, animation replication, 3D import, unreliable remotes, weak tables
Checked: 2026-11-11 (re-check by about 2027-02-11)
Sources:
- https://create.roblox.com/docs/reference/engine/classes/ContentProvider
- https://create.roblox.com/docs/reference/engine/enums/AssetFetchStatus
- https://create.roblox.com/docs/projects/assets/privacy
- https://create.roblox.com/docs/reference/engine/classes/Animator.md
- https://create.roblox.com/docs/projects/performance-optimization/computation
- https://create.roblox.com/docs/reference/engine/classes/Motor6D
- https://create.roblox.com/docs/art/modeling/3d-importer
- https://create.roblox.com/docs/art/modeling/specifications
- https://create.roblox.com/docs/scripting/events/remote
- https://create.roblox.com/docs/luau/metatables

Limits of this check: pages were read through a summarizing fetch tool and a search tool, not line by line. Nothing here was run in Studio in this pass.

## Key facts

**Asset ids and preloading**
- `ContentProvider:PreloadAsync(contentIdList, callbackFunction)` yields. The list can hold Instances (a Sound or Decal with its content set) as well as id strings. The callback runs as each asset resolves and receives the content id and an `Enum.AssetFetchStatus`: Success, Failure, None, Loading or TimedOut.
- The performance guide warns against preloading large parts of the place. Preload the specific instances being checked.
- A restricted asset loads only for creators and games that were granted permission. Without it the asset does not load in Studio and the Output window shows an error. A game is granted access on the asset's Permissions page, under Experiences; the grant can't be taken back.
- The Asset Privacy setting does not govern audio, video, models, MeshParts, animations or packages. Those types have their own defaults.

**Animation replication**
- An Animator inside a player's character: animations started on that player's client replicate to the server and to other clients.
- Any other Animator (an NPC, a prop): its animations must be loaded and started on the server to replicate.
- The Animator must be created on the server. Tracks loaded on an Animator created locally do not replicate.
- For procedural animation, the performance guide says not to update a joint's `C0` and `C1` and to update `Motor6D.Transform` instead. The Animator page's example sets `Transform` in `RunService.PreSimulation` and skips the frame when `Animator.EvaluationThrottled` is true.
- `Motor6D` is being replaced by `AnimationConstraint` for avatar rigs and is not used by default for player characters when `AvatarJointUpgrade` is on.

**3D import**
- Importer settings and defaults: Merge Meshes (off), Scale Unit (studs), Set Pivot to Scene Origin (on), Import Only As Model (on), Anchored (off), Use Imported Pivot (on), World Forward (Front), World Up (Top).
- Mesh files: .fbx, .obj, .gltf and .glb. The importer also takes images, audio and video.
- A single mesh can't have more than 20,000 triangles. Avatar items have their own budgets.

**Unreliable remotes**
- An `UnreliableRemoteEvent` message may be dropped, and is not resent, when its payload is larger than 1,000 bytes. Delivery and order are not guaranteed. For order-sensitive data, send a sequence number and ignore anything older than the latest handled.

**Weak tables and Instances**
- Garbage collection applies to the Luau reference to an Instance, not to the Instance. An Instance that is still in the data model does not keep its Luau reference alive, so the reference can be collected while the Instance exists.
- The docs say not to use a weak table to track whether an Instance still exists. Use `Instance.AncestryChanged` or `CollectionService:GetInstanceRemovedSignal()`.

## What this means for a game
- Never guess an asset id; check it with `PreloadAsync`. A load in Studio does not prove the published game has permission for someone else's restricted asset.
- Meshes built in Blender: keep each under 20,000 triangles. The docs do not cover the Blender to Roblox axis mapping, or that an imported MeshPart's position is the centre of its bounding box. (Tested in Studio.)
- Animations on a player's own character: play them on that player's client and they replicate. Play everything else from the server. Use `Motor6D.Transform` for procedural motion, not `C0`. A camera-pinned first-person viewmodel may need `C0`, because `Transform` can arrive a frame late there. (Tested in Studio.)
- Keep unreliable remote payloads well under 1,000 bytes.

## Gotchas
- The engine class pages for `Animator`, `Motor6D` and `UnreliableRemoteEvent` carry little prose in the rendered view. The `.md` form of a class page and the guides (`scripting/events/remote`, `performance-optimization`) hold the rules.
