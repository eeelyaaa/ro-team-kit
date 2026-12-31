# Analytics: funnel events
Funnel steps only. For custom fields, economy events, limits, invites and badges use `analytics-funnels-and-events.md`; no need to read both for a plain funnel.
Checked: 2026-11-13 (re-check by about 2027-02-13)
Sources:
- https://create.roblox.com/docs/production/analytics/funnel-events (no last-updated date on the page)

## What funnels are for
- Three kinds the page names: onboarding (where do new users drop when getting started), progression (where do users stop advancing), shop (where do users abandon purchases).
- Start with the onboarding funnel; that is where most users are usually lost.
- Each tracked funnel gets a tab on Creator Hub > Analytics > Funnels. Up to 10 funnels.

## API (AnalyticsService)
- One-time funnel, such as onboarding: `AnalyticsService:LogOnboardingFunnelStepEvent(player, stepNumber, stepName)`. No session id.
- Recurring funnel, such as a shop visit or an item upgrade: `AnalyticsService:LogFunnelStepEvent(player, funnelName, funnelSessionId, stepNumber, stepName)`. Use a GUID per shop session; for upgrades a key like `<playerId>-<itemId>` is suggested.
- Progression funnels have no method of their own; the examples use `LogFunnelStepEvent`.

## Rules
- Server only. Events can't be sent from the client or from Studio, and only count in published games. So funnels can't be checked in a Studio play test; verify them after publishing.
- A funnel starts at the first logged step. To start on join, log step 1 in `Players.PlayerAdded`.
- Skipped steps: earlier steps count as complete.
- Repeated steps are ignored by the funnel but still count toward a global rate limit (value not given).
- Only the 10 most recent unique `funnelSessionId` values per user per funnel are tracked; reusing an older id counts as a new session.
- A user's saved step expires after 180 days without events in that funnel; they then count as new.
- Exploiters: if the client reports progress through a RemoteEvent, validate on the server (the docs' example rejects step numbers above the maximum) before logging.
- Dashboard filters apply to the first funnel step only, and a funnel is attributed to the cohort of the day the player entered it.
- The rate limit's numbers are on the analytics event-types page, not this one (not read).

## Naming
- Steps usually match a player action or achievement. Log at consistent points and use clear names (for example `MenuOpened`, `BattleStarted`, `BattleWon`).

## Reading the results
- Agents can't read the Funnels dashboard. The manager reads it and brings the numbers to `/retro`.
