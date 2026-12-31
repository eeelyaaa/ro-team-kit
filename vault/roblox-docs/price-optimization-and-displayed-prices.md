# Robux prices shown in the game: price optimization and dynamically scripted prices
Checked: 2026-12-04 (re-check by about 2027-03-04, and before a game hard-codes or changes how it shows a Robux price)
Sources:
- https://create.roblox.com/docs/production/monetization/price-optimization (Price optimization)
- Not read this pass: the `MarketplaceService:GetProductInfo` and `GetDeveloperProductsAsync` reference pages. Read them before building.

## Key facts
- Developer products and passes can have their prices optimized (Managed Pricing, price tests). Subscriptions cannot. The page describes Managed Pricing as keeping prices "optimized across products and regions", and price tests show different subsets of players different prices for the same product.
- **A hard-coded price is outside all of this.** The page says price optimization cannot read or change prices hard-coded into the game (a `local price = 500` in UI code). To take part, the game must show "dynamically scripted" prices.
- Dynamically scripted prices are read through `MarketplaceService`: `GetProductInfo(id, Enum.InfoType.Product)` for a developer product, `Enum.InfoType.GamePass` for a pass (with no InfoType it fetches an asset), or `GetDeveloperProductsAsync()`. The page's example reads `PriceInRobux` in a client script.
- A "dynamic price check" tool in the Creator Hub finds hard-coded prices; its "Location pinned" mode shows a region-specific price for a fake location.
- A useful price test needs a lot of volume (the page names about 60,000 transactions in the previous 30 days). Products in an active test can't have their price changed.

## Gotchas
- The page does not say whether a price read on the server equals the price a given player will be charged. A server read may not be the player's regional or test price; this page neither confirms nor rules that out. Until it is, read the price on the client for display; the server still grants by product id, never by a price the client sends.
- A config table holding the Robux number is a hard-coded price by this page's definition, and drifts from the dashboard when the price changes there.
- A small game will not reach the volume a price test needs; the point of scripted prices there is correctness when prices change, not optimization.

## Example patterns
- Read the price from Roblox on the client, put it on the button, and grant on the server by product id.
