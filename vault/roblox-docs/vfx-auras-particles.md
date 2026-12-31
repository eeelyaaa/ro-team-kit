# VFX for auras and attack effects: ParticleEmitter, Trail, Beam, Highlight, PointLight, cost on phones
Checked: 2026-11-27

Digest, read 2026-11-27. Sources: official Roblox Creator Docs pages named per line. Re-check when older than a few months. Lines marked **UNVERIFIED** come from forum posts, videos or memory and are not docs facts; test them in Studio before relying on them.

## Official (docs-verified 2026-11-27)
Source: create.roblox.com/docs/en-us/effects/particle-emitters
- Rate cap: one emitter makes at most 400 particles per second, 100 on mobile. Keep rate low; get the look from size, lifetime, colour and speed instead.
- Overdraw: particle count costs GPU through overdraw, most where particles overlap; more layers of transparent effects on screen cost more.
- Fill rate: particle size costs GPU, because bigger particles cover more pixels. Small and many is cheaper than few and huge only up to the count limits; keep both low.
- Flipbook textures cost memory; clients switch flipbooks off on low-memory devices (older phones). Flipbook max 30 fps. Do not rely on flipbooks for anything that must be seen.
- Lifetime is capped at 20 s.
- `Emit(n)`: with `Enabled = false`, `Emit` makes a one-off burst. `Enabled = false` stops new particles; living ones finish unless `Clear()`.
- `LockedToPart`: particles stay attached to the emitter's part (an aura that follows a walking character) vs trailing where they were born (dust behind it).
- Shapes: `Shape` Box, Sphere, Cylinder, Disc; `ShapeStyle` Volume (anywhere inside) or Surface (outside only); `ShapeInOut` Inward / Outward / InAndOut. Sphere and Cylinder do not display correctly on an `Attachment` parent: parent those emitters to a BasePart. (Disc: behaviour on an Attachment parent not stated on the page; keep to BasePart parents.)
- `EmissionDirection` picks the part face particles leave from. `ZOffset` moves particles toward or away from the camera in studs without changing their size (layering several emitters). `LightEmission` 0 = normal blend, 1 = additive glow. `Orientation`: FacingCamera (default), FacingCameraWorldUp, VelocityParallel, VelocityPerpendicular. `Acceleration` (gravity-like), `Drag` (seconds to lose half the speed).
- Texture: a transparent-background PNG; a grayscale texture with no alpha wants `LightEmission = 1` to hide the dark part.

Source: create.roblox.com/docs/en-us/effects/trails
- A `Trail` draws between and behind two different Attachments as they move; their distance sets the width; `Lifetime` is seconds per segment; `FaceCamera = true` stops it disappearing edge-on. No performance advice on the page; quality varies by graphics level, so test at Studio's lowest and highest Editor Quality Level.

Source: create.roblox.com/docs/en-us/reference/engine/classes/Highlight
- Reference page lists Adornee, DepthMode, FillTransparency (types only, no remarks). **A cap on how many Highlights render at once (31) is UNVERIFIED here** (remembered from the Highlight guide; the class page does not say). See `highlight-limits.md` for the current limit.

Not fetched for this digest (re-read before use): Beam, PointLight/Light cost, Quality levels / `QualityLevel`.

## Other sources (forum, third-party; UNVERIFIED unless a docs line above agrees)
- Boss attack telegraphs seen in DevForum threads and open-source projects: a ground marker that fills or grows during the wind-up and lands with a ring shockwave (devforum.roblox.com threads "How to make Boss attack hit-indicators so players can predict attacks", "How would I go about making a ring attack for a boss fight?"; a GitHub pull request "boss attack telegraph ring"). One project moved from a floor ring to a body wind-up and kept the ring as an accessibility option because a ring does not show where the attack lands. Technique only.
- Third-party particle guides suggest 150 to 300 particles as a mobile ceiling and shorter lifetimes on mobile. Heuristic, not Roblox guidance; measure on a phone.

## What this means for a game
- Use few emitters, low rates, short lives, `Emit(n)` bursts, `Enabled = false` outside range.
- Emitters on a BasePart can use Sphere and Disc shapes; do not use them on Attachments.
- No texture needed IF an empty `Texture` renders a plain square: **UNVERIFIED, test first**. Otherwise one hard-edged white square PNG can be the single texture for a blocky effect set.
