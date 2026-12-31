---
type: pattern
name: Every action gets an answer
genres: []
topics: [feedback, juice]
roles: [animator-vfx, audio-specialist, gui-designer]
status: candidate
evidence_level: docs
updated: 2026-12-30
---

# Every action gets an answer

## What it is
Whatever the player does, something they can see and hear happens right away: a press shrinks the button, a coin flies to the counter, a hit flashes.

## Why it works
Without an answer, players press again or think the game is broken. Roblox's own design pages ask for clear feedback too. The timings below are ours, not measured.

## How to apply
1. List every action a player can take in the first five minutes.
2. Give each one a small motion and a sound. Big moments get more, small ones less.
3. Start the answer on the player's own device at once. The server still decides the result.
4. Play with the sound off, then without looking at the counter. Each should still be clear.

## Example
Selling a pie: the pie pops off the stand, a soft bell rings, and three coins arc to the counter, which bumps when they land. Under half a second.

## Watch out for
- Too much at once on a phone: limit particles.
- Never show a reward as given before the server agreed. Animate the press, then the reward.

## Evidence
- Docs: `vault/roblox-docs/game-design-official.md`. See also the Feel pass in `vault/playbooks/quality-bar.md`.

## Counter-examples
None recorded yet.

## History
- 2026-12-30: Shipped with the kit as a starter.
