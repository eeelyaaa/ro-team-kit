# Verification playbook (all roles)

Read down to "What you may and may not do while verifying", then only what your task needs:

| If you | Read the section |
|---|---|
| have something to check | What to verify, by kind of work; Evidence; Report template |
| write or run check scripts | Writing and judging checks |
| make Studio calls, or change a running game | Driving Studio |
| check a screen, an input or a device size | Checking UI and input |
| click in Studio's window | Computer use on Studio |

The rule: **look at your work before calling it done.** "It should work" isn't a result.

Studio facts below were tested in Studio on Windows between October and December 2026. Menus and tools change: test again when something disagrees.

Last reviewed: 2026-12-30

## The two shared resources

| Resource | What it covers |
|---|---|
| `studio` | The Roblox Studio MCP: `execute_luau`, `screen_capture`, `start_stop_play`, `get_studio_state`, `get_console_output`, `save_place` and more. The `roblox-studio-mcp` skill has the full list and the differences in other versions |
| `computer` | Computer use, meaning control of the screen: clicks, typing, screenshots of the desktop. Only some AI apps have it |

Each serves one agent at a time. A second agent connecting can disconnect the first or change the game under its test. With several agents running, never use either without holding its lock. Working alone, you can skip the lock.

## Who can look at the screen
- **Use the Studio MCP's `screen_capture` first.** It is faster than controlling the screen, and helpers can use it too. After a capture in edit mode, set `workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed`, or the manager can't turn the camera.
- **Keep computer use for what the MCP can't do:** clicking in the device or controller emulator, Studio's own panels, a save. Often only the main chat has it. A helper then returns a list of on-screen checks (what to open, at which device size, what should be seen), and the main chat looks.
- Nobody has it? Give the manager the list.
- Something nobody has looked at is `UNVERIFIED`. A passing script doesn't mean it looks right.

## How to take your turn
1. **Finish what doesn't need Studio first:** code, check scripts, and `python scripts/luau_check.py <files>` with no FAIL. Do all your checks in one turn.
2. **Get in line.** `<your-id>` is your role plus a short task name, such as `scripter-shop`.
   ```bash
   bash scripts/lock.sh acquire studio --agent <your-id> --purpose "<what you'll check>" --wait 170
   ```
   Keep the wait under your tool's time limit for one command (170 seconds suits most).
3. **Read the result.** `ACQUIRED`: go. Exit 75 / `QUEUED`: your place in line is kept. Do other work, then call `acquire` again within 5 minutes.
4. **Need both?** Take `computer` first, then `studio`. Release in reverse order. Otherwise two agents can wait for each other for ever.
5. **Long check?** A turn lasts 20 minutes. Renew before it ends: `bash scripts/lock.sh renew studio --agent <your-id>`.
6. **Look before you play.** Check `get_studio_state`: if play is already running, it is someone else's test.
7. **Release as soon as you're done**, also after a failure: `bash scripts/lock.sh release studio --agent <your-id>`. Stop play mode, remove what you added, and leave Studio as you found it. If a file you don't own is broken, report it; don't fix it.
8. **See the line:** `bash scripts/lock.sh status`. Only the manager breaks a stuck lock (`/locks`).

In a parallel wave, one merge agent runs all the play checks: see "The orchestrator" in `vault/playbooks/autonomous-build.md`.

## If the resource isn't available
A chat can list the Studio MCP as failed and it still answers: try one `get_studio_state` call. If that times out, check whether Studio is open at all. If you can't check, don't wait for ever: mark the item `UNVERIFIED` with exact steps for the manager, say that your code never ran, and carry on. Never report something as checked when you didn't see it.

## What you may and may not do while verifying
- Fine: open and view things, play-test, change the viewport size, read the console, run test code, take screenshots.
- After the manager has approved an asset: upload or import it, and record the file, its asset id, source and licence in `team/assets.md`.
- Ask first, or leave to the manager: publishing, Robux, prices, account or game settings, sign-ins, other apps.
- Never type passwords or payment details.

## What to verify, by kind of work

| Work | Check |
|---|---|
| UI | A small phone, a standard phone, a tablet and desktop, plus a TV size with a gamepad if the brief includes console. Portrait and landscape where they apply. Look for clipping, overlap, unreadable text, small touch targets and broken states (hover, pressed, disabled). Check once on a phone with a notch. Before a release, a person looks at it at phone size |
| Something the client shows because the server said so | One check in play mode, read from the client, sampled over time while moving |
| Tutorials and guided steps | Read the whole screen at every step; walk back the way you came; play on past the last step |
| 3D model | In Blender: pictures from several angles, scale, orientation, triangle count. In Studio: size beside a character, pivot, materials, collision, visible seams |
| World | The default camera and a phone-sized view; walk the intended path; spawns, places a player gets stuck, landmarks, parts popping in |
| Lighting | Compare with the target mood, at every time of day the game uses and at phone size. Look for detail lost in black or white, and costly effects |
| Animation, effects | Play it. Watch timing and loops. Check the cost in a busy scene |
| Scripts | Run the feature in play mode, read the console, try rejoining, fast input and bad input to remotes |
| Sound | You can't hear it, but you can measure it. Preload every id and record its real length. To find silence and hits in a file, wire an `AudioPlayer` into an `AudioAnalyzer` in edit mode with no output device and read `PeakLevel` over time. Check that each sound fires once and never stacks. Then give the manager a numbered listening list |
| Saving | Join, leave and rejoin in Studio, and make a save fail. Never test a destructive migration on real data |
| Hiding a player from others | On each viewing client: parts, footstep sounds, name and health display, shadow, particles. Test with a player character; a bot has no default sounds |
| Touch controls | On a real phone, a held button stays held when the finger slides off, and that finger presses nothing else. The emulator with a mouse shows neither fault, so this stays `UNVERIFIED` until a phone has tried it |
| Published game only | Badges, real purchases, invites, trips between servers, group checks, saves at shutdown, real phones. List each as `UNVERIFIED` with a test step; the producer gathers them into one checklist for two devices |
| Analytics | Funnel events don't send from Studio. Check only that the server makes the calls at the right moments. After the first published build, the manager confirms in Creator Hub > Analytics > Funnels that each funnel fills |

## Writing and judging checks
- **A check counts once you have seen it fail.** Run a new check against the old code first, or break the code on purpose: it must FAIL there. After loosening a check, break the code and run it again.
- A setup that fails is its own FAIL. A skipped check counts as a FAIL in the summary. A check passed "with a reason" is `UNVERIFIED`.
- **A check that loops or compares first asserts that it found something** (a count above 0).
- **Suspect the check first.** Common faults: outrunning a rate limit, reading an old event, opening a window before its code has started. Lift rate limits for the run and test them separately.
- Before fixing a reported bug, read the checks that cover it: one may state the bug as a rule. After a decision changes, compare each failure with the code and the decision before you change the check.
- Set tolerances from what the player sees. A loose pixel match hides a visible seam.
- **Checks passing is not the screen passing.** Take one picture per step and look at each. A fault you find by eye gets its own check.
- **Play it once as the player:** at least one run goes through the real client, with pointer or touch, to the end. A check that calls the server directly can't see what blocks a player.
- **Answer every check the brief asked for by name:** ran, with the result, or not run, with the reason. End with what you did not see.
- Change config values from the test script while it runs; don't edit the config file. Workspace attributes that force an input kind or a state make checks repeatable.
- To test two-player rules alone, put every call that needs a real second Player behind a function you can replace, and feed it plain tables. Say what that can't prove.
- **Leave nothing behind.** Add temporary scripts from play mode where you can. Before you release `studio`, delete every temporary script and clear test attributes. A leftover one looks like a game bug and can ship. At the start of a session, look for leftovers from others.
- Forward client errors in any play test of a client change: a temporary LocalScript sends `LogService.MessageOut` errors to the server. One client module without its final `return` can stop every client script while the server test passes.
- A build script that only creates what is missing can leave half-made parents after a failure. Delete the partial result and run again. Prove such a script once by building from empty.

## Driving Studio
**Running code**
- A play check is: `start_stop_play`, `execute_luau` on `Server` or `Client`, `get_console_output`, stop.
- `execute_luau` returns only the script's return value, not its prints: build one string and `return` it. It refuses addresses on this computer, such as 127.0.0.1, so send the code inside the call (under 180 KB).
- On `Server` and `Client` it gets its own copy of every module, so a `require` there shows empty state. The command bar does the same. To read or change live state, add a temporary Script before Play: it shares the game's modules. `Client` has no `loadstring`.
- `loadstring` on a script's source in edit mode is a compile check without starting play.
- Destroying a temporary Script also stops the threads it started inside shared modules, even a save half way through.
- `RunService:IsServer()` is false in edit mode.
- Without a sync tool, one `execute_luau` call in edit mode can set `script.Source` for several scripts. Send each long file once, make later changes with `multi_edit`, and compare lengths or checksums with the files on disk at the end.

**Play sessions**
- Keep play tests few and short (about 40 seconds). `start_stop_play` can hang after several sessions. If it does, don't repeat it: ask for someone to look at Studio's window.
- Read `get_studio_state` after a stop, and wait about 3 seconds before the next start. The server stutters for about 3 seconds after a start: wait before timing anything.
- Too many checks in one session give false failures. Run a failed one again alone in a fresh session.
- A Studio client in the background runs at 15 fps, so its frame times mean nothing.
- `LogService:GetLogHistory()` keeps the last 512 lines. Print a marker and read from its last occurrence instead of counting lines.
- For two players, use the "Server & Clients" play mode. It refuses teleports. In one-player test mode a teleport opens the cloud copy of the place, not your open edits.
- The account that owns the game owns its passes, so tests always act like a paying player. Force "doesn't own it" with a Studio-only switch.
- Studio on a computer may never unload distant parts, so it doesn't prove that streaming works.

**Pictures and clicks**
- Mouse clicks sent through the MCP count y from under Studio's 58 px top bar; the screenshot counts from the very top. Click at the picture's y minus 58.
- A capture taken right after building labels in the world can show them blank: take it again. With a device simulated, the picture is smaller than the real screen: read sizes from `AbsoluteSize`.
- `character_navigation` can return before the character has arrived: wait, then read its position.
- Text on the top face of a part can come out sideways. Look at it from where the player stands.
- For first person at once, set the player's `CameraMode` to `LockFirstPerson` from the server. Zoom limits apply only on respawn.

## Checking UI and input
- **Script the layout check.** Place the UI at phone, tablet and desktop sizes and test overlap, text size and touch targets of at least 44 px. Show each state before measuring it, and test against the safe area. Keep it at 0 issues, then look at what a script can't judge.
- A small test panel that shows every state from made-up data lets you check screens without playing a whole round.
- Compare a screen with its approved design side by side: every element, every state, same frame.
- Touch layouts apply only when play starts with the phone already chosen. Switching device during play leaves menus at the old size: stop and start. Without computer use, run `StudioDeviceSimulatorService:SetDeviceAsync("iphone_7")` in edit mode before Play and `StopSimulationAsync()` after.
- A simulated phone may start upright: call `SetOrientationAsync(Enum.ScreenOrientation.LandscapeRight)` for a landscape game. Simulated controller keys don't change `PreferredInput`, so a controller stays `UNVERIFIED` until the Controller Emulator or a real one was used.
- The emulator draws phones small: judge text size by measuring. Put the emulator back as it was.
- Gamepad without a controller: Test > Controller Emulator maps keys to buttons. Close it for keyboard checks. Code can't fake presses (`VirtualInputManager` fails from a LocalScript), and the MCP's gamepad keys don't switch the game to gamepad prompts.

## Computer use on Studio
- Asking your tool to open Studio can start a second copy. Click the window that is already open.
- Clicks can be refused while another app is in front.
- A screenshot takes about a second, so you can't catch a 0.2 second flash.
- Don't drag panel title bars. Take a screenshot of a file dialog before you type in it.
- The command bar has several lines: Enter adds one, Ctrl+Enter runs. It keeps the last command, so select all first. It still works when the MCP is down.
- After copying an asset id, confirm its name with `MarketplaceService:GetProductInfo`.

## Evidence
Save results in `projects/<game>/team/verification/<YYYY-MM-DD>-<task>/`: a `report.md` and a few small screenshots. Link the report from the task on `team/board.md`. A task is done when its checks have passed with evidence or are listed as `UNVERIFIED` for the manager.

Verification is pass 1 of 5. Anything a player sees or touches also goes through the passes in `vault/playbooks/quality-bar.md`.

## Report template

```
# Verification: <task>
Date: YYYY-MM-DD   Agent: <role>   Resources used: computer / studio

## Checked
- <thing> on <device/viewport>: PASS | FAIL | UNVERIFIED (reason)

## Issues found
- <issue>, severity, screenshot name, suggested owner

## Not checked / needs the manager
- ...
```
