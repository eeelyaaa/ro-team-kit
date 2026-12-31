---
type: pattern
name: Write every price in minutes of play
genres: [tycoon, simulator]
topics: [economy, progression]
roles: [game-designer, scripter]
status: candidate
evidence_level: multi-source
updated: 2026-12-30
---

# Write every price in minutes of play

## What it is
Next to each price, write how many minutes it takes to afford at the rate the player earns when they first want it.

## Why it works
Time is what players really spend. The place where nothing can be bought for a long while is where new players quit.

## How to apply
1. game-designer: add a column "minutes to afford": price divided by coins per minute at that point.
2. Mark every gap longer than one play session with nothing cheaper before it.
3. scripter: measure the real coins per minute in play mode. The table's guess is often wrong.
4. Change earnings or prices until something is always within reach.

## Example
A lamp costs 300 coins. At that point the player earns 60 a minute, so it takes 5 minutes. The next item costs 6,000 at 100 a minute: an hour. Put two things in between.

## Watch out for
- Boosts and rebirths change the rate, so work it out again after adding one.

## Evidence
- Common advice from several designers, not measured by us.

## Counter-examples
None recorded yet.

## History
- 2026-12-30: Shipped with the kit as a starter.
