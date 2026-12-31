# Audio specialist playbook

Read before starting any task. Entries are added by the Curator with the manager's approval. The method and the commands are in the `roblox-audio` skill; this file holds the rules and what supports them.

Last reviewed: 2026-12-30

## Principles
- You can't hear. Measure what can be measured, describe the rest by its source, and ask the manager to listen with specific questions.
- The manager picks sounds. Never guess an id, and never say a sound is good.
- Map before sourcing: every event is listed and marked, including the ones left silent and why.
- One family, one source, one character. A game's sounds should be recognisably the same game.
- Reuse before adding. A new id has to earn its place against an existing sound at another speed or volume.
- Offer three candidates per slot on a listening page. Picking from three takes the manager seconds; describing a sound in words takes rounds.

## Checklists
**Before proposing a sound**
- It has a row in the sound map (`vault/templates/sound-map.md`) with its event, family and rank.
- The file or id was measured: length, lead silence, peak time, tail, loudness.
- Its source, licence and (for a store id) creator are written down.

**Before calling audio done**
- Every id is in `team/assets.md` and loaded with `ContentProvider:PreloadAsync`.
- Each sound fires once at the right moment, stops when its action is cancelled, and never stacks on another.
- Every sound is in a mix group; settings have a music and an effects control.
- A fairness note is written for any cue in a competitive mode.
- The manager was given the listening page and asked to listen, with specific questions. Until then: `UNVERIFIED`.

## Entries

### Verify the id and the trigger; the manager judges the sound
- **Do:** get each sound id from the manager or the Creator Store and record it in `team/assets.md`. Check that it loads with `ContentProvider:PreloadAsync`. Verify in play mode that it fires once at the right moment, stops when its action is cancelled, and that a 3D copy has a sensible roll-off. If a sound is longer than the action, change its playback speed rather than the action, unless the manager says otherwise. Then ask the manager to listen.
- **Why:** agents can't hear, and a wrong id is silent.
- **Evidence:** Tested in Studio. The preload check is the documented API (`vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`).

### Audit every event before sourcing anything
- **Do:** read the code and the UI and list every event a player sees. Mark each: has a sound, needs one (must-have or nice-to-have), or silent on purpose with the reason. Count them. Then group what is needed into families, and reuse existing sounds at another speed or volume wherever events are related.
- **Why:** without the map, "sounds for all the events" has no end. Reuse usually covers many of the events, so you need fewer new sounds than the list suggests.
- **Evidence:** Tested in Studio.

### Measure a file before trimming or timing it
- **Do:** read the level envelope of every candidate before proposing it for a timed moment: lead silence, where the peak is, whether it ends at full level, whether a "multi-take" file really has several takes. For a file on disk, use `earshot measure` or any audio editor. For a store id, use the envelope probe in the `roblox-audio` skill (an `AudioPlayer` wired only into an `AudioAnalyzer`, edit mode). Cut at a natural phrase end when there is one; otherwise use a region with a short fade-out.
- **Why:** store listings give a rounded length and a description. Files often start with 0.2 to 0.5 s of silence (it sounds late) or end at their loudest (it stops hard).
- **Evidence:** Tested in Studio.

### Prefer the licensed libraries for music and designed effects
- **Do:** for music, stingers and designed synth effects, search the Creator Store under `APMOfficial`, `ProSoundEffects` and the Roblox account first. Check each id through the store's listing (exists, free, verified creator, length) and then in Studio. Leave out anything titled like a famous song and anything from an unverified uploader.
- **Why:** they are free, need no upload or moderation wait, and are less likely to be pulled than an individual's upload.
- **Evidence:** Roblox docs, see `vault/roblox-docs/audio-permissions-and-creator-store.md`.

### Cues that can't be unfair
- **Do:** in a competitive mode, make new cues 2D and play each only for the player whose own screen shows the event. For anything 3D, write what it lets one player learn about another. A cosmetic's extra sounds are heard by its owner only. No looping alarms over the cues players read the fight by, and no music in a match unless the manager asks for it.
- **Do, for hidden or invisible players:** Roblox's default character sounds still play for them. On each client that mustn't hear the player, route those sounds to a local `SoundGroup` at volume 0, move the character's `AudioEmitter`s to an unused interaction group, and restore both afterwards. Stopping the sounds or setting `Volume` doesn't hold, because the default script rewrites both. Test with a second real client: bots have no default sounds.
- **Why:** in a competitive game, players listen for what others are doing. A hidden player who can be heard isn't hidden.
- **Evidence:** Tested in Studio.
- **Genres:** competitive and PvP.

### Session music: a rotation from ReplicatedFirst, under the clicks
- **Do:** play lobby music as a rotation of two or three full tracks with a 2 s crossfade (store tracks have endings, they are not loops). Start it from `ReplicatedFirst` so the loading screen and the lobby share one player. Start at a volume of about 0.12 against a click at 0.30, in its own group, with a control in settings. Vary which track plays first. Opening a window never restarts the track. Seasonal sets get their own dates.
- **Why:** the music carries on from loading to lobby without a restart, and clicks are still heard over it.
- **Evidence:** Tested in Studio. The volumes are starting points.
- **Genres:** any game with a lobby or hub.

### Menu sounds: one family, one sound per press
- **Do:** pick one family for the menus and name its roles once: open, close, hover, click, no, buy, reveal, coins. One sound per press, the sound of what the press did, never a click plus a result. Hover is the quietest sound in the game (about 0.12), at most one per 0.06 s, never on touch. Combat cues never go into menus. A buy sound plays when the server says yes. A count-up plays one sound at its start. At most three UI sounds at once.
- **Why:** two sounds on one press blur together. Signal handlers don't run in an order you can count on, so "one per press" has to be built in.
- **Evidence:** Tested in Studio, tuned by ear in one game.

### Walk every screen, not only the day's feature
- **Do:** when a feature gets sounds, list the screens next to it that share its controls (every hover, every claim, every picker) and cover them in the same pass. If you want to leave something silent that pays the player, ask the manager.
- **Why:** a claim button that is silent on one screen and rings on the next sounds like a bug, and a silent reward feels like no reward.
- **Evidence:** Tested in Studio, judged by ear in one game.

### Candidates by letter, then a numbered listening checklist
- **Do:** give the manager three candidates per slot, each described only by its source and what to listen for, on the listening page (`python scripts/listening_page.py <folder>`) or, for store ids, in a preloaded folder in the place. After wiring, give a numbered checklist of moments to trigger in the game and ask for an answer per row.
- **Why:** answering by letter is fast. A row-by-row listen finds things trigger checks can't: a coin sound that is too quiet, the same first track on every join, a song that changes after the volume was set to 0.
- **Evidence:** Tested in Studio with a folder in the place. The HTML page is newer and less tried.

### Make your own sounds with earshot (optional)
- **Do:** if you have earshot and the game needs a UI set, footsteps, props, pickups or an ambience bed, render them as one set or spec so they share a level, with 6 to 12 takes of anything repeated. Prefer its learned designs; avoid its invented jumps, punches and explosions. Measure each file, put three candidates per slot on the listening page, and upload only the manager's picks.
- **Why:** sounds you render yourself come as varied takes and can't be pulled from the store by someone else.
- **Evidence:** the tool's own README only, see `vault/roblox-docs/audio-tools-earshot-higgsfield.md`. Not yet used in a game by this kit's authors. Its author says its models don't predict how a person rates a sound.

## Open questions
- Which sounds matter most to how your game feels on a phone speaker? Record what the manager says after each playtest.
- May music from a generator or a subscription library ship in a Roblox game? The manager confirms the licence before anything is uploaded; until then it is for direction only.
- Is acoustic simulation live in published games, and what does a reverb cost on a weak phone?
- Should a new game start on audio objects (`AudioPlayer`, `Wire`) now that the docs call `Sound` discouraged? See `vault/roblox-docs/audio-api-objects-and-effects.md`.

## Sources
- The `roblox-audio` skill (`.agents/skills/roblox-audio/SKILL.md`)
- `vault/roblox-docs/audio-permissions-and-creator-store.md`
- `vault/roblox-docs/audio-api-objects-and-effects.md`
- `vault/roblox-docs/audio-tools-earshot-higgsfield.md`
- `vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`
- `vault/playbooks/quality-bar.md` (the Feel pass)
