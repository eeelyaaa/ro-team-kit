# Paid random items: odds disclosure and who may buy
Checked: 2026-11-25 (trading section added; the rest last read 2026-11-11; re-check by about 2027-02-25, and before any game ships a wheel, crate, egg or spin that can be bought)
Sources:
- https://create.roblox.com/docs/production/monetization/paid-random-items (Paid random items policy guidelines)
- Not read in full, forum announcement: https://devforum.roblox.com/t/clarifying-requirements-for-paid-random-items/4654622

## Key facts
- **What counts:** a virtual item with a random outcome bought with Robux, directly or indirectly. Indirectly includes in-game currency, keys, re-roll tokens and spin tickets that can be bought with Robux. The page lists capsule, enhancement, combination and probability-modifier items.
- **What must be shown:** every possible outcome and its actual numerical odds, before the purchase.
- **Format:** percentages that total exactly 100%. If rounding is needed, add a line saying the shown values are rounded and may not total 100%.
- **Where:** next to the item, or in a pop-up when there are too many outcomes. The pop-up's button needs a word such as "Info" or "Details"; a bare (i) symbol is not enough.
- **Odds that change:** if a player can win an outcome only once, the odds shown for the remaining outcomes must be updated for that player.
- **Luck boosts and other modifiers:** the effect must be explained in numbers before purchase, and the displayed odds must update while the modifier is active.
- **Who may buy:** call `PolicyService:GetPolicyInfoForPlayerAsync()`. When `ArePaidRandomItemsRestricted` is true the player must not be able to use a paid random item generator. Offer another route: an earnable free path, a fixed order, a direct purchase of the item, or hide it.
- **Trading:** `IsPaidItemTradingAllowed`. A player for whom it is false must not trade the results of paid random items or other paid items.
- **Exempt:** random rewards earned by play with no Robux or Robux-bought currency involved (a chest found in the world).

## Gotchas
- A server-wide luck boost sold next to a wheel is a probability modifier. Its effect needs numbers, and the wheel's shown odds must change while it runs.
- The forum announcement is reported to add that every outcome must give some benefit (no outcome where the payment is simply lost). That line is not on the docs page read on 2026-11-11. Read the announcement before relying on it either way.
- `PolicyService` calls can fail. Wrap them in `pcall` and treat a failure as restricted.
- The page shows no update date. Policy pages change without notice.

## Example patterns
- Server decides the roll. The odds table lives in one server module; the UI reads the same table to print the list, so the shown odds can't drift from the real ones.
- The client asks the server for the odds as they stand for this player (after boosts and one-time wins), and shows that list before the buy button is enabled.

## Trading, and items that change hands through play (checked 2026-11-25)
- The docs page does not define "trade" and says nothing about taking, drops or gifting. They don't say whether taking a paid random item through play counts as trading: take the strict reading, and let no paid item change hands for a player with `IsPaidItemTradingAllowed` false.
- A DevForum announcement (https://devforum.roblox.com/t/clarifying-requirements-for-paid-random-items/4654622, 2026-05-26, no staff badge shown) says the flag restricts trading of all paid items, every outcome must give the buyer something, and regulated markets include Australia, Belgium, Netherlands, United Kingdom and Brazil (the list can change).
