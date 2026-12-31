# Live-ops playbook

Read before starting any task. Entries are added by the curator with the manager's approval.

Lines marked (docs) come from Roblox's own pages, summarised in `vault/roblox-docs/`. The rest is common advice, not measured, unless it says otherwise.

Last reviewed: 2026-12-30

## Principles
- Publishing, uploads to the game page, prices, settings, ads and rollbacks are the manager's steps. Prepare everything up to the click and queue it as `BLOCKED: manager`.
- The first impression is the icon, the thumbnails and the title, and it must be honest. Roblox wants a custom thumbnail before it shows a game in Home recommendations, and shows a game less when the page doesn't match it or hints at a monetary reward. (docs)
- Updates serve the core loop. Work after launch is regular content, major updates, small improvements or bug fixes. Each should connect to what players already do. (docs)
- A pace you can keep beats a pace that impresses. Roblox suggests regular content every two weeks to a month and a larger update every two to three months. (docs) Updating faster than you can test ends in burnout and bugs.
- Content that most players finish at once forces the next release sooner. Put it at the end of progression, limit it in time, or run it through a season pass.
- Tell players when. A fixed, announced update time is said to work better than a surprise.
- Listen for the reason behind a request, in more than one place. For every player who speaks, many don't: watch what players do.
- A bad update can cost a game its players. Test before release and watch the first 48 hours.

## Checklists
**Release**
- The icon and thumbnails are custom, readable at small size, and show what the player does. The title says what the game is.
- A new player reaches the fun within the first minutes on a phone (the Friction pass in `quality-bar.md` was run).
- Funnel events for the first session are logged from the server. After the first published build, the manager confirms that each funnel fills; Studio can't show it.
- Age guidelines and policy were checked against today's official pages. Anything random that Robux can reach, directly or through bought currency, shows every outcome and its odds before purchase and is hidden from restricted players (`vault/roblox-docs/paid-random-items-policy.md`).
- A test group has played the release build. Saving, rejoining and purchases were checked.
- Save checks on the published game with two devices, reading the save record after each: rejoin while the leaving save is still running; join with the same account on a second server; "Shut Down All Servers" during play.
- Every paid item being retired is off sale before publishing.
- A soft launch plan: what to watch (how many leave at once, playtime, day 1 return) and what needs a fix before wider promotion.
- The manager's publish steps are on the board.

**Update**
- Which type is it: regular content, major update, small improvement or bug fix?
- How does it connect to the core loop?
- What does a new player see? An update must not bury the first session.
- What does it do to the economy? Estimate it with the game-designer.
- Announced ahead: date, time, what's coming, and where players will hear about it.
- Someone watches the first 48 hours for bugs and exploits, with a rollback plan ready.
- Afterwards, the numbers and player reactions are recorded for `/retro`.

**Cadence plan**
- A pace you can hold for months, with rest built in.
- The next three updates, where players can see them.
- Seasonal content chosen for this audience; holidays aren't the same everywhere.
- For a season pass: about a month long, about ten tiers, a week of rest between seasons, a catch-up boost at the end. (docs)

## Entries

### An icon, thumbnail and title that say what the game is
- **Do:** take the title from the game-designer's one-sentence concept. Brief the icon and thumbnails with the art-director in the game's style: the main action, a character, bright readable shapes, little or no text. Make several, compare them at real icon size beside typical competitors, and choose with the manager. Never promise Robux, and never show what isn't in the game. Prepare 2 to 5 thumbnails for Home: with two or more active, Roblox tests them and favours the best per group of players. The details page holds up to 10 images or videos. Refresh the page after an update.
- **Why:** the page is the first thing a player judges. One that doesn't match the game makes people leave and lowers recommendations.
- **Evidence:** Roblox docs, see `vault/roblox-docs/discovery-thumbnails-referrals-ads.md` (checked 2026-11-11).

### An update pace you can keep
- **Do:** fix the core loop first. Build one event format you can reuse (a timed goal, a reward, themed decoration) so each event costs little. Record update dates in `team/decisions.md` and announce them. Put an update tag in the title only when the update is real. Compare daily players, day 1 return and revenue around each update through `/retro`.
- **Why:** a steady pace gives players a reason to come back. One that slips doesn't.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### Every update says what a new player sees differently
- **Do:** for each update, write what a brand-new player will see differently. The default answer is "nothing, until they reach it". Every few updates, ask the manager to have someone new play the first session. When the game feels bloated, suggest an update that ties loose ends together instead of adding.
- **Why:** a growing game stays easy to start only if the first session stays simple.
- **Evidence:** Common advice, not measured.

### Live events run by the developer
- **Do:** plan the time (in the main audience's time zone), the length, what happens and what players can earn. Admin tools run on the server only, work only for the manager's account, check their input and keep a log; the qa-exploit-reviewer reviews them. Estimate first what a giveaway does to the economy. The manager runs the event. Watch for misuse for 48 hours after.
- **Why:** some developers say that being there at update time gave them their busiest moments.
- **Evidence:** Common advice, not measured. It needs the manager's time, so offer it; don't assume it.

### Soft launch, then grow
- **Do:** release quietly, collect what the first players hit, and prepare fixes daily in the first week. Start a small community early so the first servers aren't empty. Bring the numbers to the review date the producer set. Ads are the manager's decision: a way to learn, never the fix for a game that doesn't hold players.
- **Good to know:** ads don't change ranking in Recommended for You, and players who first came through an ad are left out of the ranking signals. Ads Manager needs age 13 or older and a verified email. Turning Robux into ad credits can't be undone. (docs)
- **Why:** launch bugs lose the first players for good, and ads for a game that doesn't hold players buy people who leave.
- **Evidence:** Common advice, not measured, for the soft launch; Roblox docs for ads, see `vault/roblox-docs/discovery-thumbnails-referrals-ads.md` (checked 2026-11-11).

### A test group before, and eyes on the first 48 hours after
- **Do:** a small group plays the release build first: the manager, friends, testers. Release when someone can watch, before the audience's busiest hours. For 48 hours, go through errors and numbers and look for unintended uses of new features. If it is bad, prepare the rollback at once and a plain message to players.
- **Also:** the published test with two devices is a dated task in `team/manager-todo.md` with the build version. Until it has run, it blocks the release of anything it covers (purchases, saves, two players on one thing). A small bug fix that touches none of those can go out without it.
- **Why:** every update can break saving, the economy or the first session. A checklist without a date never gets run.
- **Evidence:** Common advice, not measured; the "Also" line was seen in a live game.

### Retiring a paid item
- **Do:** ask the manager to take it off sale in the dashboard before you publish. Keep its id in a list in the receipt handler that answers `PurchaseGranted` and grants nothing, only so Roblox stops sending an old receipt again. Search for everything that still calls its remotes. Drop its saved fields in one data version with one migration step.
- **Why:** taking an item out of the shop screen doesn't stop the sale. A player can still buy it, pay Robux and get nothing.
- **Evidence:** found by reading code in one game.
- **For:** games that sell items.

### Check Managed Pricing after creating paid items
- **Do:** after passes or developer products are created or changed, have Monetization > Managed Pricing checked in Creator Hub: every item meant to use regional pricing is opted in, and the check for prices written into the game finds none.
- **Why:** a price written into the game silently keeps an item out of regional pricing and price tests.
- **Evidence:** Roblox docs for how it works (from summaries, 2026-12-10: check the menu path on the official page), see `vault/roblox-docs/managed-and-regional-pricing.md`. It doesn't show that revenue goes up.
- **For:** games that sell items.
