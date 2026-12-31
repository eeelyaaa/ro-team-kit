---
type: pattern
name: Trust a check only after you have seen it fail
genres: []
topics: [process, playtesting]
roles: [scripter, qa-exploit-reviewer]
status: candidate
evidence_level: own-dev
updated: 2026-12-30
---

# Trust a check only after you have seen it fail

## What it is
A new automatic check is run once against the broken version. If it doesn't fail there, it isn't checking anything.

## Why it works
A check can pass for the wrong reason: it skipped itself, looked at the wrong thing, or allowed too much.

## How to apply
1. Write the check before the fix, and watch it fail.
2. Fix the problem, and watch it pass.
3. If the setup fails, the check reports FAIL. It never skips quietly.
4. Measure what the player would see, not what is easy to measure.

## Example
A check says the shop opens. It passes even with the shop deleted, because it only looked for a button called Shop. Now it looks for the open panel on the screen.

## Watch out for
- Never loosen a check only to make it pass.

## Evidence
- Tested in Studio while making one game.

## Counter-examples
None recorded yet.

## History
- 2026-12-30: Shipped with the kit as a starter.
