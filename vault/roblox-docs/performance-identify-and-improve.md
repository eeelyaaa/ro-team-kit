# Performance: identify and improve (MicroProfiler, Developer Console, memory, rendering)
Checked: 2026-11-28

Digest of the official Roblox docs pages "Identify performance issues" (create.roblox.com/docs/performance-optimization/identify)
and "Improve performance" (create.roblox.com/docs/performance-optimization/improve), read 2026-11-28. Re-check when older than a few months.

## Tools
- MicroProfiler: Ctrl+Alt+F6 (Cmd+Opt+F6). A frame over 16.67 ms is over budget; look for spikes. Client or server. Tag your own regions with `debug.profilebegin` / `debug.profileend`.
- Developer Console: F9. Memory tab (PlaceMemory: GraphicsMeshParts, GraphicsTexture, Sounds; also LuaHeap, InstanceCount, PlaceScriptMemory), Network, Server Jobs (Heartbeat "Steps Per Sec"; 60 is the cap), Server Stats (average data ping).
- Performance Stats bar Ctrl+Alt+F7; Debug Stats overlays Shift+Ctrl+F1..F5; Render Stats (draw calls) Shift+F2; Shift+F3 a client's data ping.
- Scene Analysis (Studio only): resource use by instance, client vs server. Network Simulation (Studio): latency, jitter, loss.
- Creator Dashboard Performance: client and server memory, client FPS, server heartbeat, crash rate (investigate above 2 to 3%).
- Server memory limit: 6.25 GiB + 100 MiB x the most connected players; keep under 50%.
- The pages give no mobile FPS, draw-call or triangle numbers: set your own budgets (see the `roblox-performance` skill).

## Improve
- Scripts: per-frame events (PreRender, PreSimulation, PostSimulation, PreAnimation, Heartbeat) only for work that needs every frame; spread big jobs with task.wait; Parallel Luau for heavy work that does not touch the DataModel; native codegen for CPU-bound server scripts.
- Rendering: instancing merges identical meshes (same mesh content and textures) into one draw call; reuse one asset id per mesh; RenderFidelity Automatic/Performance; Model.LevelOfDetail SLIM with streaming; turn CastShadow off on small or distant parts; avoid layered semi-transparent surfaces (overdraw); care with ParticleEmitter property churn.
- Physics: anchor static parts; adaptive timestep; CollisionFidelity Box/Hull where possible; CanCollide/CanTouch/CanQuery false where not needed (collision geometry still costs memory unless fidelity drops).
- Memory: streaming with smaller StreamingMinRadius / StreamingTargetRadius, Persistent used sparingly; textures about 512 px for most, under 256 for minor ones (memory scales with pixels); sprite sheets via ImageRectOffset/Size; disconnect connections; clear per-player tables; PlayerCharacterDestroyBehavior.
- NPCs: AnimationController instead of Humanoid for static NPCs, animate on the client, pool models instead of create/destroy, spawn only near players, Motor6D.Transform for procedural motion.
- Network: send only on change and at low rates, minimal payloads, visual effects and tweens on the client.
- Load: streaming, lean ReplicatedStorage/ReplicatedFirst, preload only essentials.
