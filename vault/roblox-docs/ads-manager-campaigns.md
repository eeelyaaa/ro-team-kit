# Ads Manager: campaigns, goals, bidding, creatives, targeting, reporting, review
Checked: 2026-11-30 (re-check by about 2027-01-15, and before every campaign: the live Ads Manager form can be ahead of the docs)
Sources (read through a summarizing fetch tool, wording paraphrased; no page shows a last-updated date):
- https://create.roblox.com/docs/production/promotion/ads-manager (live page)
- https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/ads-manager.md (the same page's source, read the same day: agrees with the live page)
- https://create.roblox.com/docs/production/promotion/advertise ("Advertising for creators": the Hypershot case study)
- https://create.roblox.com/docs/production/publishing/thumbnails (video rules, re-read)
- https://create.roblox.com/docs/production/publishing/kids-and-select (re-read)
- Official announcement, not a docs page: https://devforum.roblox.com/t/ads-manager-rdc-recap-earnings-roas-reporting-incrementality/4909790 (2026-10-02)
- **Not read** (HTTP 403 to automated fetches): the Advertising Standards help article
  https://en.help.roblox.com/hc/en-us/articles/13722260778260. A person reads it in a browser before any campaign.

## Key facts

### Access and money
- Age 13+ and a verified email. Group games: switch to the group in Creator Hub; the **Group Ad Manager** permission gives
  access, **Group Revenue Manager** is needed to turn group earnings into ad credits and to turn on auto-reload.
- Pay by card (18+; a $1.00 hold refunded within 7 business days; first-time card users are charged $5 at submission) or
  ad credits (13+, minimum 1 credit). **Robux to ad credits cannot be reversed.** Group ad accounts and under-18 users pay
  with ad credits only. The payment method cannot be changed after publishing. Unused credits come back when a campaign ends.
- Ad credits are deducted in real time; card charges come at a threshold (example $100) or the monthly close.
- Fraud check: campaigns are analysed 14 days after the end; refunds for invalid traffic land 16 days after the end.

### Goals (one per campaign; goal, audience and budget type are fixed once published)
| Goal | What it buys |
|---|---|
| **Plays** | Players most likely to start a session. "The most plays at the lowest cost" (DevForum). Broad first traffic. Only Plays campaigns can get an incrementality study (by survey). |
| **Earnings (Limited)** | Players likely to spend. Rolling out to games with ARPU of 6 Robux or more in H1 2026 (DevForum footnote): a new game will not qualify. Shows ROAS. |
| **Qualify for Kids and Select** | Age-checked **Highly Engaged Players**, counted toward the 100 unique plays a new game needs to open to Kids (5-8) and Select (9-15). Higher cost per play; give it its own budget; track progress in Publish Settings > Manage Audience; **the campaign stops when the goal is met**; allow 3 to 5 days before reassessing. |
- **There is no "Engagement" goal in the docs today** (older guides list one). If the live form shows it, the form wins.

### Bidding and budget
- **Automated bidding only.** You set a budget and a duration; Roblox sets the bid. "Engaging games can get ads system
  discounts"; "highly retentive games will receive better ad distribution" (DevForum).
- Daily budget (a cap per day) or lifetime budget (a cap over the run). **No minimum budget is stated.**
- **Learning period: each pause restarts the campaign's 24 to 48 hour learning period** (DevForum, 2026-10-02). Do not
  pause a short campaign to "tidy" it.
- Schedule (start date, start time, duration) can be edited after publishing. Cancel up to **6 hours** before the start
  for a refund of credits.
- Advanced join options (optional): a start place and **launch data**. Launch data shows in the join URL, so it may not
  match sponsored-tile metrics exactly. The game reads it from `Player:GetJoinData().LaunchData` on the server.

### Audience and targeting
- Audiences: **All Players**; New Players (never played, or not in 180+ days); Recent Players (played in the last 30
  days; needs 10,000+); Lapsed Players (30 to 180 days; needs 20,000+). A new game has only All Players and New Players.
- **Advanced targeting (optional): location, age, gender, genre, device type.** No language option.
- New / Recent / Lapsed, and gender and genre targeting, reach only players eligible for personalized ads.
- Sponsored Tiles are available to users 13 and under "under the same age-appropriate guardrails" (DevForum).
- **A newly published game is playable only by age-checked users 16+** until it passes the Kids and Select evaluation
  (100 unique plays by highly engaged age-checked users within 60 days). Requirements for that: an age-checked,
  verified creator account; 2-Step Verification; a Minimal or Mild label (Kids) or up to Moderate (Select); a one-time
  refundable per-game fee (amount not on the page) **or** a Roblox Plus or Premium subscription held 2 months in a row.
  "Highly engaged" = account tenure, playtime in the game, and a purchase anywhere on Roblox in the last 60 days.
  Expedited review: 50,000 Robux, refundable. So ads for a new game reach 16+ age-checked players, whatever the age
  targeting says (our reading of the two pages together; not stated in one sentence anywhere).

### Creatives
- Docs: sponsored thumbnails on Home (beside Recommended for You) and in search. **Up to 10 per campaign, shown evenly**,
  each switchable after launch. 16:9; other shapes are resized. No pixel or file limit stated (make 1920 x 1080, under
  3 MB). Sources: Creator Hub thumbnails, new uploads, or an AI option that makes three variations from a text prompt.
- **The live form may differ from the docs** (for example more image slots, or a checkbox that adds the game page video).
  Write down what it shows. How a video and images share impressions is **not documented**.
- Best practice on the page: test many creatives, keep the top ones, pause the weak ones. No numbers for CTR or CPP anywhere.

### Game page video (the one the ad checkbox uses)
- Upload: Creator Dashboard > the game > Configurations > Places > a place > **Videos**. Free; **3 uploads a month**,
  rejected videos count. Reviewed. Shown first on the detail page and possibly on Home; not on Xbox, PlayStation or VR.
- Allowed: real gameplay from any camera (Studio free camera included), small brightness/contrast changes, the game's
  logo, highlight cuts of real mechanics, in-game UI text, **music from Roblox's catalog**.
- Rejected: misrepresented gameplay or themes, **graphics beyond what players see**, real-life footage, voice-over,
  narration, voice chat, **music with lyrics**, **advertising, promotions or subjective claims** (example "50% off").
- **Not stated anywhere read:** file format, resolution, aspect ratio, maximum length, file size. Working assumption
  (UNVERIFIED): MP4 H.264, 16:9, 1920 x 1080 or 1280 x 720, 30 fps, under 30 s; read the upload dialog's own hints.

### Reporting
- Real time: impressions, clicks. Delayed: plays and earnings (attribution up to 30 days after the ad; up to 48 hours to show).
- Cards: Amount Spent, Impressions, Plays, Playtime. Table: Spent, Impressions, Clicks (Home and Search), Plays, CPP,
  Playtime, Earnings. **CTR is not a listed column**: compute clicks / impressions. A per-creative breakdown is not
  described on today's page: **UNVERIFIED, look.**
- Views: All Users, New Users (credit for 30 days after the first join through an ad), Recent Users (only sessions that
  start with an ad click), Resurrected 7D and 30D. Custom date ranges exist.
- Creator Hub > the game > Analytics > Acquisition shows "Sponsored ads" and "Search ads" as sources next to organic ones.

### Review
- Campaigns show "In Review"; Roblox "tries to complete moderation within 24 hours" per ad (DevForum: queues cut "from
  hours to minutes"). Asset library uploads about 48 hours. Rejected assets can be appealed.
- Non-unique (copied) games can get no spend and no conversions. Ad fraud can suspend an account.

### Ranking
- As in `discovery-thumbnails-referrals-ads.md`: ads do not change Recommended for You ranking, and players
  first acquired by ads are left out of the ranking signals.
- Roblox's own studies (21 campaigns): median +14% incremental play sessions, median +10% D7 retained users (DevForum).

## Gotchas
- The docs can lag the live form. Plan for the form, and write down what it shows.
- No Engagement goal in the docs. If a plan says "engagement", map it to a goal the form offers.
- A new game's ads reach 16+ age-checked players only. A young audience cannot play until Kids and Select opens.
- Pausing restarts learning (24 to 48 h). Switching single creatives off is not described as a pause (UNVERIFIED).
- No CTR or CPP benchmarks exist in any official source read. Creator and forum claims (1 to 2% "typical", 5 to 12% for
  good tiles) are claims, not data.
- Read the Advertising Standards page (`advertising-standards.md`) before making an ad.
