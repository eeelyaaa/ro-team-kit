# Quality bar (all roles)

Verification asks "does it work?". This asks "does it look and feel like someone cared?". A game built fast from prompts gives itself away in small ways, and players leave over those. One better prompt doesn't fix that. Passes do: look at the same feature again with a different question each time.

This is a working checklist. Lines marked (docs) come from Roblox's own design guides (`vault/roblox-docs/game-design-official.md`). The rest is common advice, not measured. Improve it through `/retro` and `/curate`.

Last reviewed: 2026-12-30

## The passes
A feature goes through these in order. One role owns each pass, and the producer checks that each one ran. A prototype that only tests whether a loop is fun stops after pass 1 on purpose: say so on the board.

| Pass | Question | Owner | Done when |
|---|---|---|---|
| 1. Function | Does it work, decided by the server, with no errors? | The building role | Verified per `verification.md` |
| 2. Friction | Can a new player on a phone use it with no explanation? | gui-designer (UI), game-designer (flow) | The first-time walk-through below passes |
| 3. Feel | Does every action answer back? | animator-vfx, with audio-specialist | The feedback list below is covered |
| 4. Look | Does it match the style guide and everything around it? | art-director | No open mismatches against `team/style-guide.md` |
| 5. Manager playtest | Is it fun? Does it feel right? | Manager | Their notes are on the board |

Agents can't judge fun, pacing or sound. Passes 2 to 4 clear away what agents can catch, so the playtest is spent on what only a person can.

## Tells of a rushed game
If any of these is true, the feature isn't done.

**Look**
- Default grey frames, the default font, or plain rectangles where the rest of the UI is styled.
- Colours with no assigned job, or a palette that fights the game's mood. (docs)
- Two art styles in one scene: mismatched models, icons from different sets, UI that doesn't match the world.
- An empty map: flat ground and nothing to look at near spawn.
- Placeholder names or text left in.
- UI that looks generated: dark cards all one colour with hairline strokes, a thin strip for rarity, tiny wide-spaced capitals, pill tags, soft glows, icons built from basic shapes, prices as plain text. Use solid fills with a meaning, heavy outlined type, one shape taken from the game, and a price on a real button.
- A built screen or world that differs from the design or map plan the manager approved.
- A picture of an item, skin or mode that doesn't exist in the game.
- A label in the world that keeps its size on screen as you walk away, so it looms over everything from far off. Size a `BillboardGui` in studs, not pixels.

**Feel**
- A button with no pressed state, a purchase or reward with no celebration, a hit with no reaction. Without feedback, players think the game is broken. (docs)
- Screens that blink into existence with no transition.
- Silence on the main action, on rewards or in the UI.

**Friction**
- UI that doesn't scale and breaks on a phone, text too small to read, buttons too small to press, anything under the top bar or under the thumbs. (docs)
- Text that disappears against the brightest or busiest background in the game. Check it there, not on a dark floor.
- An awkward prompt, a system that half works, a step nobody tested on a device the brief names.
- A new player has to read a paragraph to start, or doesn't reach the fun within about 5 minutes. (docs)
- A screen full of equal buttons, flashing badges and offers.
- Pop-ups stacked on each other. (docs)

**Depth**
- Every feature has the same weight: nothing is the one thing the game is about.
- A new area or item that is the old one with bigger numbers and nothing new to do.

## First-time walk-through (pass 2)
Run it at small-phone size as a brand-new player. Use nothing you know from building it.
1. From spawn, is it obvious what to do first without reading?
2. Count the taps and seconds to the first reward. Write the number in the report.
3. At each step, what told the player what to do? A visual cue beats text.
4. Open and close every screen with the same control. Nothing overlaps chat, the player list or the safe area.
5. Try every input the brief names (touch, mouse and keyboard, gamepad). Each action and each menu needs a binding, a prompt that matches the input in use, and a way back. Without a controller, use Studio's Controller Emulator and say so. Write gaps in the project's controls table.
6. Note every place you hesitated. Each one is a finding.

## Feedback list (pass 3)
For the main action and each important event, name what the player sees, hears and (on a phone or controller) feels:
- The main action, every time it happens.
- A success, a failure, and a "can't do that yet".
- Earning currency or an item: the number moves, the item flies to where it lives.
- A purchase, a level-up, a rare drop, a rebirth: these get a real celebration.
- Opening, closing, hovering and pressing in the UI.

Keep it cheap on phones and short enough that it never slows the loop down.

## What this is not
- Not a reason to polish before the loop is proven. Test the idea rough, then run the passes on what survives.
- Not a licence to add things the manager didn't ask for. Findings go on the board; the manager decides.
