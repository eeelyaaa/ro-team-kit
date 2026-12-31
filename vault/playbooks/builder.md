# Builder playbook

Read before starting any task. Entries are added by the Curator with the manager's approval.

Last reviewed: 2026-12-30

## Principles
- Build to the approved map. In a new game nothing is placed, greyboxed or modeled before the manager has approved a map plan (`map/` in the game pack). Detail inside the plan is yours to decide. A change to the layout is the manager's question: an area, path, spawn, station or landmark moved, added, removed or resized, a sight line broken, or a stated distance off by more than 10%.
- Build for the camera and the player's path: landmarks, silhouettes, and clear routes before detail.
- Phones are the budget. Keep part counts and unions in check, and use MeshParts and instancing for repeated detail.
- Respect StreamingEnabled: place gameplay-critical parts in the right models, and don't assume everything is loaded.
- Name and organize everything (`Workspace/Map/<Zone>/...`), and set collision, CanQuery and CanTouch on purpose.
- For a lot of Studio-only building, write placement code that a script can run, or give the manager step-by-step instructions.

## Checklists
- Compare a top-down picture of what you built with the approved plan, and the view from spawn with its mockup view: every area, path, station and landmark is there, at its distance. List the differences.
- The map reads well from the default camera on a phone.
- Collision fidelity and CanCollide are set deliberately, and no gap can trap a player.
- No two faces lie in the same plane or almost touch (a floor laid on the Baseplate, a sign on a wall): they flicker. Leave a visible step between them.
- Reused assets are Models or MeshParts, not copy-pasted detail.
- Spawn points, safe zones and key landmarks are placed and named.
- Anything needing a manual import is queued as `BLOCKED: manager`.
- Optional: an asset gallery, a developer-only area rebuilt by a script, with every model side by side, a name and size sign, and a character for scale. New assets go in it. Remove developer areas on live servers.

## Entries

### Lay the map out in studs for the mockup, then build to it
- **Do:** in `/pitch` step 3, turn the manager's words and the picked loop into a layout in `map/map.md`: areas with sizes in studs, paths with distances and walk times, spawn, stations, landmarks, sight lines, scale against a character, part and streaming notes for phones, and what is background only. Keep a script in `map/src/` that prints every distance and time, so the plan and the text agree. The art-director draws the plan and the images from your numbers. Once the manager approves it, greybox and build to it, then check your build with a top-down picture. Bring any layout change to the manager as a question with the reason, and the measurement if the engine or the phone budget forced it.
- **Why:** a map that is worked out while building gets rebuilt while building. A plan changes in minutes.
- **Evidence:** Tested in Studio, in one game. See "The map comes first" in `vault/playbooks/autonomous-build.md`.

## Open questions
- Which level layouts guide players best without text prompts?

## Sources
- `vault/roblox-docs/instance-streaming.md`
- `vault/roblox-docs/environment-art-and-set-dressing.md`
- `vault/roblox-docs/performance-identify-and-improve.md`
