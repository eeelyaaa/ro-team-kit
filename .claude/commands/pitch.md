---
description: "Turn a game idea into an approved plan: brief, look, map, screens, sound direction, game page, and build steps, before anything is built."
argument-hint: "<game name> <the idea, theme, references, anything you have>"
---

Run a pitch for: $ARGUMENTS

A pitch turns an idea into a folder, `pitches/<slug>/` (the pack), that a fresh chat can build from with `/build`. Nothing is built in Roblox yet. You, the main chat, talk to the manager. **Their words are the spec.** This is where those words, and the look, get settled, while a change still costs minutes.

Where a step says to launch a role, launch it as a helper (or do its work yourself from `.claude/agents/<role>.md`, one role at a time, if your tool can't launch helpers).

**Pictures need no special tool.** Ask once at the start what the manager has, and use that:
- an image generator, if they have one: say the cost and get a yes first;
- FigCraft or another design tool, for layouts and screens;
- otherwise their sketches (a phone photo is fine), reference pictures, and simple drawings you write yourself as SVG files, which open in any browser.

Look at every picture you make before you show it. If you can't view it, say so, give the file's path, and ask the manager to open it in a browser and tell you what overlaps or looks wrong. Until then it is `UNVERIFIED`.

## 1. Take the idea down
1. Pick a slug (lowercase, hyphens). Copy `vault/templates/game-pack/` to `pitches/<slug>/`, move `map.md` into `map/`, and start a `decisions.md`. Paste the idea, unedited and dated, into `brief.md` under "The idea, in the manager's words". Add every later correction there too.
2. Say the idea back in three or four lines: what the player does, why it is fun, what it looks like.
3. Ask one batch of questions, only those whose answer changes the game. Give each a default, so "defaults" is a fine answer. Usually: who it is for and on which devices, solo or with others, how long a session is, how much goes in version 1, whether version 1 sells anything, games they like or don't, and how they picture the map.

## 2. Pick a loop and a look
1. Launch `game-designer` for two or three versions of the loop (what the player does every few seconds, every few minutes, and tomorrow) and `art-director` for two or three looks. Skip what the manager has already decided.
2. Each look gets: a picture of the mood, a rough picture of the game being played, and a rough HUD with one menu.
3. Save looks in `pitches/<slug>/looks/` and the loop options in `decisions.md`. Show them side by side with your recommendation and why. Give the path of every file and open it if you can.
4. Change only what the manager asks to change, until they pick one loop and one look. Log each round in `decisions.md`.

## 3. Plan the map
Nothing is built or modeled before this is approved. Fill in `map/map.md`:
1. Copy in everything the manager has said about the map. If the big things are open (which areas, where players start and go, how big it feels), ask one short batch with defaults. Say the map back before drawing.
2. Launch `game-designer` to fill in "What the map must hold", then `builder` for the layout: areas with sizes in studs, paths with walking times, spawn, landmarks, what is only background. If the layout is wide open, draft two and let the manager pick.
3. Launch `art-director` to draw the plan from above, to scale, with labels: `map/01-layout-plan`. With an image generator, add one view of the whole map and a few from the ground, starting at spawn. The plan is the spec; images only show the mood. With Blender, a simple 3D preview built from the plan's numbers is worth making: it shows what hides what.
4. Show it, revise it, and write the manager's approval, in their words and dated, at the top of `map/map.md`.

No map to speak of (a single room, a menu game)? Say so in `map/map.md`, draw the one space, and get that approved.

## 4. Write the pack
Write everything to `pitches/<slug>/`, also where a role's file or playbook names a game's `team/` folder: there is no game yet. Small check scripts (prices, distances) go in the pack's `src/`. For a pitch, read only the role's file and the parts of its playbook that shape these files. Skip `verification.md`, `doctor.sh` and the Studio skills.

Launch these side by side, each writing only its own files:
- `game-designer`: all of `brief.md`, with systems and numbers, the first session, every item in version 1 by name, controls for each device, "Not in version 1" and "Never". Vault ideas go only under "Suggestions from the vault", marked optional.
- `art-director` and `gui-designer`: `style-guide.md`, and `ui-kit/` with pictures of the colors, type, buttons in every state, panels, icons, and the key screens at phone and desktop size.
- `audio-specialist`: `sound-direction.md`.
- `live-ops`: `game-page/` with a title, a description, and ideas for the icon and thumbnails. The final ones are made from screenshots of the finished game.
- `producer` and `tech-lead`, once the others are done: `build-plan.md` and `START-PROMPT.md`.

## 5. Read it cold
Give the folder, and nothing else, to a helper that hasn't seen this chat (or a new chat). Ask: "You are about to build this game with no one to ask. List every question you would have, every place two files disagree, everything pictured but not listed in the brief or listed but not designed, and every part of the map plan the brief or build plan doesn't match." Fix what it finds: from the manager's words where they cover it, otherwise ask in one batch, or list it under "Team calls expected". Repeat once if it found more than a handful. No helper and no second chat? Go through the same list yourself, file by file, and write "not a cold read" in `decisions.md`.

## 6. Approval
1. Show the pack: the one-line idea and loop, the map plan, the screens, the milestones, the manager's steps, any costs, and the optional suggestions to accept or drop.
2. Go through `approval.md` together and write down their answers. Never tick a box for them. "Go on without me", said earlier, isn't approval of a plan they haven't seen. Set `Status: APPROVED <date>` in `brief.md` and `approval.md` only when they say so and the map plan is approved.
3. Not approved yet? End with this, so nobody is surprised later: "Nothing can be built yet. Look at these files, then reply **approve**, or say what to change." Name the files. When they reply, fill in `approval.md` with them.
4. Once it is approved, give them `START-PROMPT.md`: what to do first, and the line to paste into a new chat.

## Rules
- Nothing is pictured that isn't in the brief's content table, or marked as background.
- References are for technique. Never copy another game's assets, characters or layout, and never remove a watermark.
- A pitch can stop after any step. Write in `decisions.md` where it stopped; `/pitch <slug>` picks it up.
- Don't commit or push unless asked.
