# Group join prompt, membership checks, and rewarding a group join
Checked: 2026-11-18 (re-check by about 2027-02-18, and before building a group reward in any game)
Sources:
- https://create.roblox.com/docs/reference/engine/classes/GroupService (`PromptJoinAsync`, `GetGroupInfoAsync`,
  `GetRolesInGroupAsync`; the rendered page lists signatures, the `.md` copy has the descriptions)
- https://create.roblox.com/docs/reference/engine/enums/GroupMembershipStatus
- https://create.roblox.com/docs/reference/engine/classes/Player (`IsInGroupAsync`, `IsInGroup`), read through its
  source https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Player.yaml
- https://about.roblox.com/community-standards (searched for anything on rewarding joins, likes, favorites)
- Searched, not official, context only: devforum threads "Ability to prompt in-game user to join group" (527976,
  a feature request from before the method existed) and "Boundaries of in-game rewards" (3051700). They disagree
  with each other and decide nothing.

## Key facts
- **There is an in-game join prompt:** `GroupService:PromptJoinAsync(groupId)` shows the local player Roblox's own
  prompt to join the group. Call it from a client script (the docs' sample is a LocalScript, wrapped in `pcall`). It
  yields until the prompt closes and returns an `Enum.GroupMembershipStatus`:
  `None` (0: closed without joining, or not eligible), `Joined` (1), `JoinRequestPending` (2: the group approves
  joins by hand), `AlreadyMember` (3). The group must exist and the player must be eligible; an ineligible player
  gets `None`. The docs suggest checking membership with `Player:IsInGroupAsync()` before prompting.
- **The prompt grants nothing.** A reward is the game's own code, and the server decides it.
- **Checking membership:** `Player:IsInGroupAsync(groupId)` (yields; Players and Groups capabilities). `Player:IsInGroup`
  is deprecated and behaves the same. `GetRolesInGroupAsync(userId, groupId)` returns `IsMember` and the roles.
- **Caching (this is what a reward flow has to design around):**
  - every peer (the server, each client) keeps its own cache, so the server and the client can disagree;
  - a player who leaves the group mid-session still counts as a member until they leave the experience;
  - on a client, repeated calls return the first call's answer;
  - a join through `PromptJoinAsync` clears the cached value **on the client that showed the prompt** only.
  - Not stated: whether the server caches a "not a member" answer for the whole session, and for how long. If it
    does, a server that asked before the player joined keeps saying "not a member" until they rejoin.
- `GetGroupInfoAsync(groupId)` returns the group's `Name`, `Roles` and `EmblemUrl` (usable as an image, so a group
  card can show the real emblem without uploading it again).

## What the docs do not say
- **No official page allows or forbids rewarding a group join.** Searched 2026-11-18: the GroupService reference,
  the Creator Hub docs, and the Community Standards. The standards ban misleading content used to drive engagement,
  spam, and directing users off Roblox; none of it names group joins. A join reward through Roblox's own prompt is
  common practice, but it is not confirmed by an official source. Say so to the manager; do not call it "allowed".
- Nothing on how often a game may show the prompt. Treat it like any other prompt: only after the player presses a
  button, never on its own, never two prompts at once.
- Nothing on the server-side cache lifetime (above).

## What this means for a game
- Offer JOIN THE GROUP as a button that calls `PromptJoinAsync` on the client. Do not send players off to the
  group's web page in words; the prompt keeps them in the game.
- Pay on the server only: the client sends "claim", the server checks `IsInGroupAsync` and a saved once-flag.
- Do not ask the server about membership before the player claims (no "is member" field in a snapshot built on
  join): if the server caches that early "no", the claim after joining may be refused until a rejoin. Ask once, at
  the claim, after the client's prompt said `Joined` or `AlreadyMember`.
- `JoinRequestPending` means the group needs approval: tell the player the reward waits for the approval.
- Find out in a published game (not in the docs): whether a claim right after `Joined` passes the server check, and
  what the server answers if it was asked before the join.
