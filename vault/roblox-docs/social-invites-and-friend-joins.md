# Game invites, launch data, join data and friend joins
Checked: 2026-11-23 (re-check by about 2027-02-23, and before building any invite or party feature)
Sources:
- https://create.roblox.com/docs/production/promotion/invite-prompts (the guide: prompt, options, notification strings,
  launch data, the receiver sample)
- https://create.roblox.com/docs/reference/engine/classes/SocialService, read through its source
  https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/SocialService.yaml
- https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Player.yaml (`GetJoinData`,
  `FollowUserId`, `PartyId`, `IsFriendsWith`)
- https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/JoinSource.yaml
- Not official reference, context only: the devforum post "Updates to Invites: Joining Friends Just Got Easier"
  (2023-12-04, https://devforum.roblox.com/t/updates-to-invites-joining-friends-just-got-easier/2729692), read through
  its JSON. The poster is not flagged staff in the JSON, though the post reads as Roblox's announcement. Treat its
  claims as likely, not guaranteed.

## Key facts
- **Two calls, client side.** `SocialService:CanSendGameInviteAsync(player, recipientId?)` yields and answers whether
  this player may invite (the docs: it "may vary depending on the platform or player"). Wrap it in `pcall`: it is a
  network call that can fail. Then `SocialService:PromptGameInvite(player, options?)` shows Roblox's prompt to the local
  player. Neither documents *why* an answer is false. Capability: Social.
- **`ExperienceInviteOptions`** (an Instance passed as the second argument):
  - `PromptMessage` (string): text shown to the sender on the prompt. No length given; text too long for the prompt
    is simply not shown, so keep it short.
  - `InviteUser` (UserId): the prompt invites only this one friend. Without it, the sender picks from a friend list.
  - `InviteMessageId` (asset id of a Notification string made in the Creator Dashboard, Engagement > Notifications):
    custom notification text. It must contain `{experienceName}` and may contain `{displayName}`.
  - `LaunchData` (string, **maximum 200 characters**): arrives in the invited player's `GetJoinData().LaunchData`
    when they join from the notification. JSON-encode a table for several values.
- **What the sender sees (Roblox's UI, not the game's):** a friend list with an Invite button per friend, or a
  one-friend prompt when `InviteUser` is set. The 2023 post: the same invite UI from the in-experience menu and the
  experience page, online and closest friends at the top, search by alias, display name or username. The game can't
  restyle it and can't add a personal message.
- **What the invited friend sees:** a notification with the sender's display name, username and the experience name
  (or the custom string). The 2023 post: a toast while Roblox is open (mobile first, desktop and console "to follow"),
  optional push on mobile, and always the notification stream as a backup.
- **Where the friend lands (2023 post):** joining from a friend's invite bypasses matchmaking and puts them **in the
  inviter's server**; a full server shows a join queue instead of failing; if the inviter has left, the friend still
  lands in the experience and gets a prompt to follow. Not in the reference docs.
- **The game learns nothing about the prompt's result.** `GameInvitePromptClosed(player, recipientIds)` fires when the
  prompt closes, but the source says `recipientIds` "is no longer populated": always empty. No event says an invite was
  sent, accepted, declined or expired. The only signal is the friend arriving.
- **Launch data on arrival:** server only, `Player:GetJoinData().LaunchData` (string, may be empty). The guide: it "can
  take a few seconds to appear after the friend joins"; its sample polls 10 times, 1 s apart, for a non-empty value.
- **Join data keys** (any may be missing): `LaunchData`, `ReferredByPlayerId` (who invited them, for referral
  rewards), `TeleportData`, `SourceGameId`, `SourcePlaceId`, `Members` (group teleports), `GameJoinContext`
  (`JoinSource` has one item today, `CreatedItemAttribution`: nothing for invites or follows). `GetJoinData` works
  only on the server. The Player page warns join data "is transmitted by the client" and can be abused: launch data
  is a hint, never authority.
- **Joining by following:** `Player.FollowUserId` is the UserId of the player this one followed into the experience
  (Roblox's Join button on a friend's profile), 0 otherwise. Read-only, not replicated (server reads it). A follow
  carries no launch data.
- **Friendship:** `Player:IsFriendsWithAsync(userId)` (the old `IsFriendsWith` is deprecated, same behaviour). Cached:
  repeated calls with the same id may be stale.
- **Roblox platform parties** are a different thing: `Player.PartyId`, `SocialService:GetPartyAsync(partyId)` (members
  across servers, in accept order, with `JobId` / `PrivateServerId`) and `GetPlayersByPartyId`. Test with Studio's
  Party Simulator or the published game. A game's own "party" (two friends in a lobby) does not need them.
- **Share links:** `SocialService:PromptLinkSharingAsync(player, options)` (server only) makes an expiring link
  (default 86,400 s) with its own `LaunchData`; it falls back to copying the link where there is no share sheet.

## Not documented (do not assume)
- Why `CanSendGameInviteAsync` returns false (age, privacy, platform), and whether a console player can invite.
- Whether an invite can follow the inviter into a **reserved server** (a match server). A forum summary says an
  inviter who has teleported to another place is followed only where direct joins to that place are allowed; reserved
  servers can't be joined from outside. Design for the friend landing in some other lobby server.
- Whether a friend already in the same server can be invited (a devforum bug report says the prompt allows it and
  rejoins them). Handle friends already in the server with the game's own party request instead.
- Invite expiry.

## What it means for a game
1. Show the invite button only after `CanSendGameInviteAsync` says yes; on false, say so plainly and point to the
   other way in (Join on the profile). On a `pcall` error, offer TRY AGAIN.
2. After the prompt closes, the game can't say "invite sent" or "declined": show a neutral waiting state with a way
   to invite again and to stop. Never claim the friend declined.
3. Put the inviter's UserId and a purpose in `LaunchData` (well under 200 characters), read it on the server with
   retries, and check it: is that player still in this server, are they friends (`IsFriendsWithAsync`), is their party
   still open. Launch data alone never makes a party.
4. Use `PromptMessage` to say what the invite is for, since the prompt lets the sender pick several friends.
5. Handle the friend who comes by following (`FollowUserId`, no launch data) and the one who lands in another server.
