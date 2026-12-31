---
description: "Show which agent is using Roblox Studio or controlling the screen, and who is waiting. Can free a stuck lock."
argument-hint: "[release <computer|studio>]"
---

Locks make agents take turns: `studio` is the Studio MCP, `computer` is controlling the screen. What the manager typed: $ARGUMENTS

Run `bash scripts/lock.sh status` and show the result plainly: for each one, who holds it, for what, how long is left, and who is waiting.

If the manager asked to release one, first check that the holder is really stuck (look at its time left; ask the manager if unsure). Then run `bash scripts/lock.sh release <computer|studio> --force` and show the new status. Never force a release on your own: another agent could be in the middle of something.
