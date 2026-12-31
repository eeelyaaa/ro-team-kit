# Audio objects: players, emitters, listeners, wires, effects, acoustic simulation, text-to-speech
Checked: 2026-11-25 (re-check by about 2027-02-25)
Sources:
- https://create.roblox.com/docs/audio/objects (Audio objects)
- https://create.roblox.com/docs/audio/effects (Audio effects)
- https://create.roblox.com/docs/reference/engine/classes/AudioEmitter
- https://create.roblox.com/docs/reference/engine/classes/SoundService
- Companion digest: `audio-permissions-and-creator-store.md` (which ids a game may play, uploads)

## Key facts
- **The docs now call `Sound`, `SoundGroup` and `SoundEffect` "discouraged in favor of" audio objects.** They still
  work. New games should start on audio objects; an existing game moves only when the manager asks.
- **The pieces.** `AudioPlayer` loads and plays an asset id. `AudioEmitter` is a speaker in the 3D world (its
  parent's position is where the sound comes from). `AudioListener` is a microphone in the world. `AudioDeviceOutput`
  is the player's real speakers. A `Wire` carries a stream from `SourceInstance` to `TargetInstance`.
- **2D sound** (UI, music, stingers): `AudioPlayer` -> `Wire` -> `AudioDeviceOutput`.
- **3D sound**: `AudioPlayer` -> `Wire` -> `AudioEmitter` (under the part), and `AudioListener` -> `Wire` ->
  `AudioDeviceOutput`. `SoundService.ListenerLocation` set to `Character` or `Camera` makes the engine create the
  listener and the device output at runtime; `None` leaves it to a script; `Default` puts one on the camera only in
  experiences with voice chat.
- **Distance and direction.** `AudioEmitter.DistanceAttenuation` is a volume-over-distance curve
  (`SetDistanceAttenuation()`); `DistanceAttenuationMode` offers presets; `AngleAttenuation` makes an emitter
  directional. An emitter is heard only by listeners that share its `AudioInteractionGroup`.
- **Effects sit on the wire path**, each its own instance: `AudioEqualizer`, `AudioCompressor`, `AudioReverb`,
  `AudioChorus`, `AudioDistortion`, `AudioEcho`, `AudioFlanger`, `AudioPitchShifter`, `AudioTremolo`, `AudioFader`
  (a volume stage: the mix-group replacement for `SoundGroup`), `AudioAnalyzer` (reads `PeakLevel` and `RmsLevel`).
  The docs' examples: an equalizer to muffle rain heard indoors, a compressor to cap a sound's top level, a reverb
  for interiors.
- **Acoustic simulation.** With `SoundService.AcousticSimulationEnabled`, `AudioEmitter.AcousticSimulationEnabled`
  and `AudioListener.AcousticSimulationEnabled` all true, the engine applies occlusion (muffled through walls),
  diffraction (bending around corners) and reverberation from the map's geometry by itself. The emitter property
  only shows in the Properties window once the SoundService switch is on. Announced as a Studio beta in 2025
  (DevForum); check in Studio that it is on for published games before a design depends on it.
- **Text-to-speech is built in**: `AudioTextToSpeech` with a list of voice ids, 2D or 3D, wired like a player. A
  line used many times can be baked into an asset with `AssetService:CreateAssetAsync()`. All text must follow the
  Community Standards.
- **Trigger** with `AudioPlayer:Play()` from a script.

## Gotchas
- An `AudioPlayer` wired to nothing that reaches an `AudioDeviceOutput` is silent. That is also the trick for
  measuring a file without playing it aloud: wire it only into an `AudioAnalyzer` and read its levels.
- Decide what can be heard through walls; default character sounds (`RbxCharacterSounds`: footsteps, jump, land) still
  play for hidden characters. (Tested in Studio.)
- Each effect instance costs CPU on a phone: one reverb for a room, not one per sound. Common advice, not measured.

## Example patterns
- **Mix groups:** every 2D player wires into one of a few `AudioFader`s (`UI`, `Gameplay`, `Music`, `Ambience`),
  and those wire into the device output. A settings slider moves one fader.
- **A room's ambience:** one looping bed per zone, 2D, crossfaded by which zone the player is in, with two or three
  3D point sources (a fountain, a machine, a fire) on emitters so the place has direction.
- **Ducking:** drop the `Music` fader to about half while a stinger or a voice line plays, then bring it back.
