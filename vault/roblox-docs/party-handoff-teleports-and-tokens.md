# Bringing two friends together across servers: teleports, join data, tokens
Checked: 2026-11-23 (re-check by about 2027-02-23)
The product half (prompts, notifications, what players see) is
`social-invites-and-friend-joins.md` ; this file is the server half.
Sources:
- https://create.roblox.com/docs/projects/teleport (teleporting between places: TeleportAsync, TeleportOptions,
  failures, teleport data)
- https://create.roblox.com/docs/reference/engine/classes/TeleportService (TeleportAsync, TeleportInitFailed signatures)
- https://create.roblox.com/docs/production/promotion/invite-prompts (launch data, 200 characters, the 10 x 1 s retry)
- https://create.roblox.com/docs/reference/engine/classes/Player (GetJoinData)
- The `roblox-server-data` skill (MemoryStore / MessagingService quotas and guarantees, dated 2026-10)

## Key facts
- **`TeleportService:TeleportAsync(placeId, players, teleportOptions)` is server only**. Signature returns an Instance; it yields. Wrap it in `pcall` and retry.
- **A teleport can fail after the call returned**: `TeleportInitFailed(player, teleportResult, errorMessage, placeId,
  teleportOptions)` fires. The guide retries `Flooded` (after a wait) and `Failure` (after a short delay) and reports
  other results. A full target server is one of the "other" results (`Enum.TeleportResult.GameFull`), so a trip to a
  full server needs a fallback, not a retry.
- **`TeleportOptions.ServerInstanceId`** = a public server's `JobId`: teleports to that exact server.
  **`TeleportOptions.ReservedServerId`** = a GUID from `HttpService:GenerateGUID(false)`: the first teleport with a new id creates the server, later ones with the
  same id go to it.
- **Several players in one TeleportAsync to a public place:** the docs say only that "the information of the first
  user in the list is used for matchmaking". They do NOT say the group is kept in one server. Don't promise it:
  check on arrival and bring stragglers over (below).
- **Teleport data travels through the client:** the docs warn it is visible to the client and unencrypted. Keep secrets and authority in data stores or memory stores; pass only an id.
- **Launch data** (an invite's `ExperienceInviteOptions.LaunchData`): at most 200 characters, read on the server from
  `Player:GetJoinData().LaunchData`; it "can take a few seconds to appear" (the docs' sample: 10 tries, 1 s apart). It
  rides in a URL the player can edit: a hint, never authority. `GetJoinData().TeleportData` is there at once.
- **`Player.FollowUserId`** (server): who this player followed in with Roblox's Join button (0 if nobody). A follow
  carries no launch data. (See `social-invites-and-friend-joins.md`.)
- **Friendship:** `Player:IsFriendsWithAsync(userId)` (old name `IsFriendsWith`, deprecated, same answer), a web call:
  `pcall`, and cache per pair for a short while.
- **MemoryStore vs MessagingService for a hand-off** (skill `roblox-server-data`): MessagingService has no delivery or
  order guarantee and can't be read back; MemoryStore entries can be read by any server until their TTL, and
  `UpdateAsync` is atomic per key. Request units are one game-wide pool (1000 + 120 x CCU per minute); a value is at
  most 32 KB.

## Not documented (do not assume)
- Whether a group teleport to a public place lands in one server (above).
- Whether `ServerInstanceId` to a full server queues the player or fails (a 2023 DevForum post says an
  invite join to a full server queues; that is the invite path, not TeleportAsync).
- `JobId` is `""` in a Studio play test, so a Studio server can't be a `ServerInstanceId` target; teleports between
  public servers can only be tested in a published game.

## What it means for a game
1. Carry an unguessable token (a GUID), never a user id, in launch data or teleport data. The token names a short-
   lived MemoryStore record written by a server (host, members allowed, home server's JobId, expiry). The server the
   player lands on reads the record and checks who arrived against it.
2. Landed in the wrong server: send the player to the home server (`ServerInstanceId` + the token). If that trip fails
   (full, gone), make THIS server the home with one atomic `UpdateAsync` (only if the home is still the old one), and
   let the old home, which polls its open tokens every few seconds, send its people here.
3. Coming back from a reserved match server as a group: write a "return" record listing them with no home; the first
   to land claims the home (`UpdateAsync`, only if empty), the others are sent there.
4. Don't delete a token record while someone is travelling with it (a party that closes because its host left on that
   very trip must keep the record).
5. Retry launch data for about 10 s; stop at once when teleport data is present (a trip has no launch data).
