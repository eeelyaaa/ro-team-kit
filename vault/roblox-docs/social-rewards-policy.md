# Rewards for joining a group, inviting friends, and logging in daily: what the official docs say
Checked: 2026-11-28 (re-check by about 2027-02-28, and before building any of these rewards in a game)
Read through a fetch tool: the live pages and the creator-docs sources.
Sources:
- https://create.roblox.com/docs/production/promotion/referral-system
- https://create.roblox.com/docs/production/promotion/invite-prompts
- https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/SocialService.yaml
- https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AnalyticsService.yaml
  (and the `AnalyticsEconomyTransactionType` enum)
- https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/GroupService.yaml and
  `Player.yaml` (`IsInGroupAsync`, `GetJoinData`)
- Not reached: the Community Standards page on en.help.roblox.com answered HTTP 403 to the fetch tool. The Creator Hub
  monetization and experience-guidelines policy pages were not read. A rule on incentivised social actions could live
  there: **unverified**.
Related digests (still current): `group-join-prompt-and-rewards.md` (2026-11-18), `social-invites-and-friend-joins.md`
(2026-11-23), `analytics-funnels-and-events.md` (2026-11-13, re-check note of 2026-11-28 at its end).

## Group join reward
- **Not allowed or forbidden anywhere we read.** No official page states a rule on rewarding a group join (same answer as
  2026-11-18). Call it "common practice, not confirmed by an official source", never "allowed".
- API, unchanged: `GroupService:PromptJoinAsync(groupId: int64) -> Enum.GroupMembershipStatus` from the client
  (`None`, `Joined`, `JoinRequestPending`, `AlreadyMember`); `Player:IsInGroupAsync(groupId: int64) -> boolean` for the
  check. Results may be stale; a player who leaves mid-session can still read as a member; the cache is per peer and a
  join through the prompt clears it only on the client that showed the prompt. `GetGroupsAsync` is not for membership
  checks (GroupService page).
- So: pay once, on the server, at the player's claim, after the client's prompt said `Joined` or `AlreadyMember`; never
  ask the server early (its "no" may stick for the session).

## Friend invite (referral) reward
- **There is no `SocialService:GetPlayersByInviteAsync` and no invite-attribution method.** SocialService lists
  `CanSendGameInviteAsync(player, recipientId?)`, `PromptGameInvite(player, options?)`, `PromptLinkSharingAsync`
  (server, expiring links, default 86,400 s), party and event methods. `GameInvitePromptClosed` gives an empty
  `recipientIds` ("no longer populated"): the game never learns who was invited.
- **Attribution is `Player:GetJoinData().ReferredByPlayerId`** on the server: "automatically populates for all types of
  invitations"; nil or 0 when there is no referrer. Join data can be tampered with by the client (Player page): treat it
  as a claim, check it (not the player's own id, the player is new to the game, one credit per invitee).
  Launch data "can take a few seconds to appear" (poll up to 10 times, 1 s apart); assume the same for the referrer id.
- **What the referral page advises:** reward both sides (inviter and invitee); create a **reward banner** in Creator Hub
  (Engagement > Referral Rewards: name, icon, start and end date, optional description, optional limit "up to 3
  rewards per inviter"); many banners may exist but **one is published at a time** and it **must accurately describe
  what the game does**. Abuse: one reward per invitee (a DataStore flag), a cooldown before an inviter's next referral
  counts, watch for unusual activity. FAQ: the experience must have been **live at least one day** and follow the
  Community Standards; all players are eligible; invitees need not be friends; the link does not expire. The page's
  sample pays the inviter only when the inviter is in the same server.
- Nothing on the page forbids anything beyond the Community Standards.

## Daily login rewards
- No official rule found for or against. The analytics enum `AnalyticsEconomyTransactionType.TimedReward` is described
  with the example of a reward for logging in daily, so the docs treat it as an ordinary economy source.
- Common advice, not measured: reward showing up, don't punish missing a day.

## Likes, favourites, follows
- Not found in any page read. Some games reward them. **Unverified**: do not build
  without reading the Community Standards and the experience guidelines first.

## What this means for a game
1. Group reward: client prompt, server `IsInGroupAsync` at the claim, a saved once-flag, written in the same save write
   as the grant; a "try again in a minute" path when the server still says no.
2. Invite reward: `ReferredByPlayerId` read on the server with retries; credit once per invitee for life; a daily cap and
   a cooldown per inviter; deliver to an inviter in another server or offline through a small DataStore inbox; the
   banner text written from what the code really does, set up by whoever may change the dashboard, after day one live.
3. Daily reward: a TimedReward economy event per claim; no streak that punishes a missed day unless the manager asks.
4. Nothing here can be tested in Studio: group checks run against the real web; join data is empty in Studio. Use test
   hooks for both and list the published checks.
