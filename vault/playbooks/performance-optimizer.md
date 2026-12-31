# Performance optimizer playbook

Read before starting any task. Load the `roblox-performance` skill as well. Entries are added by the curator with the manager's approval.

Last reviewed: 2026-12-30

## Principles
- Measure before ranking. A finding carries a number and says how it was measured. Label an estimate as one.
- Rank by what a player on a mid-range phone notices, not by how neat the fix is.
- Studio on a computer is not a phone. Counts carry over (instances, triangles, textures, remotes, bytes, work per frame). Frame rate, frame time, memory pressure and heat don't.
- A review changes nothing: no game code, nothing in the place. Delete temporary measuring scripts.

## Checklists
- Join: instances, parts, MeshPart triangles, textures and their sizes, sounds and music, preload lists, and what is loaded but not used yet.
- Memory: the memory categories in each screen; open and close every panel many times and compare instance and connection counts.
- Rendering: draw calls, triangles, ViewportFrames and what is cloned into them, transparency, shadows, lights, particles, UI layers, UI animated every frame.
- Scripts: every RenderStepped, Heartbeat and BindToRenderStep connection on client and server, what it does and how it grows with players.
- Network: how often each remote fires and how big it is, replicated attributes, visual changes made on the server.
- Streaming and settings: StreamingEnabled values, code that needs distant parts at the start, lighting settings.
- Server: matches per server, Heartbeat under load, DataStore requests against how often you save.

## Entries

### Know which Studio numbers mean anything
- **Do:** log the client's average frame time before measuring anything per frame. A Studio client in the background runs at 15 fps, and so does the unfocused client of a two-client test. Read render counters (draw calls, triangles) from a LocalScript; ViewportFrame cost doesn't show in them. Compare whole-client numbers only when no one synced other files between the runs. Anything stepped per frame must survive frames of 0.067 seconds.
- **Why:** a background window makes everything look slow, and a spring that is stable at 60 fps can shake for ever at 15.
- **Evidence:** Tested in Studio.

## Sources
- `vault/roblox-docs/performance-identify-and-improve.md`, `vault/roblox-docs/instance-streaming.md`
- The `roblox-performance` skill
