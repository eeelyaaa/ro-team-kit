# First-person viewmodel system

**What this is:** how to build first-person arms and a held item in Roblox (the "viewmodel"): the two hold animations, the copy of the character pinned to the camera, aim tilt, spring-driven motion and kicks, and the faults measured on the way. It suits any first-person game with something in the player's hands: a tool, a torch, a camera.

- **Written:** 2026-11-11, from one first-person game in development.
- **Tested in Studio:** sections 3 to 9 and 11 were built and measured in play tests, with the client reporting its numbers. The feel values were tuned by eye in one game.
- **Not tested:** real players; phones (the frame cost of the extra character copy was not measured); R6; the newer avatar joint option (next line); avatars with unusual body packages beyond a few; the pitch remote on a bad connection.
- **Needs R15 with Motor6D joints.** `StarterPlayer.AvatarJointUpgrade` was set to Disabled. With it on, avatars use `AnimationConstraint` instead of `Motor6D`, and several steps here (writing `C0`, rebuilding joints from rig attachments) may not apply.
- **One conflict with the Roblox docs:** their performance guide says to write procedural joint offsets to `Motor6D.Transform`, not to `C0` or `C1`. This guide writes `C0`, because `Transform` arrived a frame late on a copy pinned to the camera. Try `Transform` in `RunService.PreSimulation` first, measure, and use `C0` only if you see the same delay. See `vault/roblox-docs/engine-checks-assets-animation-import-remotes.md`. The rest of this guide is what was measured, not what is documented.
- **Check again when:** Roblox changes avatar joints, the default camera script or the Animator.

Making the clips is in `vault/reference/animation-authoring.md`. The names `ViewMotion`, `EYE_UP`, `armScale` and `itemScale` below are examples; use your own.

## 1. The pieces

| Piece | What it does | Runs where |
|---|---|---|
| Third-person hold | A published animation: how every body holds the item, seen from outside | Every client, on every body |
| Aim tilt | The upper body follows the aim pitch | Every client, on every body |
| Viewmodel | The arms and item the player sees: a copy of their character pinned to the camera | Local player only |
| First-person hold | A second published animation, posed for the camera | On the viewmodel only |
| Procedural motion | Springs: sway, walk bob, strafe tilt, jump and landing dip, breath, kicks | On the viewmodel only |
| Authoring lab | Rigs at the exact viewmodel scale, with camera markers | Studio only |

## 2. Why two holds

A pose that looks right from outside looks wrong through the eye, and the reverse. From outside, the item sits level at chest height with relaxed arms. Through the eye, that pose puts the item too low and the shoulders on screen. So the real body plays a third-person hold for everyone else, and the viewmodel plays a different hold that only has to look good from one point.

Play the third-person hold from a client module that runs on every client and animates every body it can see, keyed off replicated state such as the held tool. An animation the server played on a player's character never reached that player's own Animator (measured: the owner's arms stayed in the default pose). Looped, an explicit priority (`Action`), a short fade.

The Roblox docs give a simpler route for players' own characters: each player's client plays the hold on its own character and Roblox replicates it. Try that first. The every-client module also covers bodies that have no owner on the network.

## 3. Building the viewmodel from a copy of the character

Arms attached to the real body shake with the walk and run cycles. A copy pinned to the camera does not (measured: the item stayed fixed in camera space while the body ran). Copying the character, not a generic arm model, keeps the player's skin colour, shirt and layered clothing with no extra work.

Build once per character spawn:

| # | Step | Fault it prevents |
|---|---|---|
| 1 | Set `Archivable = true`, `Clone()`, restore the old value | A character is not archivable by default; the clone comes back nil |
| 2 | Remove scripts, tools, sounds, force fields, highlights, billboard GUIs, and every accessory that is not layered clothing | Copied scripts run twice; hats and effects float at the camera. Layered clothing wraps the arms, so it stays |
| 3 | Hide everything but arms and hands (`Transparency = 1`), and the face decal | The torso and head block the view |
| 4 | Normalise the body to a stored default R15: copy part sizes, rig attachments and the Humanoid's body-scale values from a default rig kept in ReplicatedStorage | Avatars differ in proportions, so the same pose put the item in a different place for each player (measured: a wider avatar moved it about 0.07 studs). After this step the joint chain matched the lab rig to 0.001 |
| 5 | Reset every Motor6D from its rig attachments: `C0 = Part0[name .. "RigAttachment"].CFrame`, `C1` from Part1 | The copy inherits the live joints, including the aim tilt in the shoulders. The arms froze at whatever pitch the player had when the copy was taken |
| 6 | Remove the copy's CollectionService tags and game attributes | Systems that walk all characters (holds, aim tilt, targeting) treated the copy as another body |
| 7 | Every part: a collision group that collides with nothing; CanCollide, CanTouch, CanQuery, CastShadow off; Massless; only the root anchored | The copy's Humanoid forced CanCollide back on for the root and torso and shoved the real body around. The collision group is what holds; the property alone does not |
| 8 | Humanoid: `EvaluateStateMachine = false`, `BreakJointsOnDeath = false`, `AutomaticScalingEnabled = false`, name and health display off; add an Animator | The state machine fights the pinning; automatic scaling undoes the scale in step 9 |
| 9 | `model:ScaleTo(armScale)` | Sets the on-screen size. See section 7 |
| 10 | Parent to the camera | Local only; never replicated, no other player sees it |

Reasons for steps 1 to 3 and 10 are the build's intent. Steps 4 to 9 each fixed a fault that was seen and measured.

## 4. The held item

- **A plain Model, not a Tool.** Clone the tool's children into a Model. A Tool inside a Humanoid model gets welded to the hand by the engine, which fights your own joint.
- **Scale it** with `ScaleTo(itemScale)`.
- **The grip is a Motor6D** from the hand to the item's handle: `C0 = hand.RightGripAttachment.CFrame`, `C1 = CFrame.new(grip.Position * itemScale) * grip.Rotation`, where `grip` is the tool's Grip. A Motor6D shows up as a joint in the Animation Editor, so the hold can pose the item in the hand.
- **Turn every WeldConstraint inside the item into a Motor6D** holding the current offset. WeldConstraints did not hold parts in place on a model parented to the camera and moved every frame (measured: one small part drifted a stud off the item).
- **Keep existing Motor6Ds** for moving parts (a lid, a lever). The viewmodel's Animator drives them from clips.
- **Hide the real item** in first person with `LocalTransparencyModifier = 1` and restore it on leaving. The default camera script hides every body part in first person and restores only body parts, so an item it hid stayed invisible after zooming out.
- If a lab rig holds a real Tool on a scaled rig, scale the Tool's Grip as well. The engine builds a grip weld from `Tool.Grip` that `ScaleTo` does not scale (measured: it held the item 0.05 studs off the hand and won over the Motor6D).

## 5. The per-frame update and its place in the render order

Bind one function with `RunService:BindToRenderStep` after the camera has moved. The order that worked, as offsets from `Enum.RenderPriority.Camera.Value`:

1. Camera (default scripts).
2. Input that depends on the camera, and aim tilt (+2).
3. The viewmodel (+4).

```lua
local motion = ViewMotion.update(dt, camera.CFrame, humanoid, rootPart) -- one camera-space CFrame
viewmodel:PivotTo(camera.CFrame * motion * CFrame.new(0, -EYE_UP * armScale, 0))
```

The first-person hold is authored in an "eye frame": the rig's root sits `EYE_UP` (1.5 studs at full scale) below the eyes, and the camera is at the eyes. The model takes the camera's full rotation including pitch, so the item points where the player looks, with no extra aiming code.

**Motion never touches aim.** Work out what the player hits from the camera. If something visibly leaves the item (sparks, a beam of light), draw it from the item's tip toward the point at the centre of the screen. Sway and kicks then move only the picture.

## 6. When first person is active

Use two thresholds. First person starts when the camera mode is locked first person or the camera comes within a near distance of the head (1.2 studs, starting point), and stays on until the camera is farther than a larger distance (2.0). The camera trails the head while running; with one threshold the viewmodel flickered on and off.

Turn the viewmodel off when the player is dead, holds nothing, or is in third person. Reset the springs whenever it goes inactive, or it reappears mid-swing.

## 7. Sizes

Starting values, tune for your game: arm scale 0.7, item scale 0.85, item about 1.0 to 1.5 studs in front of the camera, field of view 70.

The rule behind them: **keep the arms near full size, so the shoulders sit at the camera and off screen.**
- At arm scale 0.3 the shoulders came into view and the arms looked like small arms floating far away.
- At 1.0 the arms filled the lower right of the screen.

A long item puts its back end beside or behind the camera, so it can keep the same scale. If one fills the screen, change its hold or its scale, not the arm scale.

## 8. Aim tilt

The third-person hold points the item straight ahead from the torso. To make a body look up and down, tilt the upper body by the aim pitch.

- **Write into Motor6D `C0`,** right after the camera update. `C0` applies at once. `Motor6D.Transform` is overwritten by the Animator.
- **Split the pitch.** The waist takes a share (35 %, starting point), the neck takes the rest, and the shoulders turn the arms by the neck's share. Waist plus shoulder equals the full pitch, so the item points along the aim.
- **In the player's own first person, tilt only the shoulders.** Leaning the waist moved the head up to a stud and shoved the camera.
- **Other clients need the pitch.** The owner's pitch is the camera pitch. Send it about 15 times a second on an `UnreliableRemoteEvent`. On the server: check the type, rate-limit per player, clamp to the allowed range, then store it as an attribute on the character. Other clients read the attribute and smooth it. NPCs and scripted bodies set the same attribute from the server.
- One module should own each joint. If something else must turn the waist (a leg turn while strafing), pass it through the aim tilt module so two writers never fight over one `C0`.

A late or lost pitch packet costs nothing, which is why the unreliable remote fits. It is still a remote: everything the client sends is validated.

## 9. Procedural motion

Every channel is a damped spring with a frequency in Hz and a damping ratio. The channels add up to one camera-space CFrame applied between the camera and the hold.

**Step with the closed-form solution,** not Euler, and clamp `dt` (to 1/20). Measured: at 1/120 s an Euler step lost 20 to 50 % of a fast kick; a 9 Hz kick reached half its size. The exact step behaves the same at any frame rate and survives a hitch.

```lua
-- x'' = w^2 * (target - x) - 2 * z * w * x',  w = 2 * pi * freq,  z = damping ratio (< 1)
-- over a step h, with e = x - target, wd = w * sqrt(1 - z^2), b = (v + z*w*e) / wd, decay = exp(-z*w*h):
--   x = target + (e*cos(wd*h) + b*sin(wd*h)) * decay
--   v = (v*cos(wd*h) - (e*wd + b*z*w) * sin(wd*h)) * decay
-- a kick from rest that peaks at exactly `peak`:
--   v += peak * w / exp(-z / sqrt(1 - z^2) * atan2(sqrt(1 - z^2), z))
```

The kick formula means a number in config is the size the player sees. The form above is for `z < 1`.

**Pivot near the item.** Rotate about a point close to the item, not about the camera, so a turn swings the item and not the whole screen: `CFrame.new(pos) * CFrame.new(pivot) * rotation * CFrame.new(-pivot)`.

| Channel | Input | Output | Starting values, tune for your game |
|---|---|---|---|
| Sway | Camera turn rate in deg/s, from the change in camera rotation over `dt` | The item lags opposite the turn in yaw and pitch, with a little roll and slide, capped | 0.012 deg per deg/s, max 6 deg; 6 Hz, damping 0.55 |
| Walk bob | Ground speed over walk speed; amplitude smoothed, phase advancing with speed | Side to side once per stride, a dip on every step, a little roll | 1.5 strides/s; 0.035 side, 0.03 dip, 1.2 deg roll |
| Strafe tilt | Velocity along camera right and forward | Roll toward the strafe side, drag sideways and back | 4 deg roll, 0.04 shift; 4 Hz, damping 0.8 |
| Jump and landing | Leaving the ground; landing with the largest fall speed seen | A velocity kick: dip and nose down, scaled between a minimum and a full fall speed | Landing 0.12 drop, 4 deg, over 8 to 60 studs/s; 5 Hz, damping 0.45 |
| Breath | Time, only when standing still | Slow vertical sine | 0.006 studs at 0.25 Hz |
| Kick | Each use of the item (a swing, a tap, a click) | Back, up, nose-up, plus random side, yaw and roll; repeated kicks stack up to caps | Per item; see section 10 |

Keep every number in config. Give each channel an off switch for comparison.

## 10. Tuning

These are starting values: tune them for your game. They were set by feel, not measured with players.

The feel they aim for: calm and weighty, never floaty. The item is still when the player stands still, apart from a faint breath, so looking around is clean. Motion shows only when the player does something. A flick trails and settles with one small overshoot. Bob fades in and out with speed and never snaps. A hop barely registers; a big drop clearly thuds.

How the numbers map to feel:
- **Weight is spring frequency.** Lower is heavier and slower to settle: about 0.2 s at 6 Hz, 0.35 s at 4 Hz, 0.45 s at 3.5 Hz. Light items 7 to 10 Hz, heavy ones 3.5 to 5 Hz.
- **Punch is the back distance plus the pitch.** Keep the straight "up" small, around a fifth of "back"; most of the rise should come from pitch about the pivot.
- **Wildness is the random yaw, roll and side.** Low for precise items, high for crude ones.
- **Bounce is damping.** 0.45 to 0.5 gives one lively overshoot. 0.6 to 0.7 settles flat.
- **Rapid repeats:** small kicks at a higher frequency so they blur into a steady shake, with caps on total back and pitch so a long run of repeats holds steady.
- A kick the size of 0.09 studs back and 5 degrees at 6 Hz read as a crisp snap; 0.04 back and under 2 degrees at 9 Hz, repeated fast, read as a buzz.
- **Continuous use** (a beam, a drill) needs a sustained mode: a small held offset plus a fine tremor, easing back on release. This is an idea, not something that was built.

Tune one item first, get the manager's approval, then tune the others relative to it.

## 11. Measured gotchas

1. **Server-played animations do not reach the owner's Animator.** Play them from a client: the owner's (the docs' route) or every client (section 2).
2. **The Animator overwrites `Motor6D.Transform`.** Write procedural joint offsets into `C0`, right after the camera update.
3. **A copied character's Humanoid forces CanCollide back on** for the root and torso. Use a collision group that collides with nothing.
4. **Avatars differ.** Copy a default rig's part sizes, attachments and scale values onto the copy before scaling. For equal reach and collision, also lock body scale in the game's avatar settings.
5. **A copy inherits live joint offsets.** Rebuild `C0` and `C1` from the rig attachments.
6. **WeldConstraints do not hold on a model parented to the camera** and moved every frame. Use Motor6Ds.
7. **The default camera hides every body part in first person** (`LocalTransparencyModifier = 1`) and restores only body parts. Hide and restore held items yourself.
8. **The Animator scales a pose's translation by the model's `ScaleTo` scale.** Clips are stored at full size. Any tool that applies saved poses itself must multiply translations by `model:GetScale()`. Live Transforms written by the Animation Editor are already scaled.
9. **The engine's grip weld for a Tool is not scaled by `ScaleTo`.** Scale `Tool.Grip` when scaling a Tool held by a scaled rig.
10. **Moving a rigged part in edit mode drags the whole rig.** Pose through joints, or keep a joint-free copy for static previews.
11. **Animation Editor clip storage:** it loads and saves in the rig's `AnimSaves` folder; the newer editor offers to migrate clips to a server-side store. Clients cannot read server storage, so copy clips back into the rig at game start if a client needs them.
12. **An `UnreliableRemoteEvent` dropped payloads over about 1 KB.** Keep debug reports that ride on one short.
13. **Measure a pose only after the animation has fully applied:** wait for `track.WeightCurrent >= 0.99`.
14. **Camera zoom limits apply on respawn.** In a test, set `player.CameraMode = Enum.CameraMode.LockFirstPerson` from the server to enter first person at once.
15. **A sample taken before the viewmodel moves that frame reads one frame behind** a moving camera. That is sampling order, not drift.

## 12. Testing

Client state is the whole system here, and the output an agent can read may show only the server's side. So:

- **Client report.** When a debug attribute is set on Workspace, the client sends a short report to the server, which prints it: screen-space boxes of the arms and item, the item's handle position in camera space, the shoulders' screen positions (are they off screen), playing tracks, and optionally the joint chain in camera space plus the current motion offsets and the peak since the last report.
- **Reference numbers.** Measure the lab rig on the server (`eye = root * CFrame.new(0, eyeUp, 0)`) and compare the client's joint chain against it. A match to about 0.001 means the build steps are right.
- **Hooks as workspace attributes:** force the aim pitch; turn procedural motion off; play published clips in Studio instead of lab copies; trigger n kicks ("test use") and report the measured peak; slow an action down for frame-by-frame screenshots.
- **What a script cannot test:** sway and jump need real input. The look needs a screenshot or a person's eyes, at phone size too. Feel needs the manager.

Validate and rate-limit the debug remote like any other, or gate it to Studio. Clear test attributes afterwards.

## 13. Porting checklist

1. Avatar settings: R15, a consistent body-scale preset, Motor6D joints (see the top of this guide about the newer joint option).
2. A default R15 rig stored where clients can read it, for step 4 of the build.
3. A collision group that collides with nothing, registered on the server.
4. Each held item: a handle, a grip, an attachment at its tip, parts welded, moving parts on Motor6Ds.
5. Client modules: third-person holds on every body; aim tilt; the viewmodel; the motion springs. Config: animation ids per item, arm and item scale, max pitch, motion values, kick values per item.
6. The pitch remote (unreliable) and its server handler: type check, rate limit, clamp, set the attribute.
7. A lab: rigs at the viewmodel's exact scale and camera markers (`vault/reference/animation-authoring.md`).
8. Pose, save and publish a third-person and a first-person hold per item; verify each id with `ContentProvider:PreloadAsync`; add to config.
9. Debug report and hooks from section 12.
10. Tune motion with the manager, one item first.
11. On-screen check at desktop and phone sizes; shoulders off screen; item restored after leaving first person.
