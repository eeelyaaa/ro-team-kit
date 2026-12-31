---
type: pattern
name: Read Robux prices from Roblox, never type them in
genres: []
topics: [monetization, shop-ui]
roles: [scripter, gui-designer]
status: candidate
evidence_level: docs
updated: 2026-12-30
---

# Read Robux prices from Roblox, never type them in

## What it is
A buy button asks Roblox for the price while the game runs. No script or menu holds the number.

## Why it works
Prices can differ by region or during a price test, and a typed number is wrong the moment the price is changed on the dashboard.

## How to apply
1. scripter: on the client, call `MarketplaceService:GetProductInfo(id, Enum.InfoType.Product)` (or `Enum.InfoType.GamePass`) inside a `pcall`, and read `PriceInRobux`.
2. Keep the answer for the session. Try once more if it fails.
3. gui-designer: show "See price" until it arrives.
4. The server gives the item by its product id after the purchase, and never trusts a price sent by a player's device.

## Example
The "Double coins" card opens with "See price" and shows the real number a moment later.

## Watch out for
- Your game's plan may list prices. Those are for the dashboard, not for the code.

## Evidence
- Docs: `vault/roblox-docs/price-optimization-and-displayed-prices.md`.

## Counter-examples
None recorded yet.

## History
- 2026-12-30: Shipped with the kit as a starter.
