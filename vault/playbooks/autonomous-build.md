# Autonomous build (shared playbook)

Read by the main chat when it runs `/build`, and by every agent working on a game whose `team/CLAUDE.md` says `Mode: autonomous`. These are working rules, not measured facts: change them through `/retro`.

Last reviewed: 2026-12-30

## What changes in this mode, and what doesn't
In hands-on mode you suggest and the manager confirms each thing. Here the asking comes first: the manager approves a game pack (`/pitch`), and then the team builds without checking in until there is a game to play.

What stays the same: the manager's words are the spec, and the pack is those words. The team never adds a feature, a system or something for sale that the pack doesn't contain, and never cuts one it does. It never publishes, spends Robux, signs in or pushes. Prices and settings in the Creator Dashboard are asked for first, even when the pack names them.

## The decision ladder
For every choice, take the first rung that fits.

| # | The choice | Do |
|---|---|---|
| 1 | The pack says | Build it as written. |
| 2 | The pack is silent, the choice can be changed later, and it doesn't change what the game is (a tuning number, a name, a detail inside an approved screen) | Decide. Log one line in `team/decisions.md` tagged `TEAM CALL`: the call, the reason, what changing it later costs. Keep going. |
| 3 | The pack is silent and the choice changes what the game is (a new system, something for sale, dropping something asked for, a different look or map layout) | Don't decide. Write the question in `team/manager-todo.md` under "Questions", take the smallest option that keeps other work moving, and mark what was built on it `PROVISIONAL`. |
| 4 | It needs the manager (publishing, Robux, a price or setting, a sign-in, a permission, an upload or spend the approval doesn't cover) | Write `BLOCKED: manager` in `team/manager-todo.md` with exact steps. Build around it. |
| 5 | The pack contradicts itself, Roblox policy or the docs | The manager's own words (top of `brief.md`) win over the rest of the pack. Policy wins over both: say so once in `manager-todo.md` with the source, and build the nearest allowed thing as `PROVISIONAL`. |

- **A team call is never a way to do less.** "We skipped the tutorial" is not a team call. Neither is dropping an approved look to save time, or drawing an item that isn't in the content table.
- **Check that it isn't already settled.** Search `team/decisions.md` and the pack, and read the code, before asking or deciding. Test a blocker before you report it.
- **A question about behaviour is answered first.** "Is that intended?" gets the cause and an offer, not a fix nobody asked for.
- **Say places in the map's own names.** Restate "the big door" as the area it means before building there.
- **A broad phrase against a specific approved drawing:** build the drawing, and show the wider reading beside it as the manager's choice.

## The orchestrator (main chat)
If your tool can't launch helpers, do each role's task yourself, one at a time, with the same briefs and checks.

- **You direct; you don't build.** Specialists make the code, models, screens and sounds. Keep your own context for the plan, the state and the results. Read reports and evidence, not whole source files.
- **You launch the helpers.** The producer plans a milestone's tasks; you launch them. If your tool can control the screen, only the main chat may be able to: helpers hand back a list of on-screen checks, and you look.
- **Choose the model per task, if your tool lets you.** Use a strong one where a mistake is expensive or hard to see (server rules, saving, purchases, audits), a cheaper one for work with exact values to follow. Several helpers on the strongest model at once use up a usage limit quickly.
- **Waves.** Launch together every task whose inputs are ready and whose files don't overlap. Start the ones others wait for first. Tasks that need Studio take turns through `scripts/lock.sh`.
- **One merge agent runs the Studio play checks of a parallel wave.** The others write code and a list of checks (check, mode, expected result). The merge agent runs `scripts/luau_check.py`, takes the `studio` lock, syncs once, runs the checks one after another, and sends failures back to their owners. Only a task that builds or imports in the place takes the lock itself, briefly.
- **Fewer, larger tasks.** Every helper spends time and tokens reading before its first edit. Give one helper a whole feature it can hold (rules, server, client, check script), and give small fixes in the same files to one helper as a list.
- **A task brief names:** the role and its playbook, the files the task owns, the files and the sections in them to read, what done looks like, the checks to run, the progress file, and what to return (what changed, where the evidence is, on-screen checks still owed, team calls, blockers). Say the game is autonomous and quote the rules that apply. End with "not asked for (do not build)".
- **Parallel halves need a contract.** When two tasks build two sides of one feature, such as a server and its screen, write the calls and payloads between them first and quote them in both briefs. For a whole small game, one page does it (`team/CONTRACT.md`): who owns which file, the attributes and remotes, and what each module offers. Then server, models, client, screens and sounds can be written at the same time, and one helper puts them together and plays the game.
- **Don't trust "done".** A task counts when its evidence is in `team/verification/`, its checks ran, and someone looked at the pictures. Compare the report with the brief, check by check. A missing one goes back before anything is built on it.
- **Look at the whole thing.** For a screen: the full screenshot beside the approved design, at phone and desktop size. For a place: every piece on the list, counted.
- **Check after each wave.** A sync brings in everyone's files, so one half-written file breaks another task's test. Sync once and run the game's smoke check before the next wave.
- **Stuck rule.** After one failed try, retry with what failed written down, on a stronger model if you have one. After a second failure, don't send it again unchanged: have the tech-lead diagnose it or change the approach. After a third, mark it `BLOCKED` with what was tried and move on.
- **Stand-ins keep work moving.** Badge, product and group ids come later. Build with id 0, meaning "make no call", and list the ids you need in `manager-todo.md`.
- **Keep the state file current.** Rewrite `team/build-state.md` before launching a wave and after checking it. Keep it to about a page.

## The map comes first
Moving an area on paper takes minutes. Moving a built one takes days. So every pack holds an approved map in `map/`: a top-down plan to scale, and, if you can make them, pictures of the whole map and its key areas.

- **Gate.** No world build script, blockout or model starts until `map/map.md` holds the manager's approval in their words. Work that places and models nothing (code, screens, sound) goes on meanwhile.
- **Build to it.** The plan is the spec: areas, sizes, paths, distances, spawn, stations, landmarks, sight lines. Pictures show the look; where they differ, the plan wins. Builders and modelers read `team/pack/map/` first, and every world or model brief names it.
- **What is a team call.** Detail inside the plan: prop placement, trim, a size within an area, the exact turn of a path.
- **What is a question (rung 3).** Moving, adding, removing or resizing an area, path, spawn, station or landmark, blocking a drawn sight line, or changing a stated travel distance by more than 10%. The same goes for a change forced by the engine or the phone budget: say what forced it, with the measurement.
- **Check against it.** Put a top-down capture of the built world beside the plan, and the view from spawn beside its picture. Count every area, path, station and landmark.
- **No map in the pack, or a game already in progress?** Ask once, before the next new area or world rebuild: "Shall we make a map plan first?" Write the answer in `team/decisions.md`.

## Milestones
They come from the pack's `build-plan.md`. For each one:
1. Launch the `producer` to turn it into tasks on `team/board.md` (owner, inputs, outputs, dependencies, checks), with a requirement file per feature.
2. Run the waves until every task is checked.
3. Run the gate below and fix what it finds. A milestone with an open must-fix isn't done.
4. If the approval allows local commits, commit in the game's repo with the milestone's name. Never push.
5. Update `build-state.md` and go straight on, unless the manager asked to stop here.

| Gate | Passes when |
|---|---|
| Core loop (M1) | A play-mode check plays the loop from start to end with no errors; the server owns every result |
| Systems (M2) | Every system in the brief has a passing check; data saves and loads; the first session runs from a fresh profile |
| World and UI (M3) | Every screen matches the approved design side by side at phone and desktop size; nothing is default grey; the world matches the map plan, everything counted |
| Feel and sound (M4) | The feedback list in `quality-bar.md` is covered; every sound id loads and fires once |
| Quality (M5) | The friction walk-through on a phone passes; the art-director's Look review has no open mismatch; the audit, exploit review and performance review have no must-fix |
| Handoff (M6) | `team/handoff.md` is complete; the game page kit is made from real screenshots; every lock is released |

Before each sync, `python scripts/luau_check.py projects/<game>/src` (and the build scripts folder, if there is one) shows no FAIL. It needs no lock. After the sync, a compile pass in edit mode (`loadstring` on each script's source) catches a file that arrived broken.

Every player-facing feature still gets all five quality passes. Passes 1 to 4 run inside the build. Pass 5, the manager's playtest, is the handoff.

## A live game while building
While a game is published, and every day ads run, keep one dated line per day in `build-state.md`: ads (spend, clicks, plays, cost per play), funnel steps, and errors by version. Read the dashboard yourself if the manager has given you access; otherwise ask for the numbers. Before shipping a change meant to move a number, write down which number, by how much, and how many players you need before judging. Judge it only on days after it was published, and say when there are too few players to tell.

## When to stop and talk to the manager
Only when:
- the handoff is ready, or the milestone they asked to stop at is done;
- every remaining task waits on them;
- something would cost or risk more than the approval covers (a spend, an upload not on the asset list, anything that can't be undone).

Otherwise keep working. When you do stop, say what is done, what waits on them (the thing that unblocks most first), and what happens next.

## Build so the place can be rebuilt
Anything made by hand in Studio exists only there until the place is saved, and Studio can crash. Unless the pack says otherwise:
- Screens are built in code from the approved values, in `src/`.
- The world, lighting and imported models are placed by build scripts in the repo (`studio/`) that can run again on an empty place.
- Anything done by hand is listed in `team/build-state.md` under "Exists only in the place", and you ask for a save.

## The manager's list
`team/manager-todo.md` is the one place things wait for the manager, grouped: do first, set up (ids, permissions), look at or listen to, questions, confirm. Short lines, exact steps. The board stays short too: one line per task with a link to its evidence. Move finished milestones to `team/board-archive.md`.

Things only a published game can prove (badges, real purchases, invites, trips between servers, real phones) are built, checked as far as Studio allows, and gathered in one checklist in the handoff.

## Usage limits and resuming
A build outlasts one chat. Assume any turn can be the last.
- State lives in files: `team/build-state.md`, `team/board.md`, `team/decisions.md`, `team/manager-todo.md`, and git history. In a long task, add a line to its progress file after each finished piece: done, next, not proven.
- On start, `/build` reads the state file, then checks it against the files, the progress files and `git status`. Work listed as in flight is unfinished until its evidence is found.
- Release locks before a long wait. On resume, look at `scripts/lock.sh status`: a lock left by a dead chat is the manager's to break (`/locks`).
- The manager resumes by pasting the same `/build <slug>` line (Codex: `$build <slug>`) in a new chat.

## What the build needs from the manager first
Put these in the pack's "before the build starts" list:
- an empty place open in Studio and saved to Roblox, with "Enable Studio Access to API Services" on if the game saves data;
- the Studio MCP connected, and screen control switched on if the tool has it;
- their answers on the approval boxes (uploads, spending, local commits).
