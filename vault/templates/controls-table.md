# Controls: <game>

Copy to the game's `docs/controls.md` when the game supports more than one input (phone and computer already make two). Add a row for every new action or menu before it is called done. An empty cell is a gap: fill it or list it under Gaps.

Inputs this game supports (from the devices in `team/brief.md`): touch / mouse and keyboard / gamepad. Delete the columns it doesn't need.

## Actions

| Action or screen | Mouse + keyboard | Gamepad | Touch | Code |
|---|---|---|---|---|
| <action> | <key or click> | <button> | <on-screen control or tap target> | <module> |

## Menus

| Menu | Opens with | Moves with | Confirms with | Backs out with | Code |
|---|---|---|---|---|---|
| <menu> | <per input> | <per input> | <per input> | <per input> | <module> |

## Prompts follow the active input
A project should have shared helpers, in one UI module, for:
- the current input kind (keyboard, gamepad or touch), with a callback when it changes;
- a prompt setter that shows a key letter, the platform's gamepad glyph, or nothing on touch;
- select-on-open and release-on-close for menus, so a gamepad always has a selected button;
- touch layout overrides, so a control can be bigger or moved on a phone.

Touch targets are at least 44 px and clear of the top bar and the jump button.

## How to test
- Layout: the project's scripted layout check, if it has one, at phone, tablet and desktop sizes.
- Prompts and selection: force the input kind (a test hook such as a workspace attribute) and look at each screen.
- Gamepad presses: a real controller, or Studio's Test > Controller Emulator. Say which was used.
- Touch: start play inside the phone emulator, since touch layouts only apply then.

## Gaps
- <what does not work yet, on which input>
