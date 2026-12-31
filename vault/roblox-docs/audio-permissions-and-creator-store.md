# Audio: which sounds an experience can play, Creator Store audio, imports
Checked: 2026-11-20 (re-check by about 2027-02-20; Roblox changes audio rules often)
Sources:
- https://create.roblox.com/docs/audio/assets (Audio assets: Creator Store audio, imports, limits)
- https://create.roblox.com/docs/projects/assets/privacy (Asset privacy: Restricted vs Open Use, granting experiences)
- https://create.roblox.com/docs/production/creator-store (distributing audio on the Creator Store)
- https://create.roblox.com/docs/reference/engine/classes/Sound (Sound properties used below)
- Creator Store search, read through the public toolbox API on 2026-11-20 (see "Checking a candidate from outside Studio")

## Which audio an experience can play
- **Creator Store audio is the safe pool.** The docs describe the store's audio tab as free-to-use audio made by
  Roblox and the Roblox community, including licensed partner libraries (over 100,000 sound effects and tracks).
  Copy the id from the store (right-click > Copy Asset ID).
- **Two permission states.** Restricted: an experience can play the asset only after its owner grants that
  experience (or its creator) permission. Open Use: any experience can play it, with no permission check at load.
- **Restricted audio without permission is silent at runtime**, and the Output window shows a clickable error.
  So a wrong or private id is a silent sound plus a console error, never a crash.
- **Grants can't be taken back** once given to an experience.
- **Who uploads matters for keeping a sound.** Audio uploaded by another creator can be removed or made private
  later, and the game goes silent there. Only audio uploaded under the game owner's account (or group) with the
  rights to it is safe from that.

## Safest sources, in order
1. Uploaded by **Roblox** (creator "Roblox", user 1): e.g. the "Roblox GUI - ..." (2024), "RBLX UI ... (SFX)" (2022)
   and "Roblox_UI_..." (2023) interface sets.
2. Roblox's licensed partner libraries, published by the partners' verified accounts: **ProSoundEffects** (sound
   effects; the description lists the length as "Duration: N seconds") and **APMOfficial** (music and stingers).

3. Other verified creators' free store audio: usable while it stays public, but it can disappear.
4. Unverified uploads: avoid for anything the game depends on.

## Imports (uploading your own)
- You must hold the rights; Community Rules and Terms of Use apply; every upload is moderated.
- Under 20 MB and under 7 minutes; .mp3, .ogg, .wav or .flac; at most 48 kHz; mono or stereo (also 3.0, 5.1).
- Limits: 2,000 imports per 30 days for ID-verified accounts, 100 for unverified.
- Uploads are classified as sound effect or song; only original sound effects under 10 seconds can be distributed
  on the Creator Store by their creator.
- Uploaded audio starts private to the uploader; grant the experience (universe id) on the asset's Permissions page.
- Generated audio (for example Higgsfield): check that tool's licence for commercial use before uploading.

## Music
- **Same pool, same rules.** The docs say the free Creator Store audio includes over 100,000 sound effects and music tracks
  from partners. Restricted, removed
  or privated music is silent with an Output error, exactly as for sound effects.
- **Who publishes it.** The APM Music catalogue is under the verified account **APMOfficial** (descriptions end
  "Courtesy of APM Music" and give Duration, Genre, Library, Album). The Roblox account (user 1) itself has only a
  few music tracks (e.g. "Generic - Cloud Blitz", "Roblox_UI_Loop_Calm_Music"). **DistrokidOfficial** (verified) publishes independent artists' music distributed by DistroKid.
- **Uploading music:** same limits as other audio (under 20 MB, under 7 minutes); you must hold the rights;
  songs pass moderation and copyright checks; a creator's own songs **can't be distributed on the Creator Store**
  (only sound effects can). Eligible uploaded songs can show on the game's details page (a toggle on the asset's
  Configure page); the uploader must be ID verified and have accepted the Audio Terms of Use.
- **Looping:** the docs say nothing about it, and APM / DistroKid listings are full tracks with endings, not loops.
  Use `Sound.Looped` (hard cut at the end), `LoopRegion`, or a playlist with crossfades.
- **Store API for music:** `items/details` returns `asset.audioDetails` with `audioType` ("Music"), `artist`,
  `musicAlbum`, `musicGenre` and `tags`, plus `fiatProduct.isFree` / `published`.

## Sound properties worth knowing for UI and short cues
- `TimeLength` (read-only, after load) gives the exact length; `IsLoaded` / `Loaded` tell you when it's ready.
- `PlaybackRegionsEnabled` + `PlaybackRegion` (NumberRange) play only part of a file: the way to use one hit out of
  a ProSoundEffects file that holds several takes. `LoopRegion` is the looping counterpart.
- `SoundGroup` routes sounds through a group with its own volume: the way to give UI one master level.

## Checking a candidate from outside Studio
- The public endpoints `apis.roblox.com/toolbox-service/v2/assets:search?searchCategoryType=Audio&query=...`
  (add `&userId=1` for Roblox's own uploads) and `.../toolbox-service/v1/items/details?assetIds=...` return the
  name, creator, verified flag, `isFree` / `published`, tags, and a rounded `duration` in whole seconds (0 for very
  short files). Not documented as a public API: it may change. It proves an id exists and is listed free; it does
  not prove the game can load it. That proof is still `ContentProvider:PreloadAsync` in Studio.
