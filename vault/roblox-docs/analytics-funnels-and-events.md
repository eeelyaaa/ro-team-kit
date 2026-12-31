# Analytics: funnel, custom, economy events (plus invites, referrals, badges)
Checked: 2026-11-13 (re-check by about 2027-02-13)
Sources:
- https://create.roblox.com/docs/production/analytics/funnel-events
- https://create.roblox.com/docs/reference/engine/classes/AnalyticsService
- https://create.roblox.com/docs/production/analytics/custom-fields
- https://create.roblox.com/docs/production/analytics/custom-events
- https://create.roblox.com/docs/production/analytics/event-types (section "Event tracking limitations")
- https://create.roblox.com/docs/production/promotion/invite-prompts
- https://create.roblox.com/docs/production/promotion/referral-system
- https://create.roblox.com/docs/production/publishing/badges

Limits of this check: pages read through a summarizing fetch tool, not line by line. No page gives a date.

## Key facts
- **Two kinds of funnel.**
  - **One-time (onboarding):** `AnalyticsService:LogOnboardingFunnelStepEvent(player, step, stepName, customFields?)`. One per game, no session id. A player's progress persists across sessions and expires after 180 days with no event for that funnel.
  - **Recurring:** `LogFunnelStepEvent(player, funnelName, funnelSessionId, step, stepName, customFields?)`. Use it for things a player does many times (shop checkout, a round, an invite). Session id = `HttpService:GenerateGUID()` per run, or a deterministic key (`<userId>-<itemId>`) for something that spans sessions. Only the 10 most recent session ids per player per funnel are tracked.
- **Step rules:** only the first time a step is logged counts. Repeats still use up the rate limit. **Logging a later step marks every earlier step complete**, so a funnel must be a straight line. A branch (skip vs finish, solo vs group) goes in a custom field or its own funnel, never in a step.
- **Dashboard:** the Funnel page in Creator Hub Analytics shows drop-off per step, by cohort (the date the player entered step 1). Filters and breakdowns (player, device, up to 3 custom fields) apply to **step 1 only**. After renaming or reordering steps, set the date range to after the change; changed steps get a warning.
- **Other event types:** `LogCustomEvent(player, eventName, value=1, customFields?)` unlocks the Explore page (count, unique users, sum, average and so on). `LogEconomyEvent(player, flowType, currencyType, amount, endingBalance, transactionType, itemSku, customFields?)` unlocks the Economy page (sources, sinks, average wallet). `LogProgressionEvent` / `...Start` / `...Complete` / `...Fail` and `LogJourneyEvent` exist (journeys are for paths that branch and rejoin). `GetPlayerSegmentsAsync(player)` returns segments such as first-played date and payer status.
- **Custom fields:** up to 3 per event, keys `Enum.AnalyticsCustomFieldKeys.CustomField01.Name` to `CustomField03.Name` (other keys are ignored). Values are strings. Past 8,000 unique combinations, values group as "Other". Supported on funnel, economy and custom events.
- **Limits** (reset daily; data rolls off 90 days after the last event):
  - Rate limit: 120 + 20 x CCU AnalyticsService calls per minute.
  - Funnels: 10. Steps per funnel: 100. Custom event names: 100 (names are far tighter than field values: one event name plus a field beats many names).
  - Economy: 5 currencies (the event-types page says 10, the class reference 5: plan for 5); past 20 transaction types or 100 item SKUs, values group as "Other".
- **Latency:** events are aggregated daily, so charts can take up to 24 hours to fill. Plan for that before the first check of a new hook. A near-live event view is not confirmed by the pages read.
- **Where events come from:** server only, published games only. Nothing records from the client or from Studio.
- **Invites:** `SocialService:CanSendGameInviteAsync()` (pcall) then `PromptGameInvite(player, ExperienceInviteOptions?)`. Options: `PromptMessage`, `InviteUser` (one friend), `InviteMessageId`, `LaunchData` (up to 200 characters, read by the joiner's server through `Player:GetJoinData().LaunchData`; it can take a few seconds to arrive, so retry).
- **Friend referral rewards:** `Player:GetJoinData().ReferredByPlayerId` holds the inviter's id for every kind of invite (non-zero = referral). The game rewards inviter, invitee or both from server code, and publishes a reward banner in the Creator Hub (one live at a time; it must describe what the game really does). The game must have been live for at least a day. Roblox enforces no abuse checks: the docs advise one reward per invitee (DataStore flag), a cooldown, and an optional cap per inviter (their example: 3).
- **Badges:** 5 free per game per 24 hours (GMT), then 100 Robux each. Image 512 x 512, cropped to a circle. Award with `BadgeService:AwardBadgeAsync` from a server Script (pcall, check `GetBadgeInfoAsync().IsEnabled`). Check ownership with `UserHasBadgeAsync`, or `GetUserBadgesAsync` for several.

## Gotchas
- The docs' own anti-exploit example checks only the upper bound and leaves out `stepName`. Validate client-reported steps fully: an integer, 1 to max, and only steps the client is allowed to report.
- A rename or reorder breaks comparisons with earlier days. Freeze step names at launch. If the shape has to change, start a new funnel name (`Round_v2`).
- Because a later step completes the earlier ones, a step logged in the wrong place quietly fills the funnel. Log each step in one place in the code.
- Studio shows nothing, so a hook can only be confirmed in the dashboard after a publish (up to 24 hours later). Add a debug print path for Studio.
- Badges and economy limits "group as Other" silently. Keep SKUs, transaction types and field values in fixed lists.

## Example patterns
- First step on `Players.PlayerAdded` ("Joined").
- One session GUID per shop open, carried through every step of that checkout.
- One custom event at `PlayerRemoving` with the phase the player was in. It shows where people quit, which a funnel alone can't.

## Re-check of 2026-11-28 (AnalyticsService.yaml and the event-types page)
- Signatures as documented now: `LogOnboardingFunnelStepEvent(player, step: int, stepName: string?, customFields?)`;
  `LogFunnelStepEvent(player, funnelName, funnelSessionId: string?, step: int = 1, stepName?, customFields?)`;
  `LogEconomyEvent(player, flowType: AnalyticsEconomyFlowType, currencyType, amount: float, endingBalance: float,
  transactionType: string, itemSku: string?, customFields?)` (amount always positive, endingBalance >= 0, pass the
  enum's `.Name` as transactionType); `LogCustomEvent(player, eventName, value: double = 1, customFields?)`;
  `LogProgressionEvent` and its Start/Complete/Fail shortcuts exist but show in no chart yet; `LogJourneyEvent`.
- `AnalyticsEconomyFlowType`: Sink 0, Source 1. `AnalyticsEconomyTransactionType`: IAP 0, Shop 1, Gameplay 2,
  ContextualPurchase 3, TimedReward 4 (its example: a daily login reward), Onboarding 5.
- Unchanged: server only and published games only for funnel events ("Events can't be sent from the client or
  Studio"); 120 + 20 x CCU calls a minute; 10 funnels x 100 steps; 100 custom event names; 3 custom fields, 8,000
  combinations then "Other"; 20 transaction types and 100 SKUs then "Other"; filters on step 1 only; a later step
  completes the earlier ones; 10 most recent session ids per player per funnel; 180 days of inactivity expire a funnel.
- Social reward rules found in the same pass: `social-rewards-policy.md`.
