---
name: roblox-audio
description: "Use when adding, sourcing, making, mixing, or checking sound in a Roblox game: UI sounds, gameplay feedback, footsteps and foley, ambience and environment beds, music, stingers, voice."
when_to_use: "Also when a game is silent or sounds cheap, when picking Creator Store audio, making sounds with earshot or Higgsfield if installed, trimming or levelling a file, wiring Sound or AudioPlayer objects, mix groups and volume settings, and when verifying audio without being able to hear it."
last_reviewed: 2026-11-25
sources:
  - https://create.roblox.com/docs/audio/objects
  - https://create.roblox.com/docs/audio/effects
  - https://create.roblox.com/docs/audio/assets
  - https://github.com/Leonxlnx/earshot
  - vault/roblox-docs/audio-permissions-and-creator-store.md
  - vault/roblox-docs/audio-api-objects-and-effects.md
  - vault/roblox-docs/audio-tools-earshot-higgsfield.md
---

# Roblox audio

Agents can't hear. Everything here is built around that: measure what can be measured, describe the rest by its
source, and give the manager a fast way to listen and pick. Never write that something "sounds good".

## The order of work
1. **Sound map before any sound.** List every event a player sees, from the code and the UI. For each: has a sound,
   needs one, or stays silent on purpose with the reason. Rank must-have or nice-to-have. Template:
   `vault/templates/sound-map.md`.
2. **Families.** Group the events into three to five families (UI, gameplay, rewards, ambience, music) and give
   each one source and one character, so a click and a purchase sound like the same game.
3. **Reuse first.** One sound at another speed or volume covers a related event (confirm = click at speed 0.9).
4. **Source** each new sound (table below). Three candidates per slot, never one.
5. **Measure** every candidate file: length, lead silence, where the peak is, whether the tail is cut, loudness.
6. **Listening page** for the manager: `python scripts/listening_page.py <folder>`. They pick A, B or C per slot.
7. **Upload** the picks, grant the experience, record ids in `team/assets.md`.
8. **Wire** through one sound module and mix groups. **Verify** triggers in play mode.

## Which source
earshot and Higgsfield are optional tools. Without them, use the Creator Store for everything; never block on them.

| Need | First choice | Why |
|---|---|---|
| Music, stingers, jingles | Creator Store: `APMOfficial`, Roblox's own tracks | Licensed, free, no upload |
| Weapons, sci-fi, designed synth effects | Creator Store: `ProSoundEffects` | Same |
| UI set (click, hover, open, close, success, error) | earshot `make --set ui` with one theme, or Roblox's "RBLX UI" / "Roblox GUI" sets | One family, one level |
| Footsteps, doors, props, pickups, impacts of real things | earshot learned designs, 6 to 12 takes each | Ours once uploaded; varied takes |
| Ambience beds (fire, rain, shore, forest, cafe, street) | earshot, seamless loop, 20 to 60 s | Loops without a seam |
| Coins, level up, fanfare | earshot tonal figures in the game's theme, or the store | |
| Music made to order, recorded effects earshot lacks, voices | Higgsfield (`elevenlabs_music_v2_5`, Epidemic Sound search, `seed_audio`) | Costs money: ask first. The manager confirms the licence before anything ships |
| A spoken line | Roblox `AudioTextToSpeech`, or Higgsfield | |

Details, limits and install: `vault/roblox-docs/audio-tools-earshot-higgsfield.md`.

## earshot in one screen (if installed)
```
earshot make "a footstep on gravel, eight variations" -o out/step.ogg     # one design, several takes
earshot make --spec sounds.json -o out/                                    # the whole game's list, one level
earshot make --set ui -o out/ui --format ogg                               # 17 interface sounds as a family
earshot make "rain on a tin roof" -o out/rain.ogg --dur 40                 # a seamless ambience loop
earshot build "a crowd cheering in a stadium" -o out/crowd.wav --part "..."  # what the catalogue lacks
earshot sounds --search door                                               # what exists
earshot measure out/step_1.ogg                                             # LUFS, peak, envelope; no model
earshot match out/step_1.ogg "a footstep on gravel"                        # needs the listen extra
```
- Name the thing, the job or the sound first; then feelings and numbers. Moods alone are read badly.
- Read the answer line: design chosen, length, `peak at`, LUFS, `clean` or what the check found, and any
  `not followed` / `nearest sound it has` line. A "nearest" answer is not the sound that was asked for.
- Its invented jumps, punches, explosions and game hits were judged poor by its own author: name a learned design
  (`earshot sounds`) or use the Creator Store for those.
- It makes no music and no speech.
- A spec entry: `{"name": "coin", "want": "coin pickup, bright", "n": 6}`; fields `name, want, sound, recipe,
  pitch, dur, voice, material, seed, n, axes, lufs, events, loop`.

## Measuring without ears
| Question | How |
|---|---|
| A file on disk: length, lead silence, peak time, cut tail, loudness | `earshot measure FILE` |
| Is it the kind of sound asked for | `earshot match FILE "words"` (hint for a single sound; never taste) |
| A Creator Store id: where the sound is inside the file | The envelope probe in Studio edit mode: `AudioPlayer` wired only into an `AudioAnalyzer`, read `PeakLevel` / `RmsLevel` per Heartbeat at `PlaybackSpeed` 0.25 |
| Does the id exist, is it free, who published it, how long | Toolbox `items/details` (see `audio-permissions-and-creator-store.md`) |
| Does the game load it | `ContentProvider:PreloadAsync` in Studio. The only proof |
| Does it fire once, at the right moment, and stop when cancelled | A play-mode script that counts plays per event |

Measuring finds what listings do not say: half a second of lead silence (the sound lands late
against its animation), files that end at full level (an audible hard stop), "multi-take" files that are
one hit. Measure before proposing a file for a timed moment.

## Fitting a sound to its moment
- **Lead silence:** trim it (`PlaybackRegion`, or re-render), or the sound trails the action.
- **Too long:** cut at a natural phrase end if there is one; otherwise a region plus a short fade-out. A region cut
  while the sound still rings needs the fade.
- **Longer than the action:** change `PlaybackSpeed` rather than the action, unless the manager says otherwise.
- **Repeats:** never the same file twice in a row for footsteps, hits, coins. Rotate takes; vary pitch by a few
  percent.
- **Full tracks are not loops.** Store music has an ending: play a rotation with a 2 s crossfade instead of
  `Looped`.

## Mix
- **Groups:** `UI`, `Gameplay`, `Music`, `Ambience` (`SoundGroup`s, or `AudioFader`s on the audio-object path).
  Every sound belongs to one. Settings get at least a music and an effects control.
- **Starting levels** (measured in one game and tuned by ear, `Sound.Volume`): main action 0.55, reward 0.5,
  stinger 0.6, UI click 0.30, hover 0.12, ambience point source 0.15, music 0.12. A click must be heard over the
  music.
- **Files at one loudness** before upload (earshot sets do this) so the in-game volume numbers mean something.
- **Never stack:** sequence result-screen sounds one at a time; duck music to half under a stinger or a voice.
- **Play on change, not on every state broadcast.** A state sent several times a phase replays the sound.
- **One sound per press. Hover never on touch. UI is 2D.**

## Environment
- A place gets one bed (2D, looped, per zone, crossfaded on zone change) plus two or three 3D point sources so it
  has direction. Then the real sound of things the player sees moving.
- Acoustic simulation (occlusion, diffraction, reverb from geometry) exists on `AudioEmitter` / `AudioListener` /
  `SoundService`; see `audio-api-objects-and-effects.md`. Confirm it is live before a design leans on it.
- New games start on audio objects (`AudioPlayer`, `Wire`, `AudioEmitter`); the docs call `Sound` discouraged.
- Session-long music lives in `ReplicatedFirst` (a module plus a tiny starter script) so the loading screen and the
  menu share one player and the track never restarts.

## Hidden sound and silence
- Decide what can be heard through walls; default character sounds still play for hidden characters.
- Silence is a choice: states (not events), things that happen constantly, held presses, and a third sound inside
  two seconds stay silent. Write the reason in the sound map.

## Permissions and uploads
- Creator Store audio from Roblox, ProSoundEffects, APMOfficial: free to play, can vanish if pulled.
- Uploaded audio starts private: grant the experience on the asset's Permissions page, or it is silent with an
  Output error. Under 20 MB, under 7 minutes; .mp3 .ogg .wav .flac; every upload is moderated.
- Record every id in `team/assets.md` with its source, licence and who uploaded it. Never guess an id.

## Report
Say what was measured, what was verified in Studio, and what only the manager can judge, with the listening page's
path. Until they have listened, the sound is `UNVERIFIED` for how it sounds.
