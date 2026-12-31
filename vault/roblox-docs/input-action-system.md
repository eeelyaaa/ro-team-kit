# Input Action System (InputContext / InputAction / InputBinding)
Checked: 2026-12-20
Sources: https://create.roblox.com/docs/input/input-action-system , class pages InputBinding and InputContext (property lists only, no prose),
Studio MCP best practices 2026-12-15. Pages are thin: items marked UNVERIFIED are not stated by the docs.

## Facts (docs)
- `InputContext`: `Enabled`, `Priority`, `Sink`. A sinking context consumes input events for ITS BOUND KeyCodes at its priority, hiding them from
  lower-priority contexts (so to block walking you must bind the walking keys in the higher context).
- Docs recommend a Folder `Inputs` in ReplicatedStorage to hold contexts (a recommendation, not a stated requirement). Example: play context Priority 2000, Sink on.
- `InputAction.Type` (`Enum.InputActionType`): `Bool` (default), `Direction1D`, `Direction2D`, `Direction3D`, `ViewportPosition`.
- Events: `Pressed` / `Released` (Bool only; true edges), `StateChanged` (all types, fires on change only; Bool sends true/false). `PreferredBinding` is read-only: the child
  InputBinding that best matches the current device.
- `InputBinding` properties: `KeyCode`, `UIButton` (a GuiButton: press/release drives the action, the touch route), `Up/Down/Left/Right/Forward/Backward` (KeyCodes for
  directional actions), `Vector2Scale`, `Vector3Scale`, `Scale`, `ResponseCurve`, `ClampMagnitudeToOne`, `PressedThreshold` / `ReleasedThreshold` (analog triggers
  ButtonL2/R2 on a Bool action), `PrimaryModifier`, `SecondaryModifier`, `UIModifier`, `PointerIndex`, `DisplayName`, `DisplayImage`, method `Fire(state)`.
- `Workspace.PlayerScriptsUseInputActionSystem` (RolloutState): Enabled by default per the page; when on, the Input Action Manager is pre-populated with the built-in
  player and camera scripts' contexts. Scripts cannot read or set it (Tested in Studio.).

## UNVERIFIED (confirm in the first play test)
- A client-created InputContext under ReplicatedStorage works (local, not replicated). Fallbacks: under the LocalPlayer, or PlayerGui.
- `Direction2D` with `KeyCode = Thumbstick1/Thumbstick2` returns the stick Vector2 in `StateChanged`.
- No documented `GetState`; read values from `StateChanged`.
- Whether a sinking context also blocks `UserInputService` events (assume not: keep UIS-based pointer code gated by your own enabled flags).
- IAS gives no screen position: pointer drags read `UserInputService` positions.
