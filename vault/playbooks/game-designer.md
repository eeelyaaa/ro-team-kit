# Game designer playbook

Read to the end of "Always". Then read only the sections your task touches (`grep -n '^## ' vault/playbooks/game-designer.md` gives the line numbers).

| If the task touches | Read the section |
|---|---|
| writing a requirement (loop, first session, economy, map needs, playtest questions) | Worksheets: only the sheet you are writing |
| `/ideate`, options, "what next" | Ideation pass |
| a new game, a new mechanic, other players | Concept and core loop |
| onboarding, goals, quests, new systems in a live game | First session and progression |
| currency, drops, anything sold | Economy and monetization |

Each entry says what supports it: seen in a live game, Roblox docs, tested in Studio, or common advice that nobody here measured. An entry applies to all genres unless it has a Genres line.

Last reviewed: 2026-12-30

## Always
- **The manager's brief is the design.** Build what was asked. Offer other techniques as separate, optional suggestions that say how sure we are of each, and never swap the manager's idea for a "proven" one.
- **Fun is found by playing, not by planning.** Agents can't judge it. Get something playable in front of the manager early, and write precise playtest questions.
- **The core loop is the game.** It is what most players do most of the time. Every system must attach to it; what doesn't attach is a second game and goes to the backlog.
- **A loop needs an engine.** Progression should change what the player can do or where, not only make numbers bigger.
- **The first session decides whether there is a second.** Teach by doing, show don't tell, reach the fun in minutes, and end with the player aware of what they haven't reached yet.
- **Other players are content.** Ask what a second player adds to every loop.
- **Retention before monetization, and both measured over weeks.** Roblox's discovery looks at 28 days of behavior.
- **The fairness line is set per game.** Read it in `team/brief.md`, and ask the manager and write it there if it is missing. See "Set the fairness line per game".
- **Numbers on paper, checked in play.** Earn rates, prices, drop chances and time to first upgrade are written down and then measured in Studio.
- **Other studios' games are sources, not specs.** Use the structure of a genre. Keep other games' names, assets and layouts out of requirements.

**Before you call it done**
- The loop sheet exists and the one-sentence concept has no second "and".
- A new player can start the first action with no reading, on a phone.
- Every reward source was checked for unlimited repetition.
- Nothing essential is behind a purchase, and the initial fun isn't behind progression.
- Each suggestion in the requirement says how sure we are of it.
- Numbers were measured in play mode and the measurements are in the verification report.
- The patterns applied are listed in `team/decisions.md`.

## Worksheets
Write these into `projects/<game>/team/requirements/`, or during a pitch into the pack's `brief.md`. Short is fine; missing is not.

**Loop sheet** (every game, and every feature that touches the loop)
1. Concept in one sentence. Fantasy as a verb: the player ___.
2. Primary loop (second to second), secondary loop (minute to minute), long loop (session to session).
3. The progression engine: what each completed loop changes.
4. What the player is doing at minutes 1, 5, 10 and 20.
5. What a second player changes.
6. What is deliberately left out of the first version.

**First-session map**
- Each step from joining to the first reward: what the player does, what teaches it (a visual cue, not text), and the expected seconds.
- The funnel step for each step, named after the player's action (`FirstSeedPlanted`, not `Step2`), for the scripter.
- The moment of joy that ends the session.
- Three things the player has seen and can't yet do.

**Goals**
- This session, the next few sessions, weeks from now. Where each is shown.

**Economy sheet**
- Every source and sink with rates for a new player and a late player.
- Time to the first upgrade and to each milestone.
- For a shop or a tycoon: what customers ask for per minute against what the player can make per minute, after each purchase. An upgrade to the side that isn't the limit feels like nothing.
- Expected value for anything random: each reward times its chance, added up.
- What an event or a new product would add, and the sink that balances it.

**Monetization sheet**
- Each item: what it is, where it is offered, when, and whether it is speed, convenience, expression, or power.
- Pass (a lasting perk) or developer product (something bought again and again), and why. The power list is checked against the game's fairness line; anything unclear goes to the manager.
- Prompts per session, and the cap.
- Policy checks done (paid random items, age rules), with the docs page and date.

**What the map must hold** (every new game, for the map plan in `/pitch` step 3)
Written into the pack's `map/map.md` before the layout is drawn, from the manager's words and the picked loop.
- Every station of the core loop, and the order a player visits them.
- How often each trip happens, and the target travel time for it (a trip made every loop stays short).
- What the first session walks through, in order, and what the player sees from spawn.
- What unlocks later and where it sits, so it can be seen before it is reached.
- Players per server, and what they share or compete for on the map.

**Playtest questions**
- Five or fewer, specific, answerable by playing: "After the first sale, did you know what to do next?" not "Is it fun?".
- A table for a silent observer: step, hesitated, seconds, quit.

## Ideation pass (`/ideate`)
1. Restate the manager's request as **the brief**. It doesn't change in this pass.
2. Read `vault/patterns/INDEX.md` for the topic and genre, the game's `team/brief.md`, `team/lessons.md`, and past `team/decisions.md`, so nothing already rejected is offered again.
3. Offer two to four **options** for building the brief: what the player does, the cost in roles and time, the risk.
4. List up to five **suggestions from the vault**: pattern file, how sure we are, what it adds, what it costs. Mark each optional. Lead with what was seen in a live game or in the Roblox docs, and say "unverified" out loud.
5. List **cautions** once: anything in the brief that the docs, policy, or a well-supported pattern warn about.
6. The manager picks. Record accepted and declined suggestions in `team/decisions.md`, so `/retro` can test the accepted ones and nobody offers the declined ones again.

## Concept and core loop

### One sentence, no instructions
- **Do:** write the concept in one sentence at the top of the loop sheet, with the fantasy as a verb the player does. If it needs "and" more than once, tell the manager which part looks like a second game. Test the start: at spawn, the first action is visible and reachable with no reading, on a phone.
- **Why:** a stranger decides from the name and thumbnail, and a new player decides in seconds.
- **Evidence:** Common advice, not measured. Some good games need a little teaching; then keep it short and visual.

### Prove the idea with the smallest playable version
- **Do:** for a new game or a large feature, write the one thing a prototype must prove ("is dodging the chaser fun for five minutes?") and offer that slice as a first milestone. It is built from plain blocks, stops after the Function pass, and the manager plays it before anything is built around it. If the manager wants the full version built as specified, build it.
- **Why:** playing finds what planning can't, and plans on paper look better than they play.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### Write the core loop in three parts, with a progression engine
- **Do:** on the loop sheet, write the minute-to-minute action, the most repeated set of actions, and the progression engine: what each completed loop changes for the next one. Progression changes reach, speed, options, or the action itself, not only the size of the numbers. Each completed loop gets feedback and a reward, and the scripter logs loop completions.
- **Why:** it is Roblox's own definition of a core loop, and a loop that only scales numbers is what players call grind.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### Feel pass on the main action first
- **Do:** name the primary action (what the player does every second) on the loop sheet. Ask the scripter to build only that in a grey test place and the animator-vfx to add first-pass feedback. The question for the manager: with no goals or rewards, do you keep doing it? Only then add the level, the round, and the long-term goals.
- **Why:** systems built around an action that isn't enjoyable can't rescue it.
- **Evidence:** Common advice, not measured. In tycoons and incrementals the feel is in the response to the tap and in what the numbers do.

### Does it feed the main mechanic?
- **Do:** name the main mechanic and list the decisions it creates for a new player and for a player ten hours in. For each proposed feature ask whether it gives that mechanic more to do or is a second game. Flag second games to the manager and suggest the backlog. A deliberately complex game is a valid brief.
- **Why:** features that don't connect to the loop often go unused.
- **Evidence:** Common advice, not measured.
- **Genres:** simulator, tycoon, incremental. A useful question elsewhere.

### Say what a second player adds, and test alone and in a group
- **Do:** for the core loop, write what a second player changes. If the answer is nothing, suggest one shared thing: a visible result, a shared goal, a handoff. Players share one space unless the brief needs privacy, and friends can always join each other. Ask for two playtests, one person alone and then a group. Anything that touches another player's progress goes to the qa-exploit-reviewer. A reward for inviting friends is a feature and a source in the economy: list it as an optional suggestion, never add it unasked, and pay the inviter only after the new player reaches a small milestone, so empty alternate accounts earn nothing (`vault/roblox-docs/social-invites-and-friend-joins.md`, `vault/roblox-docs/social-rewards-policy.md`).
- **Why:** the docs treat social play as a first-version concern, and solo and group play can feel like different games.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### Player-to-player interaction: start with giving and showing
- **Do:** when a game ties players' progress together, begin with low-stakes interaction (visiting, gifting, friendly competition) before anything that takes progress away. Keep all of it on the server with every request validated, give protection, limits or recovery for anything that can be lost, and route it to the qa-exploit-reviewer before release.
- **Why:** other players affecting your progress gives reasons to return and to bring friends, and mechanics that take things away drive off new and young players.
- **Evidence:** Common advice, not measured.
- **Genres:** simulation, tycoon, and others with persistent progress.

### Familiar base, one meaningful twist (as an option)
- **Do:** when the manager asks for ideas, include at least one option that keeps a known genre's controls and conventions and changes one or two blocks that matter: the fantasy, or one mechanic the genre hasn't had. Search the platform to check the twist isn't already common. Use the structure of a genre, never a specific game's assets, layout or scripts. The manager's own idea outranks any "proven" base.
- **Why:** players start faster in something they already understand, and a renamed copy of a hit enters the most crowded space with nothing to offer.
- **Evidence:** Common advice, not measured.

### Optional check: one moment worth filming
- **Do:** as an optional line in a requirement, name one moment from the core mechanic that would make a good ten seconds of video: a near miss, a rare result, something one player does to another. Make it visible to players nearby and hand the exaggeration to the animator-vfx. Keep the cost to the player on the receiving end small and the tone playful.
- **Why:** clips and friends watching are how games spread.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

## First session and progression

### Map the first session as a funnel
- **Do:** write the first-session map: every step from joining to the first reward, the visual cue that teaches it (an arrow, a highlight, a trail, a sign in the player's path), the expected seconds, and the funnel event for the scripter. Aim for fun within about five minutes. Teach later features when the player first meets them. Name each step after the player's action. Beyond onboarding, list the other questions worth a funnel (the first round, the first shop visit, an upgrade path), one funnel per question and no more than ten in the game. After release, ask the manager for the funnel numbers, starting with the step the dashboard marks as the biggest drop, and change one step at a time.
- **Why:** the step where most players drop is the one to fix, and players learn from what they see, not from text.
- **Evidence:** Roblox docs, see `vault/roblox-docs/analytics-funnel-events.md` (checked 2026-11-13).

### End the first session with goals in sight
- **Do:** list one goal for this session, one for the next few, and one that takes weeks, and say where each is shown. From spawn, show something the player can't reach yet. Show requirements before they can be met. End onboarding on a designed moment of joy and a clear next aim. Don't tease what will never come, and check in play mode that each goal is reachable at the pace the game really gives.
- **Why:** the first session has to prove there is more than one session can reach.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### Quests in three lengths as a steady drip
- **Do:** write dailies that finish in one session, chains that take days, and achievements that take weeks. Use quantity as the difficulty lever and scale the reward with it. Point quests at features players haven't tried. Balance daily rewards on the economy sheet, rotate dailies, and never require paid currency for a quest. Reward showing up; whether a missed day costs the player anything is a question for the manager in each game.
- **Why:** quests give every session a goal and a small, reliable income.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.

### New systems attach to a gate
- **Do:** attach each new system to a gate (a level, an area, a quest), balance new early items against the starting ones, and put permanent new content at the end of progression, where veterans run out of goals. Hint at the depth in the first session so it gets found.
- **Why:** a growing game stays easy to start only if the first session stays close to what it was at launch.
- **Evidence:** Common advice, not measured.
- **Genres:** all live games.

## Economy and monetization

### Set the fairness line per game
- **Do:** at the start of each game, ask the manager what may be sold and write a "Fairness line" in `team/brief.md`. A sensible starting point: in a strategic or competitive game, nothing sold gives an advantage over other players. In an obby or a similar game, where paying changes only the buyer's own run, paid skips and boosts are fine. When a game mixes both (an obby with a race mode, a tycoon with raids), ask. Raise streaks that punish a missed day, timers built to be skipped, and stacked prompts once per game as cautions, then build what the manager decides.
- **Why:** players resent paid power most where it beats other players.
- **Evidence:** Common advice, not measured. Developers disagree, and some top earners use the techniques flagged here, which is why the manager decides per game.

### Sources, sinks and expected value before anything ships
- **Do:** keep an economy sheet per game: every source with its rate for a new and a late player, every sink, time to the first upgrade and to each milestone. For anything random, work out the expected value (each reward times its chance, added up). Costs rise with level. Events get their own currency and shop. Check every source for unlimited repetition, then measure earn rates and rolls in play mode.
- **Why:** an unbalanced source or a missing sink breaks an economy, and a product that sells currency is also a source.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.
- **Genres:** any game with a currency.

### Sort every product: speed, convenience, expression, power
- **Do:** list each product under one of the four. The core game stays playable without paying. Everyone gets the basic version of each convenience, and the better one is sold. Power items follow the game's fairness line. Tier what already sells (a mid and a top version) before inventing new products.
- **Why:** many long-lived games are free to play and sell speed, priced so many players spend a little.
- **Evidence:** Common advice, not measured. Be careful with selling automation (auto-collect, for example): it can sell well, and it can also hollow out the loop.
- **Genres:** all games with purchases.

### Name the moment each product is needed
- **Do:** on the monetization sheet, name the moment and place each product's value is felt, and give it an entry point there besides the shop. Write the cap on prompts per session. Keep the free path at least as visible as the paid one.
- **Why:** Roblox calls these contextual purchases: the right item at the right time. The docs also say to limit prompts.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.
- **Genres:** all games with purchases.

### One small, good-value first offer
- **Do:** when the game sells anything, plan one starter pack: priced low for the game, holding things the player already wants after one loop, with at most two more tiers. Show it after the first completed loop, never on the first loading screen. State exactly what is in it and run it through the economy sheet. A countdown timer on it is the manager's call per game.
- **Why:** the aim is a first purchase that feels good, not a large one.
- **Evidence:** Roblox docs, see `vault/roblox-docs/game-design-official.md`.
- **Genres:** all games with purchases.

### Repeatable products tied to a real need (an experiment)
- **Do:** make lasting perks passes, and things used up developer products. Ship a small set of repeatable products tied to something the loop really needs again and again. Never aim for a product count. Compare the split of revenue between products and passes before and after, through `/retro`.
- **Why:** top earners list far more products than passes.
- **Evidence:** Common advice, not measured, and the weakest kind: it counts listings, not sales. Your own numbers decide this one.
- **Genres:** all games with purchases.

### Anything random that Robux can reach shows its odds
- **Do:** for each random item (egg, wheel, crate, spin), write the outcome table with percentages that total 100%, and mark whether Robux can buy it directly or through a bought currency, key or spin. If it can: every outcome and its odds are shown before purchase, a luck boost states its effect in numbers and the shown odds update while it runs, and restricted players get a non-random route or don't see it. Record the docs page and date on the monetization sheet. If an outcome gives the player nothing, read the official announcement first: a rule that every outcome must give some benefit is reported, and the docs summary says what is confirmed.
- **Why:** it is Roblox policy, and a table written at design time is what the scripter and gui-designer both build from.
- **Evidence:** Roblox docs, see `vault/roblox-docs/paid-random-items-policy.md` (re-check by 2027-02).
- **Genres:** any game with a paid random item.

### Word offers honestly, and check a pool against its slots
- **Do:** a pack at one price all year states what its contents cost separately. A discount is real only if the same items sell at full price at other times. A stated last day must be true in every time zone: ending the sale at 12:00 UTC the day after does that. A rotating offer's countdown is its real reset. When a shop shows items by slot, count the pool per slot whenever the pool changes: with 12 common swords sharing one slot and two epic ones showing daily, players almost never see most of the commons. When an offer's contents depend on what the player owns, write the replacement rule, including what happens when nothing is left.
- **Why:** Roblox's monetization page forbids false discounts, inaccurate timers and false scarcity, and a lopsided rotation hides most of the pool.
- **Evidence:** Roblox docs for the wording rules, see `vault/roblox-docs/monetization-presenting-offers.md` (checked 2026-11-19). The slot count and the replacement rule: Tested in Studio. Nothing here is evidence about what sells.
- **Genres:** all games with a shop.

### Regional pricing on by default; prices on the sheet are proposals
- **Do:** set one default Robux price per pass or developer product on the monetization sheet and mark `regional: on` beside each. Flag any item the manager wants at one fixed price everywhere, and say why. Sheet prices are what the manager sets in the dashboard, never numbers the UI or code holds. If the game has paid gifts or trades between friends, ask the manager once how to handle players in regions with different prices (block or allow) and log it in `team/decisions.md`.
- **Why:** Roblox's Managed Pricing adjusts regional prices to between 30% and 100% of the default and opts new items in. Prices written into code show the wrong numbers and block the opt-in.
- **Evidence:** Roblox docs, see `vault/roblox-docs/managed-and-regional-pricing.md` (read through search summaries 2026-12-10; read the page itself before relying on exact numbers). It says nothing certain about revenue.
- **Genres:** all games that sell items.

## Open questions
- Which of the "common advice" entries hold up in your own game? Each `/retro` should test at least one.
- What first-session length and step count works for your audience and genre?
- Where does the manager draw the line on streaks that punish a miss, countdowns on offers, timers built to be skipped, and random rewards? Ask once per game and record it in `team/brief.md`.
- How do loops designed for phones differ from the console examples most general design sources use?
- How do your Creator Dashboard numbers look against Roblox's benchmarks? Ask the manager for them.

## Sources
- `vault/roblox-docs/game-design-official.md` (core loops, prototyping, onboarding, quests, monetization, season pass, economy, LiveOps, retention, discovery)
- `vault/roblox-docs/monetization-fees-devex-passes-products.md`
- `vault/roblox-docs/monetization-presenting-offers.md`
- `vault/roblox-docs/managed-and-regional-pricing.md`
- `vault/roblox-docs/paid-random-items-policy.md`
- `vault/roblox-docs/discovery-thumbnails-referrals-ads.md`
- `vault/roblox-docs/analytics-funnels-and-events.md`
- `vault/patterns/INDEX.md`
- `vault/playbooks/quality-bar.md`
