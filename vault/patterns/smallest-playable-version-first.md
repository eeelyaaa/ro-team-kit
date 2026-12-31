---
type: pattern
name: Build the smallest playable version first
genres: []
topics: [prototyping, playtesting]
roles: [producer, game-designer]
status: candidate
evidence_level: docs
updated: 2026-12-30
---

# Build the smallest playable version first

## What it is
Before the whole game, build one action and one loop with plain grey parts. Let someone play it, watch without helping, and only then decide what comes next.

## Why it works
A plan is a guess until somebody plays it, and changes are cheapest before there is art.

## How to apply
1. game-designer: write the one thing the test must answer, such as "is dodging fun for five minutes?"
2. scripter and builder: make only that. No shop, no saving, no custom art.
3. Manager: have a friend play. Say nothing, and note where they stop or look lost.
4. Decide: grow it, change it, or drop it. Write the choice in the game's `team/decisions.md`.

## Example
A delivery game starts as one grey van, one box and one door. If carrying the box is dull, a garage full of vans won't save it.

## Watch out for
- A test that gets decorated before anyone plays it.
- Friends are polite. Watch what they do, not what they say.

## Evidence
- Docs: `vault/roblox-docs/game-design-official.md` (Prototyping).

## Counter-examples
None recorded yet.

## History
- 2026-12-30: Shipped with the kit as a starter.
