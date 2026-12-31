# Lighting, Atmosphere and post-processing
Checked: 2026-11-03 (re-check by about 2027-02-03)
Sources:
- https://create.roblox.com/docs/environment/lighting
- https://create.roblox.com/docs/environment/post-processing-effects
- https://create.roblox.com/docs/environment/atmosphere
- https://create.roblox.com/docs/reference/engine/enums/Technology.md
- https://create.roblox.com/docs/reference/engine/classes/Lighting
- https://create.roblox.com/docs/reference/engine/classes/BloomEffect
- https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect
- https://create.roblox.com/docs/reference/engine/classes/Atmosphere
- DevForum announcement (Roblox staff, not the Creator docs): https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512

Limits of this check: pages were read through a summarizing fetch tool, so property defaults and numeric ranges were mostly NOT available. Do not treat any number in a playbook as docs-verified until it is read from the Studio property panel or the full class reference.

## Key facts
- **Lighting.Technology is superseded.** The enum page says it has been replaced by two properties:
  - `LightingStyle`: `Realistic` (most advanced lighting and shadows Roblox offers; `ShadowSoftness` only applies here) or `Soft` (flat, retro/classic look with softer lights and shadows).
  - `PrioritizeLightingQuality`: when true, lighting/shader quality is kept at close range and view distance is reduced first as quality scales down; when false, view distance is kept and lighting quality drops first. The docs suggest enabling it if lighting is central to the game's look.
- Old Technology enum values still exist (Legacy 0, Voxel 1, Compatibility 2 (deprecated), ShadowMap 3, Future 4, Unified 5). Future is documented as the most advanced option; Voxel as a 4x4x4 voxel map; ShadowMap as sharper sunlight shadows.
- Migration mapping (DevForum, Roblox staff; full launch stated as 2025-07-23): Future = Realistic + PrioritizeLightingQuality on; ShadowMap = Soft + Prioritize on; Voxel = Soft + Prioritize off. Treat as secondary-source until confirmed in Studio.
- Lighting properties, grouped as the Lighting doc page groups them:
  - Color: `Ambient` (whole game), `OutdoorAmbient` (outdoors only), `ColorShift_Top` (tint on surfaces facing sun/moon), `ColorShift_Bottom` (tint on surfaces facing away).
  - Intensity: `Brightness`, `ExposureCompensation`.
  - Shadows: `GlobalShadows`, `ShadowSoftness`.
  - Environment: `ClockTime` / `TimeOfDay` (same value in two formats, do not advance by themselves; script it), `GeographicLatitude`, `EnvironmentDiffuseScale`, `EnvironmentSpecularScale`.
- **Post-processing effects** live in `Lighting` (affect all players) or in the player's `Camera` (affect one player). Effects: `BloomEffect` (bright areas glow; properties Intensity, Size, Threshold), `ColorCorrectionEffect` (Brightness, Contrast, Saturation, TintColor; also used for feedback tints such as low health), `SunRaysEffect` (rays follow ClockTime), `DepthOfFieldEffect` (blur out-of-focus areas or focus on one item).
- **Atmosphere** is an object inside `Lighting`. Properties: `Density` (amount of particles, hides distant terrain and skybox), `Offset` (low values blend terrain into the sky, high values give a horizon silhouette; tune together with Density), `Color` (tint, most visible when Haze is high), `Haze` (haziness near the horizon and distance), `Glare` (glow around the sun, only shows when Haze > 0), `Decay` (hue shift away from the sun, needs Glare and Haze > 0).

## Gotchas
- Some effects may not show at low Studio Editor Quality Level; raise it in Studio Settings > Rendering when previewing.
- Lighting docs say nothing about phones. Mobile cost of Bloom, DepthOfField, SunRays and Realistic style is NOT documented in the pages read. Any mobile-performance advice needs a test in your own game on a real low-end device.
- Docs do not mention emissive materials (Neon), PointLight/SurfaceLight glow or window-glow techniques on the pages read. Those claims are not verified by docs.
- Docs describe what each property does, not what looks good. Palette, prop density and composition claims are design opinion, not docs-verifiable.
- Old guidance that says "set Lighting.Technology = Future" is outdated; prefer LightingStyle plus PrioritizeLightingQuality, and confirm in Studio that the property exists in your Studio version.

## Example patterns
- Warm dusk look: lower ClockTime toward sunset, warm OutdoorAmbient, subtle Bloom, Atmosphere with moderate Haze and a tinted Color. (Property usage is docs-grounded; the specific values are untested and must be tuned in Studio.)
- Mood or feedback tint: ColorCorrectionEffect in the player's Camera for per-player states, in Lighting for global mood.
