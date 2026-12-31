---
type: pattern
name: Look for flickering surfaces after every build
genres: []
topics: [world, environment]
roles: [builder]
status: candidate
evidence_level: own-dev
updated: 2026-12-30
---

# Look for flickering surfaces after every build

## What it is
Two flat surfaces in the same place, or nearly, flicker as the camera moves ("z-fighting"). A short script finds them all after each build.

## Why it works
The flicker often shows only from some angles or distances, so looking around misses it.

## How to apply
1. Move the Baseplate at least 0.2 studs below your floors, or remove it.
2. Script: sort the parts by their lowest X, and compare each only with the ones that overlap it.
3. Report faces that point the same way, overlap, and are within 0.02 studs of each other.
4. Include undersides, invisible parts and signs on walls.
5. Run it again after moving anything.

## Example
A path lies on grass at the same height. Raise the path by 0.2 studs and the flicker is gone.

## Watch out for
- Rotated parts need their corners compared in world space, or a look by eye.

## Evidence
- Tested in Studio while making one game. Not tested in yours.

## Counter-examples
None recorded yet.

## History
- 2026-12-30: Shipped with the kit as a starter.
