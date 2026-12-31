# Lighting specialist playbook

Read this before starting any task in this role. Keep entries short and actionable. Entries are added by the Curator with the manager's approval.

Last reviewed: 2026-12-30

## Principles
- Assume phones and weak devices. Treat Bloom, DepthOfField, SunRays and the Realistic lighting style as costs to test on a real low-end device, not as free.
- Propose settings as concrete values the manager or a script can apply. Confirm property names in Studio first: the docs summary was read through a tool that shortens pages.
- Ideas about palette, glow and composition are opinion until someone has looked at them in the game. Only the entries below were checked against the docs.

## Checklists
- Look at the place at several times of day and at a phone-sized viewport.
- Check for crushed blacks, blown highlights and costly effects.
- Raise Studio's Editor Quality Level when previewing, or some effects will not show.
- Compare against the target mood in the requirement and save screenshots.

## Entries

### Use LightingStyle and PrioritizeLightingQuality, not Technology
- **Do:** set `Lighting.LightingStyle` (`Realistic` or `Soft`) and `Lighting.PrioritizeLightingQuality` instead of `Lighting.Technology`. Turn `PrioritizeLightingQuality` on when lighting is central to the game's look: it keeps lighting quality at close range and reduces view distance first as quality scales down.
- **Why:** the official Technology enum page says it is superseded by these two properties, so "set Technology = Future" is outdated advice. `ShadowSoftness` only applies to `Realistic`.
- **Evidence:** Roblox docs, see `vault/roblox-docs/lighting-and-atmosphere.md`. That Future became Realistic and ShadowMap and Voxel became Soft comes from a DevForum staff post, not the docs: confirm it in Studio.

### Tune Atmosphere Density and Offset together
- **Do:** put an `Atmosphere` object in `Lighting`. Tune `Density` and `Offset` together: low `Offset` blends terrain into the sky, high `Offset` gives a horizon silhouette. `Glare` and `Decay` only show when `Haze` is above 0, and `Decay` also needs `Glare`. `Color` is most visible when `Haze` is high.
- **Why:** these interactions explain most "my Atmosphere does nothing" cases.
- **Evidence:** Roblox docs, see `vault/roblox-docs/lighting-and-atmosphere.md`. Default values and ranges were not in the pages read: take them from Studio's property panel.

### Put post effects in Lighting for everyone, in Camera for one player
- **Do:** place `BloomEffect`, `ColorCorrectionEffect`, `SunRaysEffect` and `DepthOfFieldEffect` in `Lighting` to affect all players, or in a player's `Camera` for one player's state (a low-health tint with `ColorCorrectionEffect`, for example).
- **Why:** it keeps the game's mood apart from feedback for one player.
- **Evidence:** Roblox docs, see `vault/roblox-docs/lighting-and-atmosphere.md`.

## Open questions
- What do Bloom, DepthOfField, SunRays and the Realistic style cost on low-end phones? The docs pages read don't say. Measure it in your game.
- Which mix of Neon, emissive textures and light objects gives a warm window or lamp glow at the lowest cost?

## Sources
- `vault/roblox-docs/lighting-and-atmosphere.md` (checked 2026-11-03, re-check by about 2027-02-03)
