---
type: pattern
name: Show the real odds before a paid random item
genres: []
topics: [monetization, shop]
roles: [game-designer, scripter, gui-designer]
status: candidate
evidence_level: docs
updated: 2026-12-30
---

# Show the real odds before a paid random item

## What it is
If players can pay Robux for something random, directly or through a currency they can buy, Roblox requires every possible result and its chance to be shown before they pay.

## Why it works
It is a rule, and breaking it can get a game moderated. It is also honest.

## How to apply
1. game-designer: write the table of results. It adds up to exactly 100%.
2. scripter: keep one table on the server. The roll and the screen both use it, so they can't disagree.
3. gui-designer: show the list next to the item, or behind a button with the word "Info" or "Details".
4. scripter: hide the item until `PolicyService:GetPolicyInfoForPlayerAsync()` says the player may use paid random items. If the call fails, keep it hidden.
5. live-ops: read the official page again before release.

## Example
A mystery box lists Common 70%, Rare 25%, Epic 5% under its picture, above the button that shows the price.

## Watch out for
- Luck boosts change the odds, so the list has to change too.
- A box bought with gems counts if the gems can be bought with Robux.

## Evidence
- Docs: `vault/roblox-docs/paid-random-items-policy.md`.

## Counter-examples
None recorded yet.

## History
- 2026-12-30: Shipped with the kit as a starter.
