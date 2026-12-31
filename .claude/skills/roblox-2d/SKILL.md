---
name: roblox-2d
description: "Use when planning or building a 2D, 2.5D, pixel-art, top-down or side-scrolling game on Roblox: camera, sprites, 2D physics, particles, many moving objects."
when_to_use: "Also for sprite sheets, Aseprite or GIF import, AnimatedImage, orthographic camera, pixelated textures, locking movement to a plane, games with many characters on screen, and when asking which 2D features can be published."
last_reviewed: 2026-12-29
sources:
  - https://create.roblox.com/docs/physics/2d-physics
  - https://create.roblox.com/docs/ui/animated-images
  - https://create.roblox.com/docs/ui/2D-particle-emitters
  - https://create.roblox.com/docs/reference/engine/classes/Camera
  - https://create.roblox.com/docs/performance-optimization/improve
  - https://devforum.roblox.com/t/5022211
---

# Roblox 2D

Facts, limits and sources: `vault/roblox-docs/2d-games.md`. Lines marked **(untested)** are reasoning, not yet tried in a game.

## First: can it be published?

On 2026-12-29 the **orthographic camera** and **AnimatedImage/AnimationPlayer** are Studio betas that published games can't use. Roblox expects release in early 2027. Before a 2D build starts, re-check the status table in the digest and tell the manager what is still beta. Never let a release depend on a beta.

Released and usable now: `ParticleEmitter2D`, `ResampleMode = Pixelated` (UI, `Decal`, `Texture`, `SurfaceAppearance`), `PlaneConstraint`, `Path2D`.

## Pick the approach

| Approach | Use for |
|---|---|
| **3D engine made to look flat** (default; what Roblox's own demo recommends) | Nearly everything: collisions, lighting, networking come free |
| **2.5D**: sprites in a 3D world, perspective camera at a fixed angle | RPG or story look with light and depth |
| **All UI** (`ScreenGui` only) | Card, puzzle, menu-driven and auto-battle games. For action you must write collision, tile maps and draw order yourself |

## Camera: keep it behind one module

Works published today and switches to the real thing with one flag.

```lua
-- client
local RunService = game:GetService("RunService")
local USE_ORTHO = false -- true once the orthographic camera is released
local VIEW_HEIGHT = 40 -- studs visible top to bottom
local FALLBACK_FOV = 10

local function start(getTarget: () -> Vector3)
	local camera = workspace.CurrentCamera
	camera.CameraType = Enum.CameraType.Scriptable
	local distance = 200
	if USE_ORTHO then
		camera.ProjectionType = Enum.ProjectionType.Orthographic
		camera.OrthographicSize = VIEW_HEIGHT
	else
		camera.FieldOfView = FALLBACK_FOV
		distance = VIEW_HEIGHT / 2 / math.tan(math.rad(FALLBACK_FOV / 2))
	end
	RunService.RenderStepped:Connect(function()
		local target = getTarget()
		-- top-down; for a side view offset along Z and use Vector3.yAxis as up
		camera.CFrame = CFrame.lookAt(target + Vector3.yAxis * distance, target, -Vector3.zAxis)
	end)
end

return { start = start }
```

- **(untested)** Art lying on one plane facing the camera shows no perspective distortion, so FOV 10 is enough for a flat game. Don't use FOV 1: z-fighting, and culling on weak phones.
- Orthographic: zoom with `OrthographicSize`, never distance. `Vertical` for arenas, `Horizontal` for side-scrollers.

## Sprites

- Draw in Aseprite (or generate, then clean up there): tag idle/walk/hit/death. Keep the `.aseprite` files: they import straight into AnimatedImage later. Export a uniform-grid sheet for use today.
- Today: step `ImageRectOffset` on one sheet, from **one** shared loop for all sprites, changing a sprite only when its frame changes **(untested)**.
- `ResampleMode = Pixelated`; upload at original size, never enlarged.
- `BillboardGui` for upright characters, `SurfaceGui` for things that tumble.
- Player avatar: hide the character, let it do the moving and colliding, and put the billboard on `HumanoidRootPart` with the feet on the ground.
- Effects: `ParticleEmitter2D` or a flipbook sheet. Preload; warm `SurfaceAppearance` sprites behind the loading screen.

### Generating sprites with an image model

Optional, if you have an image model (it may cost money: ask first). Common advice, not measured.

- Get one still approved, then pass it as the reference for every other sheet and character.
- Check each sheet's real pixel size, and line up heads and feet between sheets.
- Generated walk cycles often need hand edits.
- Judge every sprite at the size a phone shows it, not in the enlarged preview.

## Physics

Lock bodies with `PlaneConstraint` (plus `AlignOrientation` for loose objects, not avatars). Orientations for side and top-down views are in the digest. Real physics suits a few crates or debris; don't use it for a crowd.

## Many moving objects **(untested)**

1. Each one is a row of data (id, type, x, y), not a Model with a `Humanoid`.
2. One loop moves them all.
3. The server owns spawns, health, drops and rewards. Clients draw and smooth. Send positions in small batches (`roblox-networking`), never one remote per object.
4. Pool every sprite and effect, and cap how many are alive.

Test a grey box at your target count on a real cheap phone before making art: the docs give no sprite limit.

## Devices

Phone: one thumb moves, attacks fire on their own or from one button. Gamepad: stick moves, D-pad and A work the menus. Keep the action clear of thumbs and the top bar.

## Checks

- [ ] Status table re-checked, betas named to the manager
- [ ] Looks the same with every 2D beta switched off in Studio
- [ ] Object cap measured on a real phone
- [ ] Same view height on phone, tablet, desktop, TV
- [ ] Pixels sharp, nothing enlarged before upload
- [ ] Client can't set health, drops or results
