# Audio tools (optional): earshot (sound effects and listening) and Higgsfield (music, voice)
Checked: 2026-11-25 (re-check by about 2027-02-25; earshot is new and changes often)
Sources:
- https://github.com/Leonxlnx/earshot (README, `skills/earshot/SKILL.md`, `docs/LIMITS.md`; version 1.0, last push 2026-11-22, MIT)
- Higgsfield MCP `models_explore(type: "audio")` and the tool descriptions, read 2026-11-25
- `vault/roblox-docs/audio-permissions-and-creator-store.md` (what Roblox accepts)

Not a Roblox doc. Both tools are optional: without them, sounds come from the Creator Store. What is said here about
sound quality is from earshot's own README, not measured. Try it, and write what happened in `team/lessons.md`.

## What earshot is
A toolkit that lets an agent make and inspect sound without hearing it. It runs on the computer's CPU as a command
line, a Python package and an MCP server. Two halves:

- **Making** (`earshot make`, `make --set`, `build`): sound effects and ambience rendered in code from a catalogue of
  922 designs. No model, no network, a few seconds per sound.
- **Listening** (`measure`, `describe`, `match`, `rank`, `find`, `ab`, `timeline`): what a sound file contains, in
  words and numbers. `measure` needs no model. The rest need two open models (about 1.1 GB download, 2.2 GB on disk).

Everything it renders belongs to whoever rendered it: any use, commercial too, no credit. Its learned sounds come
from public-domain (CC0) recordings.

## What it makes well, and what it doesn't (its own README)
| Kind | Verdict in its README | Use for |
|---|---|---|
| Learned real things: footsteps on many surfaces, doors, switches, glass, water, metal, animals, street and kitchen sounds (309 designs) | Judged as good as the recordings | Foley, footsteps, props, pickups made of real things |
| Ambience beds: fire, shore, rain on surfaces, crickets, brook, cafe, street, forest (43; seamless loops) | Learned ones passed | Environment beds for a map |
| Interface set `ui` (17: taps, toggles, open, close, success, error), themes for one voice | Measured, not yet judged by a person | Menu sounds as one family |
| Tonal figures on an instrument: coin, success, level up, fanfare (45) | Soft tonal figures passed | Rewards, jingles |
| Chip sound (`arcade` set, 16) | Passed | Retro or arcade games |
| Invented real things: its own jumps, punches, explosions, game hits | **Failed** when judged by ear | Avoid; name a learned design instead |
| Music | **It does not make music.** Three short loops only | Use the Creator Store |
| Speech, singing, melodies | Not made | Roblox text-to-speech or Higgsfield |

- A set shares one level: every one-shot within 2.5 dB of the quietest. One-shots peak at -1 dBFS, at most -14 LUFS;
  ambience beds -22 LUFS; music loops -16.
- Ask for the thing, the job or the sound first, then feelings and numbers: "a footstep on gravel", "coin pickup,
  8-bit", "a much bigger, darker whoosh, 400 ms". A mood alone is understood badly.
- Anything the player repeats needs 6 to 12 takes (`--n 8`), made in one set so they share a level.
- Several sounds that belong together are ONE call (`make --set` or `make --spec file.json`), never a loop of `make`.
- The `game` set (22) has invented jump, land, hit, explosion and door: replace them in the spec with learned designs.
- When the catalogue has no such thing the answer says so and `earshot build` makes it from recorded parts. Builds
  work for textures of many similar events (a swarm, a campfire, a crowd of hoofbeats), not for everything.
- `earshot sounds --search WORD` lists designs. The site plays all 922: https://leonxlnx.github.io/earshot-site/
- Formats: wav and flac need nothing; ogg and mp3 need ffmpeg. Roblox takes .mp3, .ogg, .wav, .flac.

## What its listening can and can't tell us
- **Trust:** loudness (LUFS, true peak), length, where the loudest moment is, lead silence, a cut tail, clipping,
  and "is this the kind of sound I asked for" on a single sound (`match`: a "strong" verdict was the right kind of
  sound 98 % of the time on its test set).
- **Hints only:** tags inside a busy mix, genre, mood.
- **Never:** taste, emotion, whether it is fun, licences. Its README says its own models did not predict how a
  person rated its sounds. The manager's ear stays the judge.
- It reads files. A Creator Store id is not a file: for store audio, measure inside Studio by wiring an `AudioPlayer` only into an `AudioAnalyzer` (see `audio-api-objects-and-effects.md`).

## Install
Needs Python 3.10 or newer and ffmpeg. **`measure` needs ffmpeg too**, not only ogg and mp3 output: without it on
PATH it fails with "FileNotFoundError". On Windows, winget puts ffmpeg on PATH for new terminals only.
On Windows, `scripts/setup_audio.ps1` installs it into `.venv-audio/`; `scripts/doctor.sh` reports it. Call it as
`.venv-audio/Scripts/python.exe -m earshot ...` (macOS: `.venv-audio/bin/python`).

| Step | Size | Gives |
|---|---|---|
| Python 3.12 and ffmpeg | about 150 MB | the base |
| `pip install "earshot[mcp,measure] @ git+https://github.com/Leonxlnx/earshot"` | about 350 MB | making, sets, builds without ears, `measure`, the MCP server |
| the `listen` extra plus `earshot doctor --fetch` | about 3 GB on disk | `describe`, `match`, `rank`, `find`, the ears of `build` |

Install from GitHub: the name `earshot` on PyPI is a different project.

To use it as an MCP server (optional; the command line works without it), register the command
`<this folder>/.venv-audio/Scripts/python -m earshot mcp` in your AI tool, then start a new session.

## Higgsfield audio (only if you have it; costs money)
| Need | Tool or model | Notes |
|---|---|---|
| Music: lobby loops, stingers, themes | `generate_audio` with `elevenlabs_music_v2_5` (3 to 600 s, `force_instrumental`, up to 4 variations) | The description also names `suno_music` when the catalogue exposes it; it was not in the list on 2026-11-25 |
| A recorded sound effect earshot lacks | `search_sound_effects` (Epidemic Sound catalogue), `preview_sound_effect`, `download_sound_effect` | Download only what will be used |
| Announcer or character voice | `seed_audio` (default), `elevenlabs_v4` | Roblox also has built-in text-to-speech (`audio-api-objects-and-effects.md`) |
| Splitting a track | `separate_stems` | For a music bed without its drums, for example |
| Price | `estimate_audio_cost` before every generation | Say the cost and ask the manager first |

`mirelo_text_to_audio`, `sonilo_music` and `inworld_text_to_speech` are marked "game pipeline only" by Higgsfield:
don't use them for standalone audio.

**Licence, not settled.** Whether Higgsfield-generated music and Epidemic Sound downloads may ship inside a Roblox
game was not checked against their terms. Until the manager has confirmed it, use them for listening and direction
only, and ship music from the Creator Store's licensed libraries. Roblox's rule for any upload: you must hold the
rights.

## Which source for which sound
1. **Creator Store, licensed libraries** (Roblox, ProSoundEffects, APMOfficial): free, no upload, no moderation wait.
   First choice for music and stingers, and for weapon or sci-fi sound design. Can be pulled by its owner.
2. **earshot**: yours for good once uploaded under the manager's account. First choice for UI sets, foley,
   footsteps, pickups, ambience beds, and for many takes of one sound. Needs an upload and moderation per file.
3. **Higgsfield** (if you have it): music made to order and recorded effects, once the licence question is settled.
4. **Roblox built-in**: default character sounds, text-to-speech voices.

## Gotchas
- An uploaded sound starts private: grant the experience on the asset's Permissions page or it is silent in game.
- ID-verified accounts get 2,000 audio imports per 30 days per the English audio page (other language versions of
  the Open Cloud guide say 100): check the manager's quota in the Creator Dashboard before a batch of many takes.
- Uploading through Open Cloud (`x-api-key`, asset type Audio) is documented, but an API key is the manager's to
  create and hold. Without one, upload through Studio's Asset Manager.
