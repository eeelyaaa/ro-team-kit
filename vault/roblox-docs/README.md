# Roblox docs digests

One file per topic: notes on official pages and a few tools, in our own words. Prefer the official Roblox Creator documentation (create.roblox.com/docs) over forum posts or videos.

## Which digest

Pick by topic, then read only the headings you need (`grep -n '^#' <file>`): the longest are about 25 KB. The date is when the docs were last checked.

**Building in Studio and code**
- `2d-games.md` (2026-12-29, 6 KB): 2D games: orthographic camera, sprites, 2D particles, 2D physics, and which of them can be published
- `rojo-toolchain.md` (2026-12-21, 6 KB): Rojo (optional) and Studio MCP setup
- `engine-checks-assets-animation-import-remotes.md` (2026-11-11, 5 KB): Engine checks: asset ids, animation replication, 3D import, unreliable remotes, weak tables
- `instance-streaming.md` (2026-11-26, 4 KB): Instance streaming
- `input-action-system.md` (2026-12-20, 2 KB): Input Action System (InputContext / InputAction / InputBinding)
- `console-gamepad-and-ui-selection.md` (2026-12-01, 4 KB): Console, gamepad input and UI selection
- `performance-identify-and-improve.md` (2026-11-28, 3 KB): Performance: identify and improve (MicroProfiler, Developer Console, memory, rendering)
- `datastore-shutdown-and-session-locks.md` (2026-11-23, 2 KB): DataStores at shutdown: BindToClose, PlayerRemoving, session locks
- `party-handoff-teleports-and-tokens.md` (2026-11-23, 5 KB): Bringing two friends together across servers: teleports, join data, tokens
- `teleport-loading-screens.md` (2026-11-16, 4 KB): Teleports: a custom loading screen that stays up across the trip, reserved servers, failures
- `loading-screens.md` (2026-11-20, 6 KB): Loading screens: ReplicatedFirst, the default screen, PreloadAsync, teleports, what not to put on one

**Design tools and UI art**
- `figcraft-mcp.md` (2026-11-11, 7 KB): FigCraft and its MCP server
- `figma-to-roblox-ui.md` (2026-11-10, 6 KB): Getting a design into Roblox
- `badge-product-group-images.md` (2026-11-16, 3 KB): Images for badges, developer products and groups (communities)

**World, look, effects**
- `environment-art-and-set-dressing.md` (2026-11-29, 14 KB): Environment art and set dressing: Parts, meshes, ambient life, lighting, and Roblox's AI build tools
- `lighting-and-atmosphere.md` (2026-11-03, 5 KB): Lighting, Atmosphere and post-processing
- `vfx-auras-particles.md` (2026-11-27, 5 KB): VFX for auras and attack effects: ParticleEmitter, Trail, Beam, Highlight, PointLight, cost on phones
- `highlight-limits.md` (2026-12-01, 2 KB): Highlight: limits and cost
- `haptics-reduced-motion.md` (2026-11-28, 3 KB): Haptics, reduced motion and camera shake

**Models, avatars, hair, clothing**
- `higgsfield-3d-blender.md` (2026-11-10, 4 KB): Higgsfield for 3D, Blender and Roblox (optional tool)
- `avatar-accessories-and-layered-clothing-specs.md` (2026-12-20, 24 KB): Avatar accessories and layered clothing: official specs (Blender workflow)
- `custom-characters-editable-image-layered-clothing.md` (2026-12-19, 5 KB): Custom characters: EditableImage painting, sectioned meshes, layered clothing, loading Roblox items

**Sound**
- `audio-tools-earshot-higgsfield.md` (2026-11-25, 9 KB): Optional audio tools: earshot (sound effects and listening) and Higgsfield (music, voice)
- `audio-permissions-and-creator-store.md` (2026-11-20, 6 KB): Audio: which sounds an experience can play, Creator Store audio, imports
- `audio-api-objects-and-effects.md` (2026-11-25, 4 KB): Audio objects: players, emitters, listeners, wires, effects, acoustic simulation, text-to-speech

**Game design and money**
- `game-design-official.md` (2026-11-10, 12 KB): Game design: what the official Roblox docs say
- `monetization-fees-devex-passes-products.md` (2026-11-10, 8 KB): Monetization: Marketplace Fee, DevEx, passes and developer products
- `monetization-presenting-offers.md` (2026-11-19, 3 KB): Monetization: presenting offers honestly (discounts, limited-time offers, countdowns, minors)
- `managed-and-regional-pricing.md` (2026-12-10, 4 KB): Managed Pricing: regional pricing for passes and developer products
- `price-optimization-and-displayed-prices.md` (2026-12-04, 3 KB): Robux prices shown in the game: price optimization and dynamically scripted prices
- `paid-random-items-policy.md` (2026-11-25, 13 KB): Paid random items: odds disclosure and who may buy

**Analytics, badges, social**
- `analytics-funnel-events.md` (2026-11-13, 3 KB): Analytics: funnel events
- `analytics-funnels-and-events.md` (2026-11-13, 8 KB): Analytics: funnel, custom, economy events (plus invites, referrals, badges)
- `avatar-models-from-user-id.md` (2026-12-29, 2 KB): Avatar models from a user id: statues and champions, the 2027 joint change
- `badgeservice-awarding.md` (2026-11-18, 3 KB): BadgeService: awarding and checking badges from scripts
- `group-join-prompt-and-rewards.md` (2026-11-18, 4 KB): Group join prompt, membership checks, and rewarding a group join
- `social-invites-and-friend-joins.md` (2026-11-23, 7 KB): Game invites, launch data, join data and friend joins
- `social-rewards-policy.md` (2026-11-28, 5 KB): Rewards for joining a group, inviting friends, and logging in daily: what the official docs say
- `external-links-social-policy.md` (2026-11-17, 3 KB): External links in an experience: Discord, social media, PolicyService

**Release, events, ads**
- `game-page-icon-description-genre-maturity-audience.md` (2026-11-24, 10 KB): Game page: icon, thumbnails, description, genre, maturity questionnaire, Kids and Select audiences, devices, private servers, ad creative
- `discovery-thumbnails-referrals-ads.md` (2026-11-11, 9 KB): Discovery: Home recommendations, thumbnails, friend referrals, ads
- `experience-events-and-update-announcements.md` (2026-11-30, 5 KB): Experience Events (the event card with "Notify Me") and update announcements
- `experience-events.md` (2026-11-30, 4 KB): Experience Events (event cards, Notify Me) and the ads creative check
- `ads-manager-campaigns.md` (2026-11-30, 10 KB): Ads Manager: campaigns, goals, bidding, creatives, targeting, reporting, review
- `advertising-standards.md` (2026-12-01, 3 KB): Roblox Advertising Standards

## File format

```
# <Topic>
Checked: YYYY-MM-DD
Sources: <official doc URLs>

## Key facts
- ...

## Gotchas
- ...

## Example patterns
- ...
```

## Rules

- Date every digest. Treat anything older than about 3 months as stale and re-check it before relying on it for new work.
- Summarize in your own words; don't paste long passages from the docs.
- Note API deprecations and Studio-version-specific behavior when you see them.
- Put `Checked: YYYY-MM-DD` on the second line, and add the new file to the list above.
