# Loading screens: ReplicatedFirst, the default screen, PreloadAsync, teleports, what not to put on one
Checked: 2026-11-20 (re-check by about 2027-02-20)
Sources:
- https://create.roblox.com/docs/players/loading-screens (the "Loading screens" guide; page stamp 2026-11-20)
- https://create.roblox.com/docs/reference/engine/classes/ReplicatedFirst
- https://create.roblox.com/docs/reference/engine/classes/ContentProvider
- https://create.roblox.com/docs/reference/engine/classes/TeleportService
- https://create.roblox.com/docs/projects/teleport (page stamp 2026-11-20)
- https://about.roblox.com/community-standards (no loading-screen rule by name; see "What must not be on it")
- Companion digests: `teleport-loading-screens.md` (2026-11-16, the trip itself), `external-links-social-policy.md`
  (2026-11-17), `monetization-presenting-offers.md`.

## Key facts
- **ReplicatedFirst** replicates to each client "first before anything else". It is meant for LocalScripts and the
  few things needed at startup, such as a loading screen. A LocalScript there should `WaitForChild` what it needs, and
  everything it uses should also live in ReplicatedFirst: anything elsewhere may arrive late and stall it.
- **The default screen.** `ReplicatedFirst:RemoveDefaultLoadingScreen()` removes Roblox's own loading screen at once.
  The class page: if **anything** is placed in ReplicatedFirst, the default screen is removed "after a few seconds"
  whether or not the method is called. Don't remove it without showing your own: players would see the world
  geometry streaming in.
- **The guide's pattern** (`players/loading-screens`): a LocalScript in ReplicatedFirst parents a ScreenGui
  (`IgnoreGuiInset = true`) to PlayerGui, calls `RemoveDefaultLoadingScreen()`, waits a minimum time (the sample
  uses `task.wait(5)`, commented "force screen to appear for a minimum number of seconds"), then waits on
  `game:IsLoaded()` / `game.Loaded` and destroys the screen. A second variant keeps a ready-made ScreenGui named
  `LoadingScreen` in ReplicatedFirst (design it in StarterGui to preview, then move it). Animation: TweenService.
  The 5 s is the sample's number, not a rule.
- **PreloadAsync** (`ContentProvider:PreloadAsync(list, callback)`) yields until every listed asset has resolved; the
  callback fires per asset with its `Enum.AssetFetchStatus`. A failed asset logs an error but the call carries on.
  The docs: preload only what is essential (the loading screen's own art, the UI, the starting area), not the whole
  Workspace; some pop-in is an accepted trade. Let players skip the loading screen, or end it automatically after a
  set time. SurfaceAppearance and MaterialVariant can't be preloaded.
- **Honest progress.** The docs advise against `ContentProvider.RequestQueueSize` for a loading bar (it rises and
  falls as assets are queued and finish). For progress, preload one item (or one small group) at a time and count
  them, as the class page's "Loading Bar" sample does.
- **Teleports.** Without a custom screen the player sees the standard Roblox loading screen during a teleport.
  `TeleportService:SetTeleportGui(gui)` is client-only, set before each teleport (it does not persist across
  teleports, nor carry to another game); scripts inside that gui do not run during the trip, and references
  outside its own tree are cleared. On arrival `GetArrivingTeleportGui()` returns it (callable at once); it sits in
  CoreGui while the place loads and is parented to nil once loaded, so a ReplicatedFirst LocalScript must call
  `RemoveDefaultLoadingScreen()` and parent it to PlayerGui to keep it and run its own exit. Details and the failure
  handling: `teleport-loading-screens.md`.

## What must not be on it
No official page lists rules for loading screens by name (searched 2026-11-20). The general rules that apply:
- **Nothing misleading:** the Community Standards' spam rules cover deceptive or misleading content used to drive
  engagement. A fake percentage or a bar that is not tied to anything is the obvious case to avoid; so is showing
  items or modes that are not in the game.
- **No social or off-platform links** (Discord, YouTube) inside the experience: they belong in the experience's
  social links (`external-links-social-policy.md`).
- **No purchase prompts or offers:** prompting while the player can't yet see the game goes against the offer
  guidance (contextual, limited prompts; `monetization-presenting-offers.md`). The player has not chosen anything yet.
- **Keep it light:** it is the first thing that must arrive, so its own art is a few small images, preloaded first.

## Gotchas
- The class page says "a few seconds", the guide's sample uses 5 s: the exact delay before Roblox removes its
  default screen on its own is not documented. Call `RemoveDefaultLoadingScreen()` as soon as your gui is parented.
- `game.Loaded` means the place's initial replication finished, not that every texture has streamed in or that the
  server has loaded the player's save. Anything the first screen depends on (a coins balance, a level) needs its own
  signal.
- Roblox's own top-bar buttons stay on top of any ScreenGui, `IgnoreGuiInset` or not: keep the content of a
  full-screen loading screen out of the top-bar row. Touch controls appear when the character spawns; check whether
  they draw over the screen (`GuiService.TouchControlsEnabled` is the switch to try; not tested).
- Sound plays from a ReplicatedFirst LocalScript like any other client Sound, but the asset has to load first:
  preload the one track before playing it, and never hold the screen waiting for it.

## Example patterns
- One cover for the join and for teleports both ways; the bar counts a short preload list one group at a time, then waits on
  `game.Loaded` and the player's save; the lobby music starts with the screen and the music player adopts the same
  Sound.
