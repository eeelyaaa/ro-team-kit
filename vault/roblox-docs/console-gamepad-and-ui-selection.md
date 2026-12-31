# Console, gamepad input and UI selection
Checked: 2026-12-01
Sources: https://create.roblox.com/docs/production/publishing/console-guidelines , https://create.roblox.com/docs/input/gamepad ,
https://create.roblox.com/docs/reference/engine/classes/GuiService , https://create.roblox.com/docs/reference/engine/classes/GamepadService ,
DevForum announcements "New Gamepad UI Selection APIs" (GuiService:Select, SelectionGroup) and "Gamepad Virtual Cursor for UI is Live! [Opt-in Only]"
(forum, weaker than the reference pages).

## Key facts
- Console guideline (official): every UI element must be reachable with the four directions, select (A) and back (B). Key actions should take few
  moves; add shortcuts for essential actions. Put important UI inside the TV-safe area. Players sit 8 to 10 feet away ("10-foot UI"). Design for
  `GuiService.ViewportDisplaySize` Large on TVs. Disable the chat window for console. Console games need content ratings.
- The guideline page gives NO minimum text size in px and no numeric safe-area margin (only a diagram). Don't quote a number as Roblox's rule.
- Glyphs: show the button for the device in use. `UserInputService:GetImageForKeyCode(keyCode)` gives the Xbox / PlayStation icon;
  `GetStringForKeyCode` gives a key's label. `UserInputService.PreferredInput` (newer) or `LastInputTypeChanged` tells which input is in use.
- Suggested buttons (gamepad page): A accepts / primary (jump), B cancels / secondary, left stick moves, right stick looks, L2/R2 primary actions,
  L1/R1/X/Y secondary actions (inventory, map). Nothing on the page marks L1/R1/L2 as reserved.
- Selection: `GuiService.SelectedObject` is the gamepad selection. `GuiObject.Selectable` (GuiButtons default true, so an invisible hit-area button
  is a second stop unless set false). `NextSelectionUp/Down/Left/Right` override the engine's geometric pick. `SelectionImageObject` (per object,
  or `PlayerGui.SelectionImageObject` for all) replaces the default highlight. `GuiService:Select(parent)` selects into a container.
  `GuiObject.SelectionGroup` + `SelectionBehaviorUp/Down/Left/Right` (`Escape` default, `Stop`) keep the stick inside a screen.
- `GuiService.AutoSelectGuiEnabled` (default on): the gamepad Select / View button (or Backslash) puts the selection on a GUI by itself. Its pick is
  the engine's, not the game's: a game should still give its own way in.
- If the selected object disappears or stops being selectable the engine looks for a NEW selection (forum, Roblox staff): clear
  `SelectedObject` yourself before a screen goes, or the D-pad stays captured by UI.
- While something is selected, D-pad / stick / A / B input arrives `gameProcessedEvent = true`, so shortcuts that check `processed` stay quiet.
- Virtual cursor: `GamepadService.GamepadCursorEnabled`, `EnableGamepadCursor(guiObject?)`, `DisableGamepadCursor()`. Opt-in (the reference
  documents no default toggle button; the samples wire A / B themselves). Selection navigation is the console norm; the cursor is for UIs that can't
  be navigated.
- `GuiService.MenuOpened / MenuClosed` fire around Roblox's menu. MarketplaceService `PromptGamePassPurchaseFinished` /
  `PromptProductPurchaseFinished` fire on the client when a prompt closes: the moment to restore the game's selection.
- Code can't send gamepad presses: `VirtualInputManager` needs RobloxScript capability (Tested in Studio.) Real presses:
  Studio's Controller Emulator (Test tab) by a person, or a real pad.
- Haptics: `HapticEffect` (Type, Play()) on PlayStation, Xbox and Quest controllers; older `HapticService:SetMotor` still works.

## Gotchas
- A device with a gamepad AND a keyboard (a PC with a pad, Studio's emulator) is not "gamepad only": gate on the last input, not on
  `GamepadEnabled and not KeyboardEnabled`, or the emulator never shows the console behaviour.
- Rebuilding a screen (refresh) destroys the selected button: reselect the same element in the new tree.
