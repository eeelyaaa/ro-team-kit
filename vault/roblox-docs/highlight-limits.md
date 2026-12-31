# Highlight: limits and cost (checked 2026-12-01)

Sources: Roblox Creator Docs "Highlighting objects" (create.roblox.com/docs/effects/highlighting) and the Developer Forum announcement
"Lights, Camera, More Highlights!" (raised the cap); older forum threads give the previous limit. The class reference page
(create.roblox.com/docs/reference/engine/classes/Highlight) lists only the properties and says nothing about limits.

- **Limit now: 255** Highlight instances per client/DataModel (the old limit was about 31, from OpenGL ES 2.0 support; third-party guides
  still quote it). A **disabled Highlight still holds one of the slots**, so count disabled ones too.
- **Cost:** the docs say the first Highlight on screen carries most of the cost (up to about 1 ms of GPU time on mobile); further ones
  add little. Forum reports of a per-highlight draw cost at high counts are not in the docs, and mobile cost rises with screen coverage.
  Treat any budget as a mobile question to measure on a phone, not in Studio.
- **DepthMode:** `AlwaysOnTop` shows the highlight through anything; `Occluded` hides it behind other geometry (walls).
- **Properties used for a plain outline:** FillTransparency 1, OutlineColor, OutlineTransparency 0, Adornee (a Model highlights all its parts).
- **ViewportFrame:** Highlights do not render inside a ViewportFrame (common advice; not stated in the docs page read:
  UNVERIFIED in docs, confirm on screen).
- Pattern: one client module that owns every outline and keeps a budget (for example 20 at once).
