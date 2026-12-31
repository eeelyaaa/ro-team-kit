# Authoring animations for Roblox with generators and a lab

**What this is:** a working method for making character animation clips in Roblox Studio: a lab area with rigs at the game's real scale, scripts that generate starting poses and baked clips, the Animation Editor's traps, publishing, a local preview plugin, and how clips and procedural motion stack. Use the parts you need: a game with one or two simple clips needs only sections 3 and 7.

- **Written:** 2026-11-11, from work in one game in development.
- **Tested in Studio:** hold and use clips for three held items, in first and third person, were generated, finished by hand, published and played. The smoothness numbers below were measured on lab rigs. Whether a clip looks good was judged by eye.
- **Not tested:** real players; R6; rigs other than the default R15; skinned meshes; the newer avatar joint option (this work used Motor6D joints); the plugin folder on Mac.
- **Not included:** the preview plugin and the generator scripts themselves. This guide describes them so you can have them written for your game.
- **Roblox docs:** the replication rule is documented (the owner's client plays animations on its own character and they replicate; the server plays them for everything else), see `vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`. How the editor behaves below is what was seen on one Studio version on Windows, not what is documented.
- **Check again when:** the Animation Editor's storage or publishing flow changes.

The first-person system these clips can play on is in `vault/reference/first-person-viewmodel.md`.

**Words used here:** a *rig* is a character model with joints. A *hold* is the looped pose of a character holding an item. *IK* (inverse kinematics) works out the arm joints from where the hand should be. A *viewmodel* is the pair of arms a first-person player sees.

## 1. A lab area

A dev-only area far from the playable map, built by a Studio script that creates only what is missing, so hand work inside it survives a re-run.

- **Rigs at the game's real scale.** One anchored rig per thing being animated. If the game plays a clip on a scaled model (a first-person viewmodel at 0.7, say), the lab rig is that model at that scale, holding the item at its scale on the same kind of joint. A pose saved on it is then exactly what the game plays. Build rigs from a default avatar description so every author gets the same body.
- **The held item joined by a Motor6D,** not a weld, so the editor lists it as a joint and the pose can place it in the hand.
- **A joint-free posed copy** beside each rig for static previews and screenshots. Edit mode cannot pose a rigged model (section 3), and a copy with no joints can be placed and photographed freely.
- **Camera markers.** For first-person work, a marker at each rig's eye with a frame a stud out showing the screen edges at the game's field of view and aspect ratio. A first-person pose is judged only through the eye. From the side it looks wrong and that does not matter.
- **A local mirror of the player.** In play, a local copy of the player's character standing in front of them, holding the same item, copying their aim and playing the third-person version of each action they trigger. Keys to place, hide and turn it. It lets one person watch third-person clips from first person.
- **Local triggers.** A way to pick the item and trigger each action with no game round and no server: a test use and a test refill, on every input kind the game supports.
- **Spawn choice.** A workspace attribute chooses whether a developer spawns in the lab or the game. Set every player's spawn explicitly either way; with none set, the engine picked between spawn points at random.

Remove the lab on live servers or keep it out of the published place.

## 2. Starting poses from a script

Posing a two-handed hold from the default pose by gizmo is slow. A Studio script can write a usable starting pose, which a person then finishes.

- **Inputs per item:** where the item's handle sits relative to the torso (or, for first person, relative to the camera, with angles), where the off hand touches the item, and a pole direction for each elbow.
- **Solve two-bone IK** for each arm: shoulder to elbow to hand, with the pole vector choosing which way the elbow points.
- **Write a `KeyframeSequence`:** one Keyframe holding a Pose tree that follows the rig's joint hierarchy from the root part down. Parts on the way that the clip does not move are containers with weight 0. Save it where the editor looks (section 3) under the name the game looks up.
- **A rebuild flag** regenerates the clip and keeps the previous one under an `_old` name. A second flag limits the run to one item, so other items' hand-finished clips are left alone.
- **First person:** lean the hidden upper body well forward (38 to 42 degrees worked for default R15 arms) so the short arms reach an item held in front of the camera and the shoulders drop off screen. The torso is invisible in first person, so the hunch never shows.

Then open the Animation Editor, finish by hand, and save under the same name.

## 3. The Animation Editor

- **Where clips are stored.** The editor loads and saves in the rig's `AnimSaves` folder. The newer editor offers to migrate clips to a server-side store (a folder in ServerStorage with an entry per rig pointing at it). Both work. "Load" greyed out means no clips where it is looking.
- **What migration means for clients.** Clients cannot read ServerStorage. If the game plays lab clips in Studio on the client, a server script must copy migrated clips back into the rigs when the game starts, before anything looks them up. Pick one store for a project and make the generators read and write there; a clip left in the other store can shadow the edited one.
- **The frame grid.** Key times must sit on the editor's grid (1/30 s). A key at an off-grid time cannot be dragged. Generators snap every time to the grid.
- **The autosave trap.** The editor keeps an "Automatic Save" clip. Publishing while that is the loaded clip publishes the autosave, not your work. Check the clip name at the top of the editor before publishing. Autosave and `_old` clips can be deleted.
- **Moving rigged parts drags the rig.** In edit mode, moving a part that is joined into a rig moves the whole assembly. Pose through the editor's joints, or use the joint-free copy.
- **Type values for awkward joints.** When a joint sits at the camera its gizmo is huge; typing numbers in the track list is easier.

## 4. Generated clips

For a multi-step action (a swing with a follow-through, a cast, a pour), a generator beats hand keying for the first version.

**Waypoint keys.** Describe the motion per item as a short list of keys: time as a share of the clip, where the off hand goes, what the item does (roll, tilt, an offset in camera space), and the state of any moving part. The generator builds from the saved hold, so the clip starts and ends on it.

**Bake one keyframe per frame.** Run smooth curves through the waypoints (Hermite with Catmull-Rom tangents over the key times, flat at both ends), solve IK at every frame, and write a keyframe at every frame with linear interpolation between. Use monotone tangents for blend weights so they never overshoot. Sparse keys with ease-in-out on each looked jumpy: the motion stopped at every key, and the editor's joint-by-joint blend swung the hand through odd arcs between IK poses. Measured mean hand acceleration fell from 37 to 17 studs/s^2 on one clip and from 124 to 39 on another.

**Continuity for elbows.** The elbow's side comes from the pole vector projected onto the plane across the arm. When the arm swings until it nearly lines up with the pole, the projection passes through zero and the elbow jumps to the other side in one frame (measured: 116 degrees in one frame). Three fixes together:
1. Keep the bend direction continuous: each frame leans mostly (70 %) on the previous frame's bend.
2. Choose poles that stay off the arm's line through the whole move, blending to a different pole where the arm would cross it.
3. Turn the hand only part of the way toward a target orientation that would force a large roll.

**Continuity for forearm roll.** The forearm's roll follows the hand's facing, which can also pass near the forearm's own line and wobble. Keep it continuous the same way.

**The other arm.** The arm that holds the item moves too: in and down while the item is worked, a dip on a pull, a bump when something seats, a small overshoot on the way home. Do not replace a hand-posed arm with an IK solution, because IK cannot always reproduce a hand-made pose and the clip pops at its ends. Bend the authored arm instead: change the elbow's bend about its own hinge for the new reach, then swing about the shoulder. An earlier method that added the difference of two IK solutions onto the authored joints turned each joint 40 to 50 degrees on a hand-posed hold.

**Reach.** If the off hand cannot reach its target from a hold, lean or shift the hidden upper body toward it and re-bend the holding arm so the item stays put. Moving the item itself far toward the camera swung its back end through the eye. Do not send a hand to an out-of-reach point just before a long move; the clamped arm kinks.

**What the generator should report.** Hand misses (distance from hand to target at each key), the holding arm's reach, the biggest per-frame turn of any joint, and how far the item turns from the hold. A flip or spin shows as one large number among small ones. A debug flag prints the bend per frame.

**Snappy on purpose.** A tap or an impact should stay sharp. Do not smooth everything.

Small fixes can go straight onto the baked frames (select a range of keys and move them together). Larger changes go into the key list, then regenerate.

## 5. Regenerating after a hold is re-posed

A generated clip is built from the saved hold. After anyone re-poses a hold, regenerate that item's clips, first and third person, or they start and end on the old pose.

- Regenerate one item at a time with the item filter and the rebuild flag.
- The previous clip is kept as `_old`. Compare, then delete it.
- Hand fixes made on the old baked frames are lost. Note them before regenerating, or move them into the key list.

## 6. Moving parts as their own Motor6Ds

Anything that moves relative to the held item (a lid, a button, a pump, a lever) is its own part, joined to the item's handle by a Motor6D named after what it is. The model's setup script builds the joint with the part's origin at its hinge or seat.

- The Animation Editor then shows it as a track under the handle, and the Animator drives it from the clip.
- A part merged into the body mesh can never be animated. Split it in the model before export (`vault/reference/blender-to-roblox-pipeline.md` section 7).
- A part that rides in a hand for part of a clip is animated so its pose follows the hand over those frames.
- Keep dropped parts' travel short. They are seen only in first person, and the lab rig shows the whole path.

## 7. Playing unpublished clips, publishing, verifying

**In Studio, play the lab copy.** `KeyframeSequenceProvider:RegisterKeyframeSequence` gives a temporary id for a KeyframeSequence. It works in Studio only, and on the client too. With it, a save in the editor is enough to test in play; no publish is needed per try. Add an attribute that switches to the published ids in Studio, for checking the live path.

**Publishing.** An upload needs the manager's approval of that item first. Then:
- A new clip: publish, put the id in config, verify it loads with `ContentProvider:PreloadAsync` and read the status.
- An edited clip: publish over the existing asset so the id stays and config does not change.
- Never guess or recall an id. Record each in the project's asset list with its source.

**Playback details.**
- Stretch the clip to the gameplay time in code: `track:AdjustSpeed(track.Length / actionTime)`. Clip length and game timing then stay independent. A freshly loaded asset reports a length of 0 for a moment, so set the speed once the length is known.
- Cancel the clip when the action is cancelled (an item switch, leaving the activity).
- Look clips up by exact name. Fix the naming scheme early (one name per item for the outside hold, the first-person hold, each action).

## 8. A local preview plugin

**What it is for.** While posing in the Animation Editor, the main viewport is orbiting the rig. A first-person pose can only be judged from the eye. A local plugin opens a dock window with a live pane per rig showing the view through that rig's eye marker, with a crosshair, so the author sees the real framing while editing from any angle. A button snaps the Studio camera to an eye. Several panes side by side compare items.

**How it reads joints in edit mode.** It copies each rig's visible parts into a ViewportFrame and, every Heartbeat, walks the joints from the root computing each part's CFrame itself:
- A Motor6D with a non-identity `Transform` (what the editor writes while posing) is applied as `C0 * Transform * C1:Inverse()`.
- Any other joint keeps its stored offset.

It has to do this because in edit mode a script-set or editor-set `Transform` does not move the parts' CFrames (measured). Reading part positions shows the rest pose.

A rig the editor is not posing shows its saved clip's first keyframe instead, with each pose's translation multiplied by the model's `GetScale()`. The Animator scales pose translations by the model's scale and clips are stored at full size; the editor's live Transforms are already scaled.

**Installing.** A local plugin is one file copied into Studio's local plugins folder on each machine (`%LOCALAPPDATA%\Roblox\Plugins` on Windows; the Mac folder was not tested). Re-copy after every edit and restart Studio. Keep the source in the game repo's tools folder. It is per-game code; write a new one for a new game.

## 9. Layers

Three layers stack, and each has one owner:

1. **Hold clip,** looped, `Action` priority.
2. **Action clips** (take out, use, refill), not looped, a higher priority (`Action2`) so they play over the hold and return to it.
3. **Procedural motion** in code, on top of both: springs that move the whole model (sway, bob, kicks), and joint offsets written into `C0` (aim tilt, body kicks).

What goes where: a fixed sequence of poses is a clip. Anything that reacts to live input or must hit an exact size at any frame rate is a spring (`vault/reference/first-person-viewmodel.md` section 9). A short item switch (lower, swap at the bottom, raise) worked as a small procedural state machine with no clip; keep its total equal to the gameplay lockout so the item arrives exactly when it can be used.

## 10. Body locomotion for bodies without Humanoid states

Scripted bodies (NPCs with the default animate script removed) have no Humanoid state to drive walk and jump. A client module can animate them from what they actually do:

- **Speed and direction** from the root's positions over a short window (0.15 s). Positions arrive in network steps, so a per-frame difference jitters.
- **Airborne** from a ray down to where the feet should be, with some slack.
- **Blend** walk into run between two speeds, and set each cycle's playback speed to ground speed over the cycle's authored speed, so feet do not skate. Moving mostly backwards plays the cycle in reverse.
- **Strafing:** turn the hips toward the motion up to a limit and turn the waist back by the same amount, so the chest stays on the aim. Route it through the module that owns the waist joint.

Measured on a scripted test body: cycles within about 10 % of matched speed, chest within about 5 degrees of the aim while strafing. A test body must start at floor height plus hip height plus half the root, or it reads as falling forever.

## 11. Checklist for adding a new animated item

1. Model and setup: moving parts as Motor6Ds under the handle, named for what they are.
2. Lab: add the item's rigs (outside view and, if first person, a rig at viewmodel scale with its camera marker) and its trigger in the lab's picker.
3. Outside hold: generator entry, finish in the editor, publish, id in config.
4. First-person hold: generator entry, finish through the eye view, publish, id in config.
5. Procedural values (kick, weight) in config, tuned with dry triggers; the manager judges feel.
6. Action clips: key list (copy the closest item's), generate, read the report, check in the lab at real speed and slowed down, finish by hand, publish, id in config.
7. Sounds: ask the manager for ids, verify each loads, time them against the clip. An agent cannot hear; the manager listens.
8. Verify every id with `PreloadAsync`; record them in the asset list.
9. Look at it on screen, on every input kind the game supports.
10. Update the project's list of animations, and its asset gallery if it has one.

## 12. Measuring motion instead of eyeballing it

An agent cannot see motion and screenshots are about a second apart, so turn motion into numbers.

- **Forward kinematics over the clip in edit mode.** Walk the rig's Motor6Ds from the root for each keyframe, applying each pose (translation times the model's `GetScale()`), and record where the hands and the item are at every frame.
- **Acceleration of the hand** across frames, in studs/s^2: mean and peak. A jumpy clip has a high mean. Intended snaps show as a few known peaks.
- **Biggest turn per frame** of each joint. A flip is one frame far above the rest (116 degrees against a normal maximum under 30).
- **Distance from hand to target** at the keys: is the hand actually on the thing it is meant to hold.
- **In play:** the client's debug report gives joint chains and peaks at runtime. Measure only after the track has fully blended in (`track.WeightCurrent >= 0.99`).
- **Slow motion for screenshots.** A workspace attribute that stretches an action to many seconds lets you capture it frame by frame. Remove the attribute afterwards.

Numbers show smoothness, reach and flips. Whether the motion looks good is still the manager's call.
