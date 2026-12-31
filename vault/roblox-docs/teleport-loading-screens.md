# Teleports: a custom loading screen that stays up across the trip, reserved servers, failures
Checked: 2026-11-16 (re-check by about 2027-02-16)
Sources:
- https://create.roblox.com/docs/projects/teleport (the "Teleport between places" guide)
- https://create.roblox.com/docs/reference/engine/classes/TeleportService
- https://create.roblox.com/docs/reference/engine/classes/ReplicatedFirst

## Key facts
- **Custom teleport screen:** the guide says to call `TeleportService:SetTeleportGui(gui)` **on the client**, before the
  teleport starts. Without it the standard Roblox loading screen shows. The guide's sample passes a ScreenGui kept
  in ReplicatedStorage and warns that **scripts inside that ScreenGui do not run** while it is the teleport screen,
  so any motion on it has to come from the arriving side.
- **Arriving side:** `TeleportService:GetArrivingTeleportGui()` returns that gui (or nil) on the destination. The
  class page's sample ("Handling a Teleport Loading GUI") calls it from a client script, calls
  `ReplicatedFirst:RemoveDefaultLoadingScreen()`, parents the gui to the LocalPlayer's PlayerGui, then removes it
  when the game is ready. Put that LocalScript in **ReplicatedFirst** so it runs before the rest of the place loads.
  So one cover can be on screen from the lobby, across the trip, and on arrival until the arena is ready.
- **Reserved servers:** `TeleportOptions.ReservedServerId` = a GUID from `HttpService:GenerateGUID(false)`; the first
  teleport with a new id creates the server, later ones with the same id join it. `TeleportAsync(placeId, players,
  options)` is the current call; `Teleport`, `ReserveServer`, `TeleportPartyAsync`, `TeleportToPrivateServer` and
  similar are marked deprecated.
- **Failures:** wrap `TeleportAsync` in `pcall` and retry a few times. A teleport can still fail after the call
  returned without an error: `TeleportService.TeleportInitFailed(player, teleportResult, errorMessage, placeId,
  teleportOptions)` fires then. The guide's handler waits longer after `Flooded` than after `Failure` and does not
  retry other results.
- **Teleport data** is visible to the client and unencrypted: basic, non-secure information only; anything that
  decides rewards belongs in a data store or memory store.
- **Studio:** teleports can be tested in Studio's Test and Team Test modes without publishing; only `TeleportAsync`
  is supported there.

## Gotchas
- The docs pages don't say whether `SetTeleportGui` must be called from a LocalScript only, how long before the
  teleport it must be set, or whether the arriving gui keeps its layout on a different screen size. Check in a
  Studio teleport test (one-player mode: the "Server & Clients" test refuses teleports. Tested in Studio.).
- The `SetTeleportGui` sample on the class page calls the deprecated `Teleport`; use `TeleportAsync` from the
  server and only `SetTeleportGui` from the client.
- Scripts in the teleport gui don't run during the trip: an animated card cycle stops while travelling and resumes
  only when the arriving ReplicatedFirst script takes the gui over.
- The ReplicatedFirst class page itself is a stub (no description of load order or of `RemoveDefaultLoadingScreen`
  timing); the behaviour above comes from the TeleportService sample.

## Example patterns
- The server sends the client "cover"; the client shows the loading cover and calls `SetTeleportGui(cover)`; after the
  cover has been up a moment the server calls `TeleportAsync` with a `ReservedServerId`; a ReplicatedFirst LocalScript
  on the destination takes the arriving gui, removes the default loading screen, and lifts the cover when the place is
  ready.
