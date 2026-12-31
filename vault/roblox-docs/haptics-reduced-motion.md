# Haptics, reduced motion and camera shake: docs digest
Checked: 2026-11-28

Source: create.roblox.com engine reference pages for `HapticService`, `HapticEffect`, `GuiService`, read 2026-11-28. Re-check before relying on it: these APIs move.

## HapticService
- Methods: `IsVibrationSupported(inputType)`, `IsMotorSupported(inputType, motor)`, `SetMotor(inputType, motor, ...)`,
  `GetMotor(inputType, motor)`. The reference page marks the service **Deprecated** (no replacement named on the page).
- The page's sample only drives gamepads (`Gamepad1` etc., `Enum.VibrationMotor.Large/Small`). Nothing on touch.
- Use: check `IsMotorSupported` first, set a strength 0..1, set 0 again after the pulse. pcall it.

## HapticEffect (instance)
- Properties: `Type` (`Enum.HapticEffectType`, samples show `GameplayExplosion` and `Custom`), `Looped`, `Position`,
  `Radius`. Methods: `Play()`, `Stop()`, `SetWaveformKeys(keys)` (FloatCurveKeys, ms and 0..1) for `Custom`. Event `Ended`.
- The page does not list the enum's other values or which devices it reaches. Treat other type names as unknown: set
  them in a pcall and fall back to `GameplayExplosion`.
- Can't be felt in Studio: always `UNVERIFIED` until a real phone or pad tries it.

## GuiService.ReducedMotionEnabled
- Boolean, read only, hidden (the player's Roblox "Reduced Motion" setting). No description on the page. Also
  `GuiService.PreferredTransparency` (number, read only).
- Use: default a game's own "Reduced motion" option from it; read in a pcall (hidden properties may be absent).

## Camera shake (engine behaviour, from the Camera and RenderStep docs)
- `RunService:BindToRenderStep(name, Enum.RenderPriority.Camera.Value + 1, fn)` runs after the camera scripts, so an
  offset multiplied onto `Camera.CFrame` there is drawn this frame.
- The default camera reads its look direction from `Camera.CFrame`, so take the offset back out before the camera runs
  (a second binding at `Camera.Value - 1`), or rotation shake drifts the camera. Worked out from the code, not seen on screen.

Evidence: `docs` for the API facts above; the shake technique is common advice until you have seen it on screen.

## Re-read 2026-12-06
Source: create.roblox.com/docs/reference/engine/classes/HapticService and /HapticEffect, fetched 2026-12-06.
- `HapticService`: still marked **Deprecated**, Not Creatable, Not Replicated; no replacement named. Methods unchanged:
  `GetMotor`, `IsMotorSupported(inputType, motor)`, `IsVibrationSupported(inputType)`, `SetMotor(inputType, motor, values)`.
  The sample only handles `Gamepad` input types (L2/R2 mapped to the small/large motor). No word on touch or phones.
- `HapticEffect`: unchanged (Looped, Position, Radius, Type; Play, Stop, Get/SetWaveformKeys; Ended). Type values named
  on the page: `GameplayExplosion`, `Custom` only. The page names NO device and does not say it is deprecated.
- Result: **no documented phone path.** A phone pulse would rest on HapticEffect's unstated device support, so it is not
  used; haptics are gamepad motors only (`UserInputService:GetConnectedGamepads()` for the pads, `IsVibrationSupported` +
  `IsMotorSupported` per pad, `SetMotor(pad, Large|Small, 0..1)`, set back to 0). Can't be felt in Studio: UNVERIFIED until a real pad.
