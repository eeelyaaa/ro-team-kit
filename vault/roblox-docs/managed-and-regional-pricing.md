# Managed Pricing: regional pricing for passes and developer products
Checked: 2026-12-10 (re-check by about 2027-03-10, and before a game turns regional pricing off, or ships gifting or trading of anything bought with Robux)
Sources:
- https://create.roblox.com/docs/production/monetization/regional-pricing (Regional pricing, part of Managed Pricing)
- https://create.roblox.com/docs/production/monetization/price-optimization (Price optimization; see also `price-optimization-and-displayed-prices.md`)
- https://create.roblox.com/docs/reference/engine/classes/MarketplaceService (`GetUsersPriceLevelsAsync`)

Limits of this check: the pages were read only through web-search summaries on 2026-12-10 (no direct fetch was possible). Figures below agreed across three separate searches. Read the regional pricing page line by line before a game relies on an exact number or menu path.

## Key facts
- **Managed Pricing** in the Creator Hub (game > Monetization > Managed Pricing) groups two things: **regional pricing** and **price optimization** (price tests). Passes and developer products can take part.
- **Regional pricing** lowers an item's price for players in markets with lower purchasing power, using exchange rates and local spending. The creator sets one default (global) price.
- **Bounds:** a regional price is never more than 70% below the default (so at least 30% of it) and never above the default.
- **Who gets which price:** Roblox decides a player's "economic location" from signals such as billing and account history and VPN use, not the account's country setting. If it can't tell, the player pays the default price.
- **Opt-in:** per the summaries, new games and newly created items are opted in by default; items can be opted out one by one, and a one-time opt-in flow covers older games. Private servers and subscriptions are regionalized without a setting. Not confirmed line by line.
- **Hard-coded prices block it:** the opt-in flow flags prices written into the game's scripts. Prices shown to players must be read live (`GetProductInfo` with `Enum.InfoType.Product` or `Enum.InfoType.GamePass`, or `GetDeveloperProductsAsync`), on the client, so each player sees their own regional price.
- **Gifting and trading:** players in different markets pay different Robux for the same item, so a gift or a trade can move value bought cheaply in one market to another ("price arbitrage"). `MarketplaceService:GetUsersPriceLevelsAsync(userIds)` returns each user's price level so a game can check the two players before a gift or a trade.
- **Passes cannot be gifted natively.** A gift of a pass's perk is built in the game: a developer product bought by the giver, with the perk granted to the receiver by the game's own data (keep a pending gift in your own data store if the receiver is offline). Search summaries and DevForum threads, no docs page says so directly.

## Gotchas
- `CurrencySpent` in a receipt is legitimately lower than the default price for a regional buyer (and for Plus discounts, 0 in Studio). A receipt check that expects the list price will misfire.
- Whether a price read on the server equals the price a given player pays is still not stated (open question from `price-optimization-and-displayed-prices.md`). Keep reading display prices on the client; the server grants by product id.
- A gift system without the price-level check lets a player in a low-price market buy gifts for players in a high-price market at a discount. Decide per game: block gifts across price levels, or accept it.
- "Turn it on for everything" is common advice; the docs describe the feature and its default, not its effect on revenue. A game with few players will not see a measurable difference.

## Example patterns
- Show each player their own price, read on the client; check price levels before a gift.
