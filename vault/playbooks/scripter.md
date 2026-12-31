# Scripter playbook

Read to the end of "Always". Then read only the sections your task touches.

| If the task touches | Read the section |
|---|---|
| Robux, passes, products, offers, odds, prices | Purchases, prices and odds |
| coins, inventory, rewards, DataStores, shutdown | Saving and economy |
| a RemoteEvent, a cooldown, a number shown before the server answers | Remotes and what the client shows |
| parties, invites, teleports, updating a live game | Cross-server and live updates |
| cameras, joints, welds, touch controls, hiding a player | Cameras, characters and touch |
| sounds, images, animations, meshes, music | Assets, animation and music |
| funnels, test switches, badges | Analytics and test hooks |

"Tested in Studio" means a developer test in one or two games on Windows, not proof about real players. Entries apply to every genre unless they say otherwise.

Last reviewed: 2026-12-30

## Always
- The server decides. Check every RemoteEvent and RemoteFunction argument on the server: type, range, rate, and whether this player may do this now. Never trust a damage number, price, position or ownership claim from the client.
- Game state lives on the server; the client shows it and sends requests.
- Put logic in ModuleScripts and keep Scripts and LocalScripts as thin starting points. Follow the structure in the project's `team/CLAUDE.md`.
- Save carefully: retries, session locking, versioned data, and no gameplay that waits on a save. Prefer a proven session-locking library to writing your own, and say which one the project uses.
- Phones first: avoid work on every frame, clean up connections and instances, don't spam remotes.
- Use `task.wait`, `task.spawn` and `task.delay`, not the old `wait`, `spawn` and `delay`.

**Before you call it done**
- Every remote has checks and a rate limit on the server.
- Leaving and rejoining breaks nothing and leaks no connections.
- DataStore and HTTP calls catch errors.
- The code is in the game's `src/`. Nothing exists only in Studio.
- `python scripts/luau_check.py <files>` shows no FAIL, you ran the feature in play mode, and you report exactly what you ran.

## Purchases, prices and odds

### Pass for buy-once perks, developer product for repeat purchases
- **Do:** for a lasting perk use a pass. Check `MarketplaceService:UserOwnsGamePassAsync` in a server script on `Players.PlayerAdded`, and `PromptGamePassPurchaseFinished` after a prompt in the game. For anything bought again (currency, potions) use a developer product and grant it in a server `ProcessReceipt` handler, never from the purchase-finished event. Only one server script can set `ProcessReceipt`. Record each grant by `PurchaseId` through `UpdateAsync`. Return `PurchaseGranted` only after the grant is saved, and `NotProcessedYet` if the player is gone or the save fails. Test: buy, leave before the grant, rejoin, and confirm exactly one grant.
- **Why:** Roblox can deliver a receipt again, so an unguarded grant can give an item twice.
- **Evidence:** Roblox docs, see `vault/roblox-docs/monetization-fees-devex-passes-products.md`. Confirm API names, and check how `BindReceiptHandler` relates to `ProcessReceipt` before using it. The docs' `PurchaseId` sample doesn't fully cover data failures across servers.

### One purchase prompt at a time; grant the configured contents
- **Do:** track an open Robux prompt per player on the server. Free it on `PromptProductPurchaseFinished` (which never grants) or after a time limit. Put the prompt behind a function you can replace, so tests never open Roblox's dialog. In `ProcessReceipt`, grant what the config says. When an offer depends on what the player owns, compute it with one pure function, send back a key of what was shown, refuse an old key before prompting, and run the function again inside the write that grants.
- **Why:** the offer the player saw must be the one they get, on any server.
- **Evidence:** Tested in Studio. No real purchase was made.

### Read Robux prices live; grant by product id
- **Do:** read every shown price on the client with `MarketplaceService:GetProductInfo(id, Enum.InfoType.Product)` or `Enum.InfoType.GamePass`. Cache it for the session, retry once, and show "See price" until it arrives. Make no call for placeholder id 0. Never write a Robux number into config or UI. On the server, grant by product id and never compare `receiptInfo.CurrencySpent` with a list price: discounts and regional prices make it lower, and it is 0 in Studio. Before a paid gift or trade between players, call `MarketplaceService:GetUsersPriceLevelsAsync({giver, receiver})` on the server and apply the game's own rule for a mismatch.
- **Why:** a written-in price goes wrong when the dashboard changes, and it blocks regional pricing and price tests. Unchecked gifts between regions can be abused.
- **Evidence:** Roblox docs, see `vault/roblox-docs/price-optimization-and-displayed-prices.md` (checked 2026-12-04) and `vault/roblox-docs/managed-and-regional-pricing.md` (from summaries, 2026-12-10: read the official page before relying on exact limits). The docs don't settle which regional price a server read returns, so read shown prices on the client.

### One server table for the roll and the shown odds
- **Do:** roll every random item on the server from one table, and have the UI read its odds from the same table. On join, call `PolicyService:GetPolicyInfoForPlayerAsync()` in a `pcall` and treat a failure as restricted. Obey `ArePaidRandomItemsRestricted` (no paid random items for that player) and `IsPaidItemTradingAllowed`.
- **Why:** shown odds that differ from the real roll break Roblox policy, and the restriction is per player.
- **Evidence:** Roblox docs, see `vault/roblox-docs/paid-random-items-policy.md`.

## Saving and economy
Load the `roblox-data` skill as well.

### The economy as operations through one pure function
- **Do:** write every change to coins, inventory, claims and purchases as an operation applied by one pure function (no yields, no services). Apply it to the server's copy at once, and again to the stored record inside the session-locked `UpdateAsync`, checking caps and once-only flags both times. Save a purchase's grant and its `PurchaseId` in one write. Keep one source for every number, and search for who reads a config value before changing it.
- **Why:** the stored record has the last word, so an old copy can't pay twice, and the economy can be tested without a DataStore.
- **Evidence:** Tested in Studio.

### Shutdown saves: count a save before it waits
- **Do:** a save or lock release started by `PlayerRemoving` counts itself as running on its first line, even while it waits for an earlier save, and counts itself out on every way out (use `pcall`). `BindToClose` waits for that count to reach zero and stays under 30 seconds. Test the bound function by calling it with a fake store.
- **Why:** Roblox promises no order between `PlayerRemoving` and `BindToClose`. A save not yet counted lets the shutdown finish first and leaves the lock held.
- **Evidence:** Roblox docs for the 30 seconds and the missing order, see `vault/roblox-docs/datastore-shutdown-and-session-locks.md`. The race was found by reading code.

### Free shared places before the final save
- **Do:** when a leaving player holds a plot, pad or slot, free it before the final save starts to wait. Let assignment retry when none is free.
- **Why:** on a full server a new player can join while the old one's save is still running, and get nothing.
- **Evidence:** found by reading code, not seen on a live server.

## Remotes and what the client shows
Load the `roblox-networking` skill as well.

### The client paces itself by the server's limit
- **Do:** keep a remote's limits (gap and burst) in one shared module. The client queues under both, merges waiting requests of the same kind into the newest, and retries an unanswered one once. A button that does several steps sends one request.
- **Why:** the server drops extra requests silently, so fast clicks get lost.
- **Evidence:** Tested in Studio.

### Grant on the answer, hold the shown number until the reveal
- **Do:** save a reward when the server answers. If a wheel or chest reveals it later, the screen keeps the old number and counts up at the reveal. For a "lost reward" report, check three things separately: the server's grant, the store (`GetAsync` with `UseCache = false`), and the number on screen.
- **Why:** if the balance changes silently before the reveal, the player thinks nothing was added.
- **Evidence:** Tested in Studio.

### Keep unreliable remotes small
- **Do:** keep each UnreliableRemoteEvent payload well under 1,000 bytes. Send larger data through a normal RemoteEvent.
- **Why:** larger ones are dropped.
- **Evidence:** Roblox docs, see `vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`.

## Cross-server and live updates

### Ship updates with a way back
- **Do:** before updating a live game, test in Studio as in `verification.md`, including rejoining and failed saves. Changes to remotes, currency or saving go to the qa-exploit-reviewer. Version saved data, and write the backup and rollback before release (with the data-engineer). Give the manager the rollback steps. For 48 hours after, go through the errors and reports.
- **Why:** one update can break saving or the economy for everyone at once.
- **Evidence:** Common advice, not measured.

### Cross-server trips carry a token
- **Do:** put an unguessable GUID in launch or teleport data. Keep the facts (host, who may use it, home `JobId`, expiry) in a MemoryStore record that the landing server checks. Use `UpdateAsync` for anything first come, first served. Don't rely on a group teleport to a public place keeping the group together. When a rule changes, keep writing a record's old fields beside the new one. After publishing a new save format, ask the manager to shut old servers down.
- **Why:** players can see teleport data and edit launch data. Publishing doesn't replace running servers, and an old server may not understand a new record.
- **Evidence:** Roblox docs for the teleport and launch data facts, see `vault/roblox-docs/party-handoff-teleports-and-tokens.md`. The design was tried in one published session with two accounts, not under load.
- **For:** games with parties, invites or match servers.

### Referral rewards read the server's join data (only when the manager asks)
- **Do:** in `PlayerAdded`, read `ReferredByPlayerId` from `Player:GetJoinData()` on the server and ignore nil and 0. Reward each invited player once, with a flag in their save. Pay the inviter only after the new player reaches a small milestone, with a cap. The referral banner in Creator Hub is the manager's step and must match what the code gives.
- **Why:** without the flag, the milestone and the cap, people farm it with extra accounts.
- **Evidence:** Roblox docs for how it works, see `vault/roblox-docs/discovery-thumbnails-referrals-ads.md` (checked 2026-11-11). Nothing shows that it grows a game.

## Cameras, characters and touch

### Engine surprises worth knowing first
Measured in Studio between October and December 2026. Test again before building something large on one.

**Cameras**
- `UserInputService.MouseDeltaSensitivity` had no effect on the default camera. Scale the camera's turn after it updates, or own the camera.
- The default Follow camera (used on touch) turns back toward its own last output, so a script's turn snaps back. Test camera code with it on.
- Parts with `CanQuery` off are invisible to raycasts and to Roblox's camera collision, so the camera can end up inside them.
- Going back to `CameraType = Custom` keeps only the look direction, and clamps steep angles.
- Give each CFrame one writer. Two scripts on different frame steps fight.

**Characters and joints**
- The Animator overwrites a joint's `Transform`. The docs still prefer `Transform`, written at the right step, over `C0`; `C0` worked for a model fixed to the camera.
- Newer R15 characters use `AnimationConstraint`, not `Motor6D`, so the classic ragdoll does nothing. Disable every non-root AnimationConstraint to go limp, and enable them to stand up.
- WeldConstraints may not hold parts on a model you move to the camera every frame. Use Motor6Ds.
- A cloned character's Humanoid turns collision back on. Put copies in a collision group that touches nothing.
- With several SpawnLocations and no `RespawnLocation`, the engine picks one at random. Set it for every player.
- `Humanoid:MoveTo` gives up after 8 seconds.

**Signals, timing and Luau**
- Don't rely on the order in which a signal's handlers run.
- With deferred signals, a BindableEvent's handlers run at the end of the frame. A handler that writes the property it listens to can call itself: remember the value you wrote.
- Inside `PlayerRemoving` the leaving player is still in `Players:GetPlayers()`. Use `task.defer` before recounting.
- Saving old values as `{ name = old }` loses every nil. Keep a list of names.
- A slow client can have frames of 0.067 seconds. Step springs in small fixed slices so they stay stable.

**Streaming and effects**
- Far parts can be missing on the client, and a lookup by name then fails quietly. Put the positions a client needs in ReplicatedStorage.
- A speed check over 0.1 seconds reads an honest player as much too fast. Measure over 0.5 seconds or more.
- A Highlight needs a part or Model, not a Folder. Give an Attachment its parent before setting `WorldCFrame`.
- Particles and beams near Glass can disappear.

### Keep tables keyed by Instance strong, and clean them up
- **Do:** never use weak keys for Instances. Remove the entry when the instance is destroyed. A rule that must outlive a visit (beaten once, a cooldown, a claim) is keyed by `UserId` and not cleared when the player leaves.
- **Why:** a weak table can lose entries at random. A cooldown cleared on leave is beaten by rejoining.
- **Evidence:** Roblox docs for weak tables, see `vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`. The rejoin case was found by reading code.

### Touch holds end on the touch, and claim it
- **Do:** a held control starts on its button's `InputBegan`, keeps that InputObject, and ends on `UserInputService.TouchEnded` for the same object. One module lists claimed touches, and every touch control ignores a claimed one. Mark it `UNVERIFIED` until a real phone has tried it.
- **Why:** a `GuiButton`'s `InputEnded` fires when the finger slides off, and a held finger presses every button it crosses. The emulator shows neither.
- **Evidence:** ending on the touch was confirmed on a real phone. The claiming part was tested in Studio only.

### Hiding a player is more than transparency
- **Do:** on each client that must not notice the player: parts by `LocalTransparencyModifier`; the default character sounds routed to a local SoundGroup at volume 0; `Humanoid.DisplayDistanceType = None`; shadows, particles and trails hidden. Save every value and put it back.
- **Why:** Roblox's sound script plays footsteps on every client and rewrites `Volume` and `Playing`, so stopping the sound doesn't last. A hidden player you can hear is given away.
- **Evidence:** Tested in Studio with one client.
- **For:** competitive and stealth games.

## Assets, animation and music

### Never guess an asset id; check each one
- **Do:** take ids only from the manager, the Creator Store, the docs or an upload the team just made. Record each in `team/assets.md`. Before using one, run `ContentProvider:PreloadAsync` on an instance that carries it and read the status in the callback. Report what loaded and what failed. A restricted asset owned by someone else also needs permission for the game on its Permissions page: list those for the manager.
- **Why:** a wrong id fails silently, and an AI can write an id that looks real and isn't.
- **Evidence:** Roblox docs, see `vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`, and tested in Studio.
- **Also:** a Sound without a parent reads `TimeLength = 0`. Give it a parent and wait for `IsLoaded`.

### Clips bind by part names; waits need a time limit
- **Do:** when a skin swaps in another model, give its moving parts the names the base model uses. List a clip's Pose names before reusing it. Start effects from the clip's KeyframeMarkers and clear them on `Stopped`. Give every wait on `WeightCurrent` a time limit and a fallback, and preload clips.
- **Why:** a renamed part sits still with no error. A track whose animation never loads stays "playing" at weight 0 for ever.
- **Evidence:** Tested in Studio.

### Music that starts under the loading screen
- **Do:** put one music module and its data in `ReplicatedFirst`, started by a tiny LocalScript. Shuffle with crossfades, start on a random track, and keep a list of reasons why music is off (a match, a tutorial). Add a volume slider and a mute that remembers its value. Opening a menu never restarts a track.
- **Why:** a module there needs nothing that loads later, so music starts at once and keeps playing.
- **Evidence:** Tested in Studio. Ask the manager to listen: code checks don't find music bugs.

## Analytics and test hooks

### Log funnel steps from the server, named after the player's action
- **Do:** for a one-time funnel (onboarding), call `AnalyticsService:LogOnboardingFunnelStepEvent(player, stepNumber, stepName)`, with step 1 in `Players.PlayerAdded` if it starts on join. For one that repeats (a shop visit, a round), call `AnalyticsService:LogFunnelStepEvent(player, funnelName, funnelSessionId, stepNumber, stepName)` with a new GUID each time. Keep names and numbers in one shared module. Log when the server knows it is true: purchase granted, round ended. When only the client knows, it fires a RemoteEvent, and the server checks the order and the rate first. Don't log on every frame or click, or a later step before step 1 is logged: skipped steps count as complete.
- **Why:** events can only be sent from the server, and repeats use up a global limit.
- **Evidence:** Roblox docs, see `vault/roblox-docs/analytics-funnel-events.md` (checked 2026-11-13). Events count only in a published game.

### Gate every test switch to Studio and keep one list
- **Do:** read test attributes and flags through one module that returns nil unless `RunService:IsStudio()`, on client and server. Keep their names in one list, and `warn` once when a live server starts with one set. Give Studio its own DataStore names. Never call award or purchase APIs on the manager's account from a check: use a fake service. For badges: `UserHasBadgeAsync`, then `AwardBadgeAsync`, each in a `pcall`, with a few spaced retries.
- **Why:** a switch left set in the place can turn saving off in the live game. A badge awarded in a test uses up its first pop-up.
- **Evidence:** Tested in Studio; Roblox docs for badges, see `vault/roblox-docs/badgeservice-awarding.md`.

## More summaries of official pages
In `vault/roblox-docs/`: `social-invites-and-friend-joins.md`, `group-join-prompt-and-rewards.md`, `monetization-presenting-offers.md`, `audio-permissions-and-creator-store.md`, `loading-screens.md`, `teleport-loading-screens.md`, `instance-streaming.md`, `input-action-system.md`.
