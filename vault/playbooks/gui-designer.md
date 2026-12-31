# GUI designer playbook

Read to the end of "Always". Then read only the sections your task touches (`grep -n '^## ' vault/playbooks/gui-designer.md` gives the line numbers).

| If the task touches | Read the section |
|---|---|
| a new screen or a restyle, choosing a design tool or Studio | Which tool for which job; Design-first workflow |
| mockups, icons, a UI kit, comparing the build to the mockup | Mockups, icons and the kit |
| building or binding UI in Roblox | Where the UI lives; Layout, text and screen sizes |
| a shop, an offer, a price, an odds list | Shops, prices and odds |
| the HUD, a tutorial, feedback, labels over world objects | HUD, guidance and feedback |
| gamepad, keyboard or touch input | Input and prompts |

Each entry says what supports it: seen in a live game, Roblox docs, tested in Studio, or common advice that nobody here measured. An entry applies to all genres unless it has a Genres line. The manager's designs are built as given; entries cover how, not what.

Last reviewed: 2026-12-30

## Always
- Mobile first, then scale up. Touch targets are easy to tap, and nothing important sits under the thumbs, the top bar or a notch.
- Use layout objects (UIListLayout, UIGridLayout, UIAspectRatioConstraint, UISizeConstraint, AutomaticSize) and Scale, not hard-coded Offsets, so UI survives different screen sizes.
- One clear hierarchy per screen: one primary action, consistent spacing, a small palette, and a defined type scale.
- Feedback on every interaction: hover and press states, tweens (TweenService), and sound cues. Keep animations short.
- UI is presentation on the client; the server decides outcomes. Never put authority in UI scripts.
- Keep UI code and styles in the game's source tree. Document the design system (colors, fonts, spacing, components) in the project's `team/` folder.

**The design tool.** This guide is written for FigCraft: a free app where the design is a local `.figcraft` file saved in the game's repo, and agents draw through its MCP tools (`create_node`, `set_properties`, `batch`, `run_command`, `screenshot`, `export`). Setup and tips: `vault/roblox-docs/figcraft-mcp.md`. Another design tool or a plain sketch works too: keep the steps and swap the tool. If the FigCraft tools are missing, the session may have started before the server was added: say so and start a new one.

**Before you call it done**
- The Friction pass in `vault/playbooks/quality-bar.md` was run on a small phone.
- Tested at a small phone size and at a tablet or desktop size.
- Every button has a pressed state and a disabled state. Hover effects have a pressed-state equivalent, because touch has no hover.
- Text is readable at the smallest size, with no overflow from long strings or translated text.
- Menus close with the same control that opened them, and with a clear close button.
- Purchase and reward screens show exactly what the player gets.
- Colors, type and corner styles come from `team/style-guide.md`. Nothing is a default grey frame.
- Stroke thickness was checked on a phone: it is in pixels and doesn't scale by itself.

## Which tool for which job
The Roblox docs name no design tool, so this is about what each tool can and can't do. The manager can override it for any task.

**Design tool, then Studio** (the workflow below):
- A new screen, a new visual style, or a restyle.
- Anything with custom art: shaped buttons, depth and shine, icons, panels, title art.
- Shops, reward screens, and anything the manager should approve before it is built.
- The design system: palette, type scale, component states. Keep it in step with `team/style-guide.md`.

**Studio and the source tree only:**
- Small fixes to existing UI, and screens built entirely from components and art that already exist.
- A rough, unstyled UI whose only job is to test whether a loop is fun. Style it after the idea survives.
- Everything about behavior: scaling, constraints, layouts, scrolling, safe areas, device checks.
- Motion, sound, press and hover response, haptics.
- All text. World-space UI (BillboardGui, SurfaceGui, prompts).

**Design tool only, nothing in Roblox yet:**
- Flow diagrams and wireframes for a feature that isn't approved.
- The style board with the art-director.
- The "Icon check" page, and mockups of the store icon and thumbnails.

**A painting tool or image generation, then the design tool:**
- Heavily stylized or textured art (painted glows, illustrated icons). Bring the result into the design file for layout and approval.

**Don't:**
- Bake text into images.
- Rely on a design-to-Roblox importer plugin for the build. They tend to need manual repair and leave the scaling undone (common advice, not measured). To try one, use a throwaway screen first and record the result in `team/lessons.md`.
- Keep two separate UIs for phone and desktop. Build one that scales, with small per-device changes.

## Design-first workflow
Use this for any new screen or visual restyle. Skip it for the "Studio and the source tree only" cases above, or when the manager says to build directly. Import details are in `vault/roblox-docs/figma-to-roblox-ui.md` (written for Figma; the Roblox side is the same).

1. **Source.** The manager's own ideas and mockups can be recreated exactly. For ideas from another game or a video, keep the technique and design something original.
2. **Find the art,** using the first source below that has what's needed. Run each file through `.venv/Scripts/python scripts/extract_icons.py <pdf-or-image>` (Mac: `.venv/bin/python ...`) unless `/gui` already did, then look at every contact sheet, including both x-ray columns. Hold back anything flagged or visibly marked, tell the manager, and never remove a watermark.
   - The manager's own files and icon PDFs.
   - Renders of the game's own models.
   - Original art based on a reference. Take the construction rules in words (layout, outline weight, badge shape, where text sits, what each colour means) and build new art with the reference closed. Never trace, redraw one-to-one, cut up or regenerate a specific piece. If a stranger would call the two the same artwork, redo it.
   - Free assets online whose license allows commercial use. Record the source URL and license in `team/assets.md`. No clear license means don't use it.
   - Optional: an image generator, if you have one. It may cost money: say the cost and ask first. Never wait on one.
3. **Design the screen** on a frame sized for the game's main phone orientation. Use auto layout, and name layers after their Roblox objects (`ImageButton/Buy`, `TextLabel/Price`). Show every state. Set strokes to outside with round joins, since Roblox strokes sit outside by default. Keep icons as vectors so they can be recolored. Put a screenshot of the game behind the design to judge it in place.
4. **Prove the icons are clean.** Make an "Icon check" page showing each icon on a checkerboard, a dark and a white background. The manager approves this page.
5. **Approve.** Export the screens as PNG and send the manager the pictures and the design file's path. Open the design file for them if you can. Don't export build art before they approve.
6. **Export** into the game's asset folder, at the final pixel size, with a transparent background where the art needs it. Look at each exported file: some export routes flatten transparency. Export only art Roblox can't draw. Keep text out of images, and use `TextLabel` so it stays sharp and can be translated.
7. **Upload,** once the manager approves the files. Give each file its final asset name first. In Studio: Home tab, Import, choose the file, Start Import (a .png path is accepted even though the filter says 3D files). Each row in the import queue has Copy AssetId, and the asset manager's recent uploads show it too. The game may have to be published first, and moderation can take hours. An agent that can control the screen or has an upload tool may do this, after taking its turn (`vault/playbooks/verification.md`); otherwise add a `BLOCKED: manager` item with these steps. Record each file and its asset id in `team/assets.md`.
8. **Build native UI** the way the project does it (see "Where the UI lives"): real Frames, layouts and Scale, with exported art in ImageLabels and 9-slice for panels. Compare the result with the approved picture on a phone and on a desktop.

## Mockups, icons and the kit

### Look at shipped screens before designing a kind of screen
- **Do:** before the first mockup of a shop, a reward screen, an inventory or a mode picker, collect one screenshot each from about five popular games that have that screen, and write what they share and where the genres differ. Design from that list. Record techniques only; copy no asset or layout.
- **Why:** real screens show what players are used to. General advice about UI doesn't.
- **Evidence:** Tested once, on one screen, judged by eye.

### Check a mockup for the generated look before showing it
- **Do:** run this table over every mockup. Then take the palette and one shape rule from the game's own world, so it isn't a copy of another genre's shop.

| Looks generated | Use instead |
|---|---|
| Dark cards, all one colour, with hairline strokes | Cards filled with a colour that means something (rarity, tier, team) |
| A thin strip or dot for rarity | The whole card in the rarity colour, plus the word on a small plate |
| Tiny wide-spaced capitals | Heavy type with a dark outline; small labels only for secondary lines |
| Pill tags, thin outlined chips, an accent bar beside each heading | Solid plates in the game's own shape; the heading alone, big |
| Soft glows and blurred shadows | Hard edges: a darker lip under anything pressable, a sheen on top |
| Line icons, icons built from circles and rectangles, glossy 3D icons | One style: renders of the game's own models on a flat ground with a rim, or big flat marks |
| Prices as plain text | Every price on a button with the currency icon |
| Everything a little see-through | Solid fills; transparency only for the dim behind a screen |
| One motif repeated as decoration, everything the same weight | One hero per screen: the featured item, the main button |

- **Why:** the left column is what an agent or a rushed designer reaches for. Shipped Roblox shops mostly look like the right column.
- **Evidence:** Common advice, not measured: five shipped shops, one screenshot each, plus one person's eye. It says what looks crafted, not what sells. A match HUD stays quieter.
- **Genres:** all menus and shops.

### Check a mockup against the requirement and the live HUD
- **Do:** before showing a mockup, check every cell against the requirement (each reward, price and label), and place it on a screenshot that has the live HUD in it (settings button, currency counter, top bar). Check placeholder content against policy too: a "LIMITED TIME" ribbon breaks the offer rules if the offer isn't limited. Look at the exported pictures, not only a script's numbers. In a design file built by script, place every top-level frame through one layout helper and check for overlaps.
- **Why:** a promised reward left out, or a notice drawn where the settings button sits, is easy to miss in a mockup on an empty background.
- **Evidence:** Tested in Studio. Offer wording: Roblox docs, see `vault/roblox-docs/monetization-presenting-offers.md`.

### Show only what exists
- **Do:** an item's picture is a render of the game's real model, or a live 3D view of it. Never generate or draw art for an item, skin or mode that doesn't exist yet: show an honest empty or coming-soon state. UI icons (currency, bag, padlock, clock) come from the manager's files, a licensed set, or one generated style. Reuse an icon the game already has before making a new one.
- **Why:** a player should get what they saw.
- **Evidence:** A design judgement, not measured.

### The palette lives in one place on each side
- **Do:** take every color and its job from `team/style-guide.md`. Keep the palette as variables or styles in the design file, and as one module in Roblox, so a change is made once. Don't use a color against its convention (red for close or danger, green for accept or go).
- **Why:** a consistent visual language teaches players what things mean.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### Build the kit before the second screen
- **Do:** once a screen's look is approved, turn it into a kit before styling anything else.
  1. A kit sheet drawn from that screen's own components: buttons with their rest, hover and press states, tabs, plates, key prompts, type sizes, and containers (card, tile, window).
  2. One meaning per button colour: the main action, premium currency, everything else, close, unavailable.
  3. One module that builds the pieces, loaded by every build script.
  4. One client function for hover, press and gamepad selection. Screens call it once per button.
  5. Tabs and the close button in the same place on every screen.
  6. A restyle keeps every word, number, key and state unless the manager asked for a change.
- **Why:** later screens match the first with no style decisions left to make. Don't build the kit before a screen is approved: it freezes a look nobody chose.
- **Evidence:** Tested in Studio.

### Chunky or slanted buttons from native frames
- **Do:** stack four frames: a dark outline, a darker lip, the face with its gradient, and a thin light sheen near the top. For a slant, rotate a rectangle inside a holder with `ClipsDescendants` on, so the holder's top and bottom cut it into a parallelogram. Put the look in a centred child with its own UIScale for hover and press, so the root button (the hit area) never moves and can be larger on touch.
- **Why:** it scales cleanly and recolours from code, with no uploaded button art.
- **Evidence:** Tested in Studio. A button like this is about 20 instances, and a full shop can pass 2,000: count them, and test on a weak phone. That cost was not measured.

### Compare the build to the approved mockup before showing it
- **Do:** put the approved picture and a play-test screenshot of the same frame side by side and go through layout, every element (backgrounds too), colour, type and each state, at desktop and phone size. If the project has a scripted layout check, run it first. Report the pair, or say which frames were not compared.
- **Why:** differences that slip through a report show up at once in a side-by-side.
- **Evidence:** Tested in Studio.

## Where the UI lives
A project picks one and states it in `team/CLAUDE.md`. Both must pass the same device checks.
- **In code** (the default): UI is built by scripts in the source tree, sized in Scale with layout objects.
- **As instances in the place:** every ScreenGui is real Frames and labels in StarterGui that the manager can move and restyle in Studio. Scripts only find them by name and change text, visibility and size. The place file is then the source of truth for layout: build scripts create only what is missing and never overwrite, hand edits are noted in the project's docs and copied into the build script so a fresh place builds the same, and the manager is told to save the place. Binding scripts fail loudly when a named instance is missing.

### Restyling a bound screen: read the binding script, keep the paths
- **Do:** before restyling a screen that scripts bind to, list every property the binding script sets and change those lines too. Keep names and paths. For a style-only change on a screen with hand-set content, use a function that touches only style properties in place. For a structural change, move the old GUI aside, rebuild from its own script, retire the old builder, and copy over attributes set by hand. Keep the outer size of anchored groups.
- **Why:** the look lives in the instances and in the script. A create-only builder adds old pieces back, and a rebuild drops hand-set attributes.
- **Evidence:** Tested in Studio.
- **Genres:** all games with UI built as instances.

## Layout, text and screen sizes

### Read the UI surprises before building
Each of these looks like a design mistake until you know it is the engine. Tested in Studio, October to December 2026; engine behaviour changes, so check again if something doesn't match.

| Area | What happens | What to do |
|---|---|---|
| Measuring text | `TextBounds` is stale before a render, can use the fallback font, and already includes UIScale | Use `TextService:GetTextBoundsAsync`, when the text is used and not once at start |
| Big text | `TextSize` is capped at 100 with no error | Put a UIScale on the label for bigger words |
| Fitting text | Turning `TextWrapped` off also turned `TextScaled` off; one long word in `TextScaled` breaks over two lines | Work out `TextSize` from a measurement of the box |
| Child names | A child named `Name`, `Size`, `Parent` or `Text` can't be reached with a dot | Never name a child after a property |
| Nested rings | Two nested frames drawn as rings slip a pixel apart at a fractional scale | Draw both as UIStrokes from the same edge |
| UIStroke | Round joins swell the corners of large letters | Use Miter for large display text |
| Path2D | Its offsets and thickness don't follow UIScale, while a UIStroke does | Set them again when the scale changes |
| Controller pictures | Roblox's button pictures are white, so they vanish on a white plate | Tint them dark |
| ViewportFrame | Inside a CanvasGroup it came back empty after its page was hidden and shown | Keep ViewportFrames in plain Frames |
| UIGradient | On a CanvasGroup it tints everything inside; it is linear only | Put the colour in a child frame; use a tinted image for a round glow |
| UICorner | It doesn't clip children | Cover the corners, or use a CanvasGroup with no ViewportFrame in it |
| UIScale | It grows an element about its AnchorPoint; several on one object don't stack reliably | Centre the anchor of anything that pops; one UIScale per object |
| AutomaticSize | A rotated child inflates it | Never auto-size a frame that holds a rotated shape |
| Offsets | They are whole pixels, so tiled cells under a fractional UIScale leave seams | Place touching cells by Scale |
| UIListLayout | It has no `Enabled`; ties sort by Name ("Cell10" before "Cell2") when that is the sort order | Unparent the layout to switch it off; set `LayoutOrder` |
| Rotation | Clockwise is positive in Roblox; a design tool may count the other way | Flip the sign when copying a tilt |
| Top bar | `GuiService.TopbarInset` can be zero for the first seconds after joining | Listen for its change signal |
| Screen centre | A ScreenGui that respects the top-bar inset puts 0.5, 0.5 below the camera's aim point | Put a crosshair in a ScreenGui that ignores the inset |
| World to screen | `AbsolutePosition` is measured from below the top inset | Add `GuiService:GetGuiInset()` before comparing with `WorldToViewportPoint` |
| Gamepad selection | A selection left after a menu closes takes the A button (jump) | Set `GuiService.SelectedObject` on open, clear it on close |
| Hidden hit buttons | A larger touch button behind a button face is a second gamepad stop | `Selectable = false` on it |
| Camera keys | I and O zoom the default camera | Don't bind a menu to them |
| ProximityPrompt | On a held tool in first person it sat under the cursor and took the clicks | Hide the prompt locally while the tool is held |

### Scale, aspect-ratio constraints, and a phone check
- **Do:** start each screen with one full-screen transparent container. Size and position children in Scale and keep Offset for small fixed details. Put `UIAspectRatioConstraint` on anything that must keep its shape. Use `UIListLayout`, `UIGridLayout`, `UIPadding` and `UISizeConstraint` instead of placing items by hand. In the device emulator at a small phone, check that text can be read and buttons can be pressed with a thumb, then check tablet and desktop.
- **Why:** UI placed in pixels looks right on one screen and breaks on the others, phones most of all.
- **Evidence:** Common advice, not measured.

### Decide the phone scaling rules before drawing the screen
- **Do:** write these down before the mockup, then draw the phone frame at those sizes:
  1. The size the window is fitted by, and a separate one for touch (wider and shorter, with side columns hidden).
  2. Touch rows: at least 44 px on the phone. Divide by the phone's scale to get the design size (about 90 at a scale of 0.5).
  3. Text boxes wide enough for the smallest allowed text size.
  4. Which corners and rows are taken: the settings button, Roblox's top bar, the thumbstick and jump areas.
  5. The top bar, read from `GuiService.TopbarInset` on its change signal, with a fallback for the narrowest width you support.
  Lay out when a window opens, not once at start. Let long menus scroll. Avoid a minimum scale that makes things oversized on small screens.
- **Why:** a mockup at two fixed sizes doesn't say how the screen scales. A window fitted by its desktop size can come out at a third of its size on a phone.
- **Evidence:** Tested in Studio on an emulated phone and on one real phone.

### A text floor, outline rules, and a check on the worst background
- **Do:** in the shared UI module, raise any label that would render under a minimum size (start at 14 px, cap the boost, shrink back if the text outgrows its box). Text over the world gets a dark outline of at least 1.75 px at low transparency, thicker for large text, or a dark plate. Faded text gets a darker colour, not more transparency. Check every new screen in front of the brightest surface in the game, named in `team/style-guide.md`, at a phone size and a desktop size.
- **Why:** one rule in one place fixes small text everywhere, and outlines that work on a dark floor vanish on white walls.
- **Evidence:** Tested in Studio on six device sizes, with one font. The numbers are starting points.

### After a restyle, sweep every drawn text at every device size
- **Do:** after any UI restyle, run one temporary client script that opens each screen, walks every text the player can see at each device size the game supports, and reports `TextFits == false` or a drawn size under the text floor. Fix what it lists, then delete the script in the same Studio session.
- **Why:** checks written row by row only look at the labels someone thought of.
- **Evidence:** Tested in Studio, one run.

## Shops, prices and odds

### Shop cards: the rarity colour, the real item, the price on a button
- **Do:** fill the card with its rarity colour and also name the rarity in words, for players who can't tell the colours apart. Show the item large and slightly tilted. Put each price on a button with the currency icon, the earnable currency first; if the player can't afford it, grey the button and show what is missing. Owned and equipped are states of the same card. Use one featured card per set, and put the countdown beside the set it times. The inventory lists only what the player owns and leaves the other slots empty.
- **Why:** colour is read before words, so a full-colour card sorts a grid by value at a glance, and a price on a button says "press here".
- **Evidence:** Common advice, not measured: five shipped shops, one screenshot each. The inventory rule is a design judgement. No purchase data.
- **Genres:** any game with a shop.

### Robux prices on buttons come from Roblox and fit variable widths
- **Do:** every Robux price on a shop card, offer pop-up or pass button comes from the client's live `MarketplaceService` read, showing "See price" until it arrives. No picture or UI config holds a Robux number. Size price buttons to fit shorter or longer numbers than the mockup (a 499 default may read 150 in another region). Work out tags such as "Best value" from the live prices, and never show a struck-through "old price" taken from the default price.
- **Why:** a typed-in price blocks regional pricing and price tests, and it goes wrong the day someone changes the price in the dashboard. A struck-through default price is false for regional buyers.
- **Evidence:** Roblox docs, see `vault/roblox-docs/price-optimization-and-displayed-prices.md` (checked 2026-12-04) and `vault/roblox-docs/managed-and-regional-pricing.md` (search summaries, 2026-12-10).
- **Genres:** all games that sell items.

### Offer wording: no permanent sale, true last days, accurate timers
- **Do:** a pack sold at one price all year states what its contents cost separately, as a fact: no "% OFF", no struck-out price. A stated last day is true in every time zone. A countdown shows the real reset. No "last chance" on an offer that returns. Keep button words calm.
- **Why:** Roblox's monetization page calls an always-on "sale" a false discount and forbids inaccurate timers and false scarcity.
- **Evidence:** Roblox docs, see `vault/roblox-docs/monetization-presenting-offers.md` (checked 2026-11-19).
- **Genres:** all games that sell anything.

### Entry points at the point of need
- **Do:** give each product a place where its use is obvious: a small plus button beside a coin counter, a pre-run screen that says what each item does. On "not enough currency", show the message first and open the shop only after repeated tries, capped per session. Never stack two prompts, and keep the free option at least as visible as the paid one.
- **Why:** Roblox calls these contextual purchases, and its docs also say to limit prompts.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.
- **Genres:** all games with purchases.

### Odds list beside a paid random item
- **Do:** show every outcome and its percentage beside the item, or behind a button that carries the word "Info" or "Details" (an icon alone is not enough). The list is reachable before the buy button and reads from the server's table, so it changes when a luck boost is running.
- **Why:** Roblox policy asks for the odds before purchase, and a list drawn by hand drifts from the real numbers.
- **Evidence:** Roblox docs, see `vault/roblox-docs/paid-random-items-policy.md`.
- **Genres:** any game with a paid random item.

## HUD, guidance and feedback

### World labels shrink with distance
- **Do:** size a label attached to a world object (a `BillboardGui` over a boss, plot, item or player) in studs, by putting its `Size` in Scale, so it shrinks with distance like the object. Pixel (Offset) sizing keeps it the same size on screen however far away it is. If something must be read from far away, put it in the HUD. Check labels on screen at near, middle and far distance.
- **Why:** a label that stays big while the world gets small reads as floating clutter.
- **Evidence:** A design judgement, not measured. If the manager wants always-readable markers, build those.

### A HUD that shows what matters now
- **Do:** for each game state, one primary action gets the brightest color and the largest size, and buttons change with context. Everything else goes into a menu or the 3D world, as long as it stays easy to find. Group related items, leave space around what matters, and reuse common placements. Count the on-screen buttons a new player sees in the first minute and write the number in the verification report.
- **Why:** the docs' questions for any screen: what is the player doing, what must they know, what choices do they have, how often?
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### One objective at a time, taught by a cue
- **Do:** for each step on the game-designer's first-session map, spotlight the one control that matters and keep the cue on screen until the step is done. Use arrows, highlights and motion, not paragraphs. A hint that waits a few seconds is seen only by players who need it.
- **Why:** show, don't tell. A hint that fires for everyone is noise.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### The UI answers every press
- **Do:** panels open and close with a short tween, every button has a pressed state for touch and a hover state on desktop, and one shared script gives buttons their sounds. Earned things travel to their counter and the counter ticks. Build this with the animator-vfx in the Feel pass.
- **Why:** without feedback, players think the action failed.
- **Evidence:** Roblox docs for the principle. The usual timings (0.1 to 0.3 seconds, slight overshoot) are common advice, not measured.

### A rising balance counts up; a reward shows when it is revealed
- **Do:** when a currency total rises, count it up quickly with one sound at the start. If a reward is revealed by an animation, hold the shown total until the reveal.
- **Why:** a total that changes silently before the reveal reads as a missing reward.
- **Evidence:** Tested in Studio, judged by eye in one game.

## Input and prompts
Held touch controls: `vault/playbooks/scripter.md`. Console: `vault/roblox-docs/console-gamepad-and-ui-selection.md`.

### An action x input table, and shared prompt helpers
- **Do:** when the game supports more than one input, keep a table in the project's docs with a row per action or screen and a column per input (mouse and keyboard, gamepad, touch), plus where the code is. Start from `vault/templates/controls-table.md`. A new action or menu adds its row before it is done. Build prompts through shared helpers: the current input kind with a change callback; a prompt setter that shows a key letter, the platform's gamepad glyph, or nothing on touch; select-on-open and release-on-close for menus. Touch targets are at least 44 px and clear of the top bar and jump button. Write gaps into the table.
- **Why:** input support is lost one feature at a time; a table shows the empty cell.
- **Evidence:** Tested in Studio, with gamepad on the emulator only.
- **Genres:** all games that support more than one input. If the game's brief includes console, the gamepad column has no gaps.

## Open questions
- Which shop and reward-screen layouts sell without feeling pushy? No purchase data here.
- Is the Roblox styling system (style sheets, tokens, themes) ready to carry the design system? The docs describe it; not tried.
- Does a loud menu style (chunky buttons, filled cards) belong in a match HUD, or only in menus?
- How many instances can a natively built menu have on a low-end phone?
- Which open, close and press timings feel best on a phone?
- How do `ScreenInsets`, `TopbarInset` and safe areas behave across phones? Only a few were checked.

## Sources
- `vault/roblox-docs/figcraft-mcp.md`
- `vault/roblox-docs/figma-to-roblox-ui.md`
- `vault/roblox-docs/game-design-official.md` (UI and UX principles, contextual purchases, shop design)
- `vault/roblox-docs/paid-random-items-policy.md`
- `vault/roblox-docs/monetization-presenting-offers.md`, `vault/roblox-docs/price-optimization-and-displayed-prices.md`, `vault/roblox-docs/managed-and-regional-pricing.md`
- `vault/roblox-docs/loading-screens.md`, `vault/roblox-docs/social-invites-and-friend-joins.md`, `vault/roblox-docs/group-join-prompt-and-rewards.md`
- `vault/playbooks/quality-bar.md`
