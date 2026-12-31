# 2D games on Roblox: camera, sprites, particles, physics, what can be published
Checked: 2026-12-29 (betas move fast: re-check the status table before any 2D build starts)
Sources:
- https://create.roblox.com/docs/physics/2d-physics , https://create.roblox.com/docs/ui/animated-images , https://create.roblox.com/docs/ui/2D-particle-emitters
- https://create.roblox.com/docs/reference/engine/classes/Camera , https://create.roblox.com/docs/performance-optimization/improve
- Roblox staff posts: https://devforum.roblox.com/t/5022211 (2D overview, Dec 7-10), /t/4966772 (orthographic camera, Oct 30), /t/5012654 (AnimatedImage, Dec 2), /t/4996850 (2D particles, released Dec 9), /t/5003488 (pixelated 3D textures, Nov 24), /t/4984934 (2027 Incubator)
- Roblox Creators video "How to make a 2.5D game on Roblox" (youtube FsLTH64iWPw), read from captions
- Studio MCP `get_best_practices`

## Status: what a published game can use

| Tool | What it does | Status on 2026-12-29 |
|---|---|---|
| Orthographic camera (`Camera.ProjectionType`) | True flat view, no perspective | **Studio beta. Can't be published** |
| `AnimatedImage` + `AnimationPlayer` | Import Aseprite, GIF, sprite sheets; play named clips on an `ImageLabel` | **Studio beta. Can't be published** |
| `UIBlur` | Blur behind UI | **Studio beta** |
| `ParticleEmitter2D` | Particles on any UI object | Released Dec 9 (staff post). The guide page and the 2D overview's FAQ still say beta: the release post is newer |
| `ResampleMode = Pixelated` | Sharp pixel art on `ImageLabel`/`ImageButton`, and since Nov 24 on `Decal`, `Texture`, `SurfaceAppearance` | Released |
| 2D physics (`PlaneConstraint` + `AlignOrientation`) | Locks 3D bodies to a plane | Released (ordinary constraints) |
| `Path2D`, `UIShadow`, rotated clipping, `UIDragDetector` | UI drawing | Released |
| Tilemap tool | - | Doesn't exist. Staff: "exploring" |

Roblox expects all of them to be released in **early 2027** (staff post, no date). It is a forecast, not a promise.

## Key facts

**No separate 2D engine.** 2D is the normal engine made to look flat. The Roblox employee who built the official demo first tried a game drawn entirely in UI, with his own tile maps, draw order and collision, and dropped it because of the cost of maintaining an engine. His advice: use the 3D engine and put the effort into making it look 2D.

**Orthographic camera**
- Client only: `ProjectionType = Orthographic`. Zoom with `OrthographicSize` (studs, default 35); moving the camera closer or farther changes nothing.
- `OrthographicMode`: `Vertical` (default, characters the same size on every device), `Horizontal` (side-scrollers: everyone sees equally far ahead), `Diagonal`, `MaxAxis` (caps how much of the map anyone sees).
- `ScreenPointToRay` and `Mouse.Hit` adjust on their own.
- Known issues: sun shadows wrong, reflections off, `ViewportFrame` stays perspective, no VR, and the near plane slices anything too close (move the camera back). Reported by users: lights missing in Realistic lighting style (Soft works), distance-based quality still drops, depth of field broken, `SurfaceGui` hidden at some angles when the camera is close.
- The old trick, `FieldOfView` 1 from very far away, causes z-fighting and can cull content on weak devices.

**Sprites**
- Beta route: `.aseprite`/`.ase` (tags become clips, timing kept), `.gif` (one clip), sprite sheet (uniform grid only), or image series. `AnimationPlayer` under an `ImageLabel`; `SetParameter("Clip", "Walk")` switches; `Ended` fires only when `Loop` is false.
- Beta limits: a clip is consecutive frames with even timing (Aseprite keeps its own); playback isn't synced between clients; `PreloadAsync` doesn't load the clips yet. One user reports flicker with more than 3 on screen in a `ScrollingFrame` (Dec 25, no staff answer). Roblox says sprite performance is still being improved.
- Publishable route: one sheet per character on an `ImageLabel`, stepped with `ImageRectOffset` / `ImageRectSize`.

**Where the sprite is drawn** (docs)
| On | For | Watch out |
|---|---|---|
| `BillboardGui` | Upright characters and pickups; sharpest | Doesn't rotate with its part |
| `SurfaceGui` on a part | Things that spin and tumble | Softer than a billboard |
| `ScreenGui`, moved by script | Full control over layers | Your code binds each image to its body every frame |
| `SurfaceAppearance` on a flat mesh | Sprites lit by the world, with cast shadows | Can't be preloaded: first showing flashes white or blurry unless warmed behind the loading screen |

`AlwaysOnTop` keeps exact colours but draws over everything in the 3D world.

**Pixel art textures**: upload at original size (32 x 32 stays 32 x 32; sizes that aren't powers of two are fine). Pixelated textures are stored uncompressed and stay fully loaded, yet a 32 x 32 original still uses at least 30 times less memory than the same tile blown up to 512 x 512. Doesn't work on `MeshPart.TextureID`, terrain or `MaterialVariant`. Far away they blend like other textures.

**2D physics**
- One `PlaneNormal` attachment on an anchored part serves the whole scene. Side view: orientation `0, -90, 0`, `AlignOrientation.PrimaryAxis` `0, 0, 1`. Top-down: `0, 0, 90` and `0, 1, 0`, with the plane at the height of the bodies' centres.
- Objects need `PlaneConstraint` + `AlignOrientation` (`PrimaryAxisParallel`, `RigidityEnabled`). Avatars need only the `PlaneConstraint`, added in `CharacterAdded` on the server.

**Many moving characters** (performance guide): `Humanoid` is costly, so avoid it where it isn't needed; pool them instead of destroying and recreating them; decals, textures and particles don't batch well. The docs give **no number** for sprites on screen.

## Gotchas
- A place built on a beta looks right in Studio and falls back to the normal camera when published.
- In Team Create, everyone needs the beta switched on.
- AnimatedImage uploads go through moderation, like any image.

## Example patterns
- See the `roblox-2d` skill.
