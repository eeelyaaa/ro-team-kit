# DataStores at shutdown: BindToClose, PlayerRemoving, session locks

Checked: 2026-11-23. Sources:
- https://create.roblox.com/docs/reference/engine/classes/DataModel (BindToClose)
- https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing
- https://create.roblox.com/docs/cloud-services/data-stores/best-practices

## What the docs say
- `DataModel:BindToClose(fn)` binds a function to run before the server shuts down. The reference page gives the
  signature and samples only; its save sample skips saving in Studio and yields until its save threads finish.
- The player-data sample: BindToClose callbacks have 30 seconds to complete. On shutdown it saves every player in
  parallel through the same path as a normal leave, drops other queued requests for each key to finish in time, and
  does not return until those saves complete.
- No order between `PlayerRemoving` and `BindToClose` is documented. The sample warns about `PlayerRemoving` handlers
  that yield before the player's data is saved.
- The final write on leave or shutdown should release the session lock. If it fails (crash, outage) the lock expires
  and another server takes it; periodic saves keep a held lock fresh. Save more often than the lock expires (the
  sample saves every 180 s).
- Save on leave, on shutdown, periodically, and at checkpoints such as purchase processing.

## What follows for code
- Assume either order: a release started by `PlayerRemoving` must be visible to the shutdown wait from the moment it
  starts, including while it waits behind a save already running. Count it "in flight" from its first line and
  decrement on every return path, errors included (pcall the body).
- Keep the shutdown wait under 30 s (25 s leaves a margin).
- Studio: `BindToClose` runs when a play test stops; test shutdown logic by calling the bound function directly with
  a stub store rather than relying on a real stop.
