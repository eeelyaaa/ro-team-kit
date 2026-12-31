# Discovery: Home recommendations, thumbnails, friend referrals, ads
Checked: 2026-11-11 (re-check by about 2027-02-11; the recommendation signals changed in June 2026, so re-check before any launch plan)
Sources:
- https://create.roblox.com/docs/discovery (how recommendation works, key signals, issues that limit exposure)
- https://create.roblox.com/docs/discovery-faq
- https://create.roblox.com/docs/production/publishing/thumbnails (thumbnails and thumbnail personalization)
- https://create.roblox.com/docs/production/promotion/invite-prompts
- https://create.roblox.com/docs/production/promotion/referral-system (Friend Invite Reward System)
- https://create.roblox.com/docs/production/promotion/ads-manager
- Official announcement, not a docs page: https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575 (dated 2026-06-15)

Extends the "Discovery signals" section of `game-design-official.md`.

## Key facts

### Home recommendations
- A custom thumbnail is required for a game to receive impressions from Home recommendations. A game with only the default thumbnail is not eligible. This is about Home recommendations; the page does not say it blocks search or the other sorts.
- Signals, measured on users who joined organically from Recommended for You: play through rate, first play bounce rate (sessions under 60 seconds, and 61 to 180 seconds), play days per user, playtime per user (capped at 60 minutes per user, per game, per day), intentional co-play days, qualified play sessions, spend days, Robux spent per user.
- Windows named for play days and playtime: Day 1, Days 2 to 7, Days 8 to 28.
- The 7-day to 28-day change is in the official announcement of 2026-06-15 ("rolling out today"), not on the docs page. The same post removed qualified play through rate and added play through rate and first play bounce.
- A new game does not have to wait 28 days. The FAQ says early signals count at once and the algorithm tests a game daily on a moving window.
- Intentional co-play days count returns to play with friends through join, invites, or private servers.
- Metadata that implies any kind of monetary reward is not prioritized for recommendations. The docs' own example is a title that leads with Robux. Highly mismatched metadata and content is not recommended and is less visible in search. Games that are near copies of others are not prioritized.

### Thumbnails
- Up to 10 images or videos on a game's details page. 16:9, ideally 1920x1080. Formats: jpg, gif, png, tga, bmp.
- Thumbnail personalization (Home page tab, "Edit active thumbnails"): activate 2 to 5 thumbnails. It starts only with 2 or more active. Roblox shows each to a random set of users, then gives most impressions to the best performer in each user group. With one active thumbnail, everyone sees that one.
- Personalization uploads: under 3 MB and 1920x1080.
- Roblox reports an average rise of 8.5% in qualified play through rate from personalization in its own testing.
- Video thumbnails: reviewed, must show real gameplay, no voice-over, narration, or music with lyrics. Free, with a quota of 3 uploads a month; rejected videos still count against it. Not shown on Xbox, PlayStation, or VR.
- No Robux cost is listed for images.

### Friend invites and referral rewards
- There is no on/off "friend referrals" setting that hands out rewards. The Friend Invite Reward System has two parts the team builds and configures:
  1. Server code. `Player:GetJoinData().ReferredByPlayerId` is filled in for every kind of invitation. Read it in `Players.PlayerAdded`, check it is not nil and not 0, then run the game's own reward logic for the inviter and the invitee.
  2. A reward banner set up in Creator Hub (Creations, the game, Engagement, Referral Rewards): icon, reward name, start and end dates, optional description and limit. One banner can be published at a time, and it must describe what the game really gives. It appears at the top of the friend invite window.
- Eligible: any game live for at least one day that follows the Community Standards. Invite links do not expire and can go to people not yet connected on Roblox.
- Abuse guidance from the docs: reward each invitee once (store a flag in a DataStore), add a cooldown per inviter, watch for unusual activity.
- Invite prompt: call `SocialService:CanSendGameInviteAsync()` in a `pcall`, then `SocialService:PromptGameInvite()` with an optional `ExperienceInviteOptions` (`PromptMessage`, `InviteUser`, `InviteMessageId`, `LaunchData` up to 200 characters). The invited player's server reads launch data from `Player:GetJoinData()`; it can take a few seconds to appear.

### Ads Manager
- Access: age 13 or older and a verified email. No ID check is listed for Ads Manager itself.
- Any user aged 13 and above can convert Robux to ad credits. The conversion is permanent and cannot be reversed. Minimum 1 ad credit. Card payment is for users 18 and above.
- A campaign is shown on Home and in search results.
- "Running ads does not affect how your game ranks in Recommended For You." The FAQ adds that engagement, retention and spending from users first acquired through ads are left out of the ranking signals, and that sponsored tiles are not ranked as Recommended for You candidates.

### Ads Manager campaigns
See `ads-manager-campaigns.md` (newer: goals, creatives, reporting).

## Common claims checked against the docs
| Claim seen in videos | Verdict | Note |
|---|---|---|
| No custom thumbnail, not on Home | Confirmed | Stated for Home recommendations |
| Upload up to five; each player sees the one they are most likely to click | Partly confirmed | 2 to 5 active thumbnails for personalization (10 allowed on the details page). Roblox picks the best performer per user group, not per single player |
| Friend referrals are a setting you turn on, with a reward toggle | Wrong | Real feature, but the game writes the reward code and the manager sets up a banner. No toggle grants rewards |
| Friends who play together stay almost twice as long (1.9x) | Not in the docs read | Co-play is a ranking signal; no figure is given anywhere read |
| 13 or older can turn Robux into ad credits; the ad shows on Home and in search | Confirmed | Also needs a verified email; conversion cannot be undone |
| Leaving in the first minute is a bad sign | Confirmed | First play bounce, under 60 seconds |
| It checks for 28 days | Confirmed | Windows are on the docs page; the June 2026 date comes from the official announcement |
| "Free Robux" in a title is ranked lower | Confirmed for recommendations | Metadata implying a monetary reward is not prioritized |

Ads do not lift Recommended for You ranking, and players who arrive by an ad do not count toward the signals. Ads buy visits, not standing.

## Gotchas
- The details page allows 10 thumbnails; personalization uses at most 5 of them. Two different numbers.
- The reward banner and the code are separate. A banner that promises what the code doesn't give is a mismatch the docs warn about.
- A referral reward is a faucet: it needs a place on the economy sheet and an abuse check (alternate accounts).
- Creator Hub steps (thumbnails, banner, ads, ad credits) are the manager's. Agents prepare the art, the code and the wording.
- The 1.9x figure and any "retention multiplier" for friends are unsourced. Don't quote them in requirements.
