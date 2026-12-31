# Monetization: Marketplace Fee, DevEx, passes and developer products
Checked: 2026-11-10 (re-check by about 2027-02-10; DevEx rates have changed twice since 2025, so re-check before any money decision)
Sources:
- https://create.roblox.com/docs/get-started/monetization (70% and Marketplace Fee)
- https://create.roblox.com/docs/monetize-experiences
- https://create.roblox.com/docs/production/monetization
- https://create.roblox.com/docs/production/monetization/passes
- https://create.roblox.com/docs/production/monetization/developer-products
- https://create.roblox.com/docs/production/monetization/developer-exchange
- https://create.roblox.com/docs/marketplace/marketplace-fees-and-commissions
- https://create.roblox.com/docs/reference/engine/classes/MarketplaceService
- https://create.roblox.com/docs/reference/engine/classes/PolicyService
- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/production/analytics/monetization
- https://create.roblox.com/docs/discovery
- https://create.roblox.com/docs/discovery-faq
- DevForum announcement (Roblox staff, not the Creator docs): https://devforum.roblox.com/t/introducing-the-us-18-devex-rate-earn-42-more-on-spend-from-18-us-players/4607091

Limits of this check: pages were read through a summarizing fetch tool, not line by line. The 70%, 30% and DevEx figures were read twice (normal page and `.md` variant) and agreed. The Roblox Help Center DevEx page returned HTTP 403 and was NOT read. The DevEx tax and Tipalti page was not read. Pages show no last-updated date.

## Key facts
- **Passes** charge a one-time Robux fee for special privileges. **Developer products** are items or abilities a user can buy more than once, such as currency, ammo or potions. The passes page sends repeat purchases to developer products, and the products page sends buy-once items to passes.
- **Revenue share on passes and products:** creator 70%, Marketplace Fee 30%, per the Get Started monetization page. The passes page and the developer products page give no percentage themselves. The 70% is paid in Robux; real money needs DevEx.
- **Other splits, so 30% is not universal:**
  - Avatar items sold in a game: creator 30%, game owner 40%, Roblox 30%.
  - Avatar items sold on the Marketplace: creator share starts at 30% and rises with price up to 70%.
  - Creator Store models and plugins: only taxes and payment processing are deducted.
- **DevEx rates (USD per Earned Robux):**
  - Standard $0.0038 ($114 per 30,000).
  - Legacy $0.0035 ($105 per 30,000) for balances earned before 2025-09-05 10am PT. Legacy balances must be cashed out before current-rate balances.
  - US 18+ $0.0054 for certain Earned Robux from eligible purchases by US players verified as 18 or older.
  - The rate is stated to be subject to change.
- **DevEx requirements:** at least 13 years old, 30,000 Earned Robux minimum, verified email, DevEx portal account, W-9 or W-8 on file, ongoing Terms and Community Standards compliance. One completed request per calendar month.
- **Granting a pass:** the developer assigns the privileges, in a server script. Check `MarketplaceService:UserOwnsGamePassAsync` on `Players.PlayerAdded`, and use `PromptGamePassPurchaseFinished` after an in-game prompt. Passes need no `ProcessReceipt`.
- **Granting a developer product:** handle it on the server with `MarketplaceService.ProcessReceipt`, which only one server script can set. Do not rely on the purchase-finished event. Return `PurchaseGranted` only after the grant succeeds, and `NotProcessedYet` when the player is absent or saving fails, so the receipt is delivered again.
- **Duplicate grants:** the reference sample records each grant in a DataStore keyed by `PurchaseId` through `UpdateAsync`. If a record already exists, it returns success without granting again.
- **Official numbers to use instead of third-party estimates:** the Creator Dashboard Monetization overview shows revenue split by developer products, passes and commissions, plus payer conversion, ARPPU and ARPDAU. Retention shows D1, D7 and D30. Engagement shows average session time. Benchmark scorecards need 100+ DAU.
- **Recommendation signals (Discovery page):** the top group is play through rate, first play bounce rate, play days per user and playtime per user. Others include intentional co-play days, qualified play sessions, spend days and Robux spent per user. Weights are not published. Playtime caps at 60 minutes per user, per game, per day. Only users who joined organically from Recommended for You count in the ranking stage. Updates and gameplay changes influence these signals. Genre is not an explicit ranking factor.

## Gotchas
- **The docs conflict on cross-game pass sales.** The Monetize page still describes a 10% affiliate fee (60% to the pass creator) for passes made by other creators, but the passes page says cross-game pass sales are disabled from 2026-05-30. Treat the affiliate split as out of date until confirmed.
- **`BindReceiptHandler` also exists.** The MarketplaceService reference documents it next to `ProcessReceipt`, with `Enum.ReceiptDecision` return values and optional product-ID filters. The reference does not explain how the two interact and does not mark `ProcessReceipt` as deprecated. The developer products guide still teaches `ProcessReceipt`. Confirm in Studio before choosing.
- **The `PurchaseId` sample is not a full guarantee.** It states it does not completely mitigate cross-server data failures. Its handlers must not yield, because they run inside `UpdateAsync`.
- **Cash-out order between the three rates is not fully clear.** The docs say legacy balances go first. The DevForum post says eligible US 18+ earnings cash out first at the higher rate. The order between those two is not resolved here.
- **US 18+ eligibility has game conditions** per the DevForum post (for example avatar settings "R15 Only" or qualifying custom avatars), and may change. The docs page does not list which games qualify.
- **Paid random items:** `PolicyService:GetPolicyInfoForPlayerAsync` returns `ArePaidRandomItemsRestricted`. The class page read lists no field for trading paid items, so trading policy is NOT verified here. Update 2026-11-11: the paid random items policy page was read; odds disclosure, `ArePaidRandomItemsRestricted` and `IsPaidItemTradingAllowed` are in `vault/roblox-docs/paid-random-items-policy.md`.
- Roblox does not record per-user pass purchase history. Track that in your own data if you need it.
- Promoted passes that are on sale must be priced above 49 and below 801 Robux.

## Not covered by the docs read
- Nothing says products earn more than passes, or how many of either a game should sell.
- No session-length target, event cadence, or link between title tags and ranking is documented.
- Actual revenue, conversion or pricing of other games is not public in the docs.

## Example patterns
- Buy-once permanent perk: pass, checked on join on the server. Repeatable currency or potion: developer product, granted in the server receipt handler and recorded by `PurchaseId`.
- Estimating payout: Robux spent x 0.70 for passes and products, then x the DevEx rate that applies. Old examples that say $105 per 30,000 use the legacy rate.
