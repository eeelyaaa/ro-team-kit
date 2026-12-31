# Game design: what the official Roblox docs say
Checked: 2026-11-10 (re-check by about 2027-02-10)
Sources (all under https://create.roblox.com/docs):
- /production/game-design (index)
- /production/game-design/design-for-roblox
- /production/game-design/core-loops
- /production/game-design/prototyping
- /production/game-design/onboarding
- /production/game-design/onboarding-techniques
- /production/game-design/introduction-to-quest-design
- /production/game-design/ui-ux-design
- /production/game-design/monetization-foundations
- /production/game-design/contextual-purchases
- /production/game-design/season-pass-design
- /production/game-design/balance-virtual-economies
- /production/game-design/liveops-essentials
- /production/game-design/content-updates
- /production/game-design/analytics-essentials
- /production/analytics/retention
- /production/analytics/monetization
- /discovery

Limits of this check: pages were read through a summarizing fetch tool, not line by line. The pages show no last-updated date. `/production/game-design/subscription-design` was not read. Every page also has a raw `.md` version (add `.md` to the URL), which is the better source if a detail matters.

Anything here is `docs`-level evidence. The docs name other studios' games as examples; those names are left out.

## The platform (Design for Roblox)
- Players hop between games often, usually with friends. Most play on mobile and are sensitive to friction and load times. The audience skews young and is getting older.
- Two kinds of player: "tourists" who sample many games, and "locals" who settle into a few and form the engaged base. Most locals start as tourists, so design and monetize for both.
- Single-player games often struggle to build and keep an audience.
- Get players into the fun quickly. Long, detailed tutorials make them leave. Keep tutorials as visual as possible, which also helps young readers and translation.
- Match the conventions of your genre: the closer you are to popular games in it, the less you must explain. Iterating on proven designs is a valid strategy, and so is weirdness.
- Fun matters more than visual fidelity for younger players.
- Build social features into gameplay (parties, trading). Players become content for each other. Don't let design or pricing block friends from playing together.
- Keep the standard avatar unless there is a good reason not to.
- Design for streaming: can a creator make fun content with this, and involve friends? One example hides the UI for recording.
- Engine: put low-end performance first, prototype with simple parts, design UI for mobile first, bind gamepad and keyboard, test UI against chat and the player list, reuse common patterns (inventory slots along the bottom), and prefer icons to text.

## Core loop
- A core loop is "the central gameplay through which an entire game is built". Three parts: the **minute-to-minute interaction**, the **most repeated set of actions** (usually the defining mechanic), and a **progression engine**. Without the third, the game becomes repetitive and shallow.
- The page's example cycle is explore, fight, upgrade. It gives no numbers.

## Prototyping
- Paper prototyping: minutes to start, good for seeing how systems interact and for UI layouts. Risks: nothing is reusable, and physical play can feel more fun than the real thing (false positives).
- Studio prototyping: quickly playable and shareable, work carries forward, and it shows early whether the idea can be built. Slower to iterate across many systems.
- Keep prototypes fast and focused on one aspect. Explore the core loop, UI and controls, game rules, and edge cases. Playtest several times with the team, then with friends and wider.

## Onboarding (first-time user experience)
- Success is measured by day 1 retention and by onboarding goals. Treat the first minutes as a funnel and find the step where players drop.
- Three goals: **teach the essentials** (controls and the core loop, including why), **get to the fun quickly** (the retention page says ideally within 5 minutes), and **leave players wanting more**.
- Levers for fast fun: early progression (keep the first level thresholds low), social motivators, and free starter items or currency.
- Before onboarding ends, show the range of content and give short, mid and long-term goals, placed where they are seen often. End on a deliberately designed "moment of joy": a reward with animation and effects.
- Three techniques:
  - **Visual elements:** arrows, highlights, trails, in-world signs. Place them in the line of sight, keep them until the step is done, and dim the rest of the screen for a spotlight. They need no translation.
  - **Contextual tutorials:** teach a feature when the player first meets it, not up front. Lower load, faster to the fun.
  - **Timed hints:** show help only to players who haven't done the step after most players have. The docs' example: most players press the button within 10 seconds, so the hint appears at 11.
- Feedback for every action, or players think the action failed or the game is broken.
- Tune with Experiments (A/B tests) and Configs (live values without a server restart).

## Quests, achievements and dailies
- A quest is an objective, a quantity and a reward. Quantity is the difficulty lever, and harder quests need better rewards.
- Uses: goals, surfacing features, tutorials, session variety, a steady drip of resources, urgency, progression, new ways to play, story.
- Goal lengths: short (one session; dailies must be short), mid (days to weeks), long (months; many achievements).
- Dailies are a reliable, small currency source that brings players back. Scarce or grindy sources make players feel the economy is unfair.

## UI and UX
- UI principles: **prioritization** (show what the player needs now; change buttons by context), **attention** (color, size, space, proximity, movement, all in moderation), **visual language** (consistent shapes and colors, documented in a style guide), **conventions** (X closes, gray means unusable, a lock means not yet earned), and **consistency**.
- Buttons sit in a container so they stand out. Headers are larger and bolder. Legibility decides the font.
- UX: know the audience (age, device, experience, genre, play style). Make interactions need little explanation, using conventions, metaphors and feedback.
- **Friction** is the effort to reach a goal. Count the steps and cut them. Draw a flow chart of each task to find missing steps and pain points.
- The page does not mention wireframes, Figma, or any design tool. The season pass page does say wireframes help teams stay consistent.

## Monetization
- Each item answers what is sold, where, and how. It needs a clear purpose and a truthful description.
- Item types: durable or consumable; enhancement or expression.
- A good shop is **integrated** (easy to find, matches the UI, quick to enter and leave), **contextual** (shows what the item is for), and **inviting** (worth browsing, kept fresh with new or rotating stock).
- A starter pack is an offer a new player sees in the first few minutes. It should not be on the very first loading screen.
- **Contextual purchases** ("right item, right time") appear outside the shop: in play (only where play can pause for the purchase flow), before play, in the lobby on 3D objects, as complementary pairs, and in UI (badges, loading screens, modals). Limit prompts, bundle related items, and never stack modals.
- Analytics page: payer conversion is the share of daily users who pay; ARPPU is revenue per paying user; ARPDAU combines both. To raise conversion: check prices and shop visibility, add a welcome offer or first-purchase discount, and fix the purchase funnel. To raise ARPPU: repeatable purchases, more of what sells, seasonal items. To raise ARPDAU: a range of price points, and better retention. Plan monetization early.
- No page gives price points or benchmark percentages.

## Season pass
- A limited-time, quest-based track with a free pass and a premium pass. Start with about ten tiers and a one-month season, and rest at least a week between seasons.
- Auto-enroll everyone. Show mission progress, tier progress, rewards, and time left.
- Missions unlock and reset daily, vary in category and difficulty, never require paid currency, and leave time for free play.
- Tier rewards are desirable but small. The final reward is a new asset, shown in 3D in the world, and retired after the season.
- Players claim rewards with a button (unclaimed ones are granted at season end). Players who upgrade mid-season get the premium rewards for tiers already done. Add a catch-up boost in the last week.

## Economy balance
- Track who buys what, what earns currency, and earned against purchased currency.
- Estimate an event's effect with expected value (each reward times its chance) before launch. The docs' cautionary example: an event that flooded players with currency, after which currency sales fell.
- Plan a sink for every new source. The safest event design uses a separate event currency and event shop.

## LiveOps and content cadence
- Four parts: content cadence, major updates, quality-of-life improvements, bug fixes.
- **Cadence content** reuses existing systems (new pets, vehicles, maps, quests, color variants). Keep it under about three weeks of effort. Many games release every two weeks to a month. The retention page says smaller updates every 2 to 4 weeks and larger ones every 2 to 3 months.
- Content should not be used up at once: put it at the end of progression, make it limited-time, or run it through a season pass.
- **Major updates** add systems: social, competitive, collections, live events.
- Fix bugs by severity, effort and reach.
- Listen for the reason behind a player request, tie every addition to the core loop, and be realistic about the team's pace: "prioritize mental health".

## Retention (analytics page)
- Day 1: clear and fun core loop, a brief tutorial or tooltips, a joyful moment after the first loop, fun within about 5 minutes, and stable performance across devices. Track each first-session step as a funnel.
- Day 7: a progression system with short and long goals, content variety, and balanced pacing. Measure how players are spread across levels.
- Day 30: an end game, regular content, and social mechanics (trading, parties, guilds, PvP, leaderboards).
- No benchmark percentages are given. Dashboard benchmarks need 100+ daily users (see `monetization-fees-devex-passes-products.md`).

## Discovery signals (re-read 2026-11-10)
- Measured only for users who join from Recommended for You. Per-user averages, so small games aren't penalized.
- Most important: **play through rate**, **first play bounce rate** (sessions under 60 seconds, and 61 to 180 seconds), **play days per user** (day 1, days 2 to 7, days 8 to 28), **playtime per user** (capped at 60 minutes per user, per game, per day).
- Also important: intentional co-play days, qualified play sessions, spend days, Robux spent per user.
- A custom thumbnail is required to be recommended at all. Thumbnails and titles must match the game; titles that imply Robux rewards are deprioritized.
- More, checked 2026-11-11, in `vault/roblox-docs/discovery-thumbnails-referrals-ads.md` (the thumbnail rule is stated for Home recommendations; thumbnail personalization; the June 2026 change to 28 days; referral rewards; Ads Manager).

## Gotchas
- The docs describe fear of missing out only as "scarcity encourages engagement" for limited-time content. They do not endorse fake urgency, and they pair every monetization page with clarity and truthful descriptions.
- "Get to the fun within 5 minutes" is on the retention analytics page, not the onboarding page.
- None of these pages cover paid random items or age rules. See `monetization-fees-devex-passes-products.md` for `PolicyService`. Paid random items are now in `vault/roblox-docs/paid-random-items-policy.md` (2026-11-11).

## Using this
- When a YouTube claim and this digest disagree, the digest wins until a result from your own game says otherwise.
