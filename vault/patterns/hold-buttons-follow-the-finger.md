---
type: pattern
name: Hold buttons follow the finger, not the button
genres: []
topics: [mobile, controls]
roles: [scripter, gui-designer]
status: candidate
evidence_level: own-dev
updated: 2026-12-30
---

# Hold buttons follow the finger, not the button

## What it is
A control you hold (sprint, aim, charge) starts on its button and ends when that finger lifts, wherever it has moved to.

## Why it works
On a phone, fingers slide. A button's `InputEnded` also fires when the finger slides off it, so sprint stops while the player is still holding.

## How to apply
1. scripter: on the button's `InputBegan`, remember the InputObject.
2. End the hold in `UserInputService.TouchEnded` for that same InputObject.
3. While it is held, other buttons ignore that InputObject.
4. Test on a real phone. A mouse doesn't show this problem.

## Example
The player holds Sprint and slides their thumb up while steering. They keep running until the thumb lifts.

## Watch out for
- End the hold as well when the player dies or a menu opens.

## Evidence
- Found on a real phone in one game. Not tested in yours.

## Counter-examples
None recorded yet.

## History
- 2026-12-30: Shipped with the kit as a starter.
