# Data engineer playbook

Read before starting any task. Load the `roblox-data` skill as well. Entries are added by the curator with the manager's approval.

Last reviewed: 2026-12-30

## Principles
- Player data is precious. No write ever replaces a record the code could not read, migrate or check.
- Every save design says what happens when a write fails, when a lock is held, and when the record is newer than the code.
- Never test a migration or a failure on live data. Use a store that only Studio uses.
- Propose a backup and a rollback before any new data version ships.

## Checklists
- Join, leave and rejoin gives the same profile (read the raw record with `UseCache = false`).
- A second session can't take a locked profile; an expired lock can be taken.
- A failed load gives a temporary profile and writes nothing. A failed save keeps the session.
- A pretend shutdown (call the bound function directly) saves and releases in time.
- A version bump migrates. Older code never writes over a newer record.
- Receipts: granted once, with the id and the grant in one write. Temporary, loading and leaving profiles answer "try again".
- Store names carry the environment (Studio or live). Keys contain the plain user id.

## Entries

### If you write your own save layer: the lock inside the record, one UpdateAsync per write
Prefer a proven session-locking library such as ProfileStore. If the project chooses its own, it needs all of this.
- **Do:**
  1. One record per player: a version, the data, and a lock holding a session GUID and a time. Make the GUID once per server. Don't use `JobId`: it is empty in Studio.
  2. Load with `UpdateAsync`. If another session's lock was renewed recently (3 minutes, for example), don't take it. Keep the player on temporary numbers and try again.
  3. Save on a timer (every 60 seconds, for example) so the lock stays fresh.
  4. Every write is one `UpdateAsync` that checks the lock, migrates one version at a time, refuses a record newer than the code, applies waiting results, and renews the lock.
  5. Results earned while loading or locked out wait in a list in memory.
  6. Leaving clears the lock in the final write. `BindToClose` also waits for saves that `PlayerRemoving` already started.
  7. Tell the client the state ("loading", "saved", "not saving") so the UI can say so.
  8. Count DataStore requests per player per minute against the limits.
- **Why:** a lock in the same record as the data can't disagree with it, and waiting results aren't lost.
- **Evidence:** Tested in Studio. Not tested: two live servers racing for one player, a server crash, and the release at a real shutdown. The release checklist in `vault/playbooks/live-ops.md` has steps for the published checks.

## Sources
- `vault/roblox-docs/datastore-shutdown-and-session-locks.md`
- The `roblox-data` skill and its `references/full.md`
