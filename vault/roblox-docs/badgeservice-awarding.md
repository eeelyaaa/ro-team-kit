# BadgeService: awarding and checking badges from scripts
Checked: 2026-11-18 (re-check by about 2027-02-18)
Sources:
- https://create.roblox.com/docs/reference/engine/classes/BadgeService (rendered page lists signatures only)
- https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/BadgeService.yaml (the same page's source, with the descriptions and limits)
- https://create.roblox.com/docs/production/publishing/badges
- Creating badges and their images: `badge-product-group-images.md`

## Methods to use (all yield; call from server scripts, inside `pcall`)
| Method | Returns | Limit (per minute, per server) |
|---|---|---|
| `AwardBadgeAsync(userId, badgeId)` | `true` if the badge was awarded | 50 + 35 x players |
| `UserHasBadgeAsync(userId, badgeId)` | whether the user owns it | 50 + 35 x players |
| `CheckUserBadgesAsync(userId, { ids })` | the ids the user owns, any order; **up to 10 ids** a call | 10 + 5 x players |
| `GetUserBadgesAsync(userId, { ids })` | `{ BadgeId, AwardedDate }` rows; up to 100 ids a call | 10 + 5 x players |
| `GetBadgeInfoAsync(badgeId)` | `Name`, `Description`, `IconImageId`, `IsEnabled`, `AwardCount`, `PastDayAwardCount`, `Rarity` (0 to 1) | not stated |

Deprecated: `AwardBadge` (use `AwardBadgeAsync`), `UserHasBadge` (use `UserHasBadgeAsync`), `IsDisabled`, `IsLegal`.

## Awarding fails when (from the method's description)
- the player is not connected to the experience at that moment;
- the player already owns the badge;
- the call is made from a client script;
- the badge belongs to another experience, or is disabled.

The guide's sample reads `GetBadgeInfoAsync` first and awards only when `IsEnabled` is true, each call in `pcall` with a
`warn` on failure. It does not check ownership first.

## Not in the docs (find out in a published game)
- Whether an award made in a Studio play test reaches the account. Treat Studio awards as not real: don't call
  `AwardBadgeAsync` on your own account from Studio tests, so the first real award (and Roblox's popup) happens in
  the published test.
- Whether `AwardBadgeAsync` returns `false` or throws for an owned badge. Code should treat both as "no new award".

## A safe pattern
One server module with a table of badges and a per-player cache of owned ones. `UserHasBadgeAsync`, then
`AwardBadgeAsync`, each in `pcall`, with a few retries spaced out, never in the middle of time-critical code. A badge
id of 0 means no call.
