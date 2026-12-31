# Game page: icon, thumbnails, description, genre, maturity questionnaire, Kids and Select audiences, devices, private servers, ad creative
Checked: 2026-11-24 (re-check by about 2027-02-24, and before any launch or page refresh: the Kids and Select page and the questionnaire changed recently and say so)
Sources (official; every page's metadata gave last_updated 2026-11-24 unless noted):
- https://create.roblox.com/docs/production/publishing/experience-icons
- https://create.roblox.com/docs/production/publishing/thumbnails (re-read; extends `discovery-thumbnails-referrals-ads.md`)
- https://create.roblox.com/docs/production/publishing/descriptions (marked "experimental, for select creators")
- https://create.roblox.com/docs/production/publishing/experience-genres
- https://create.roblox.com/docs/production/promotion/content-maturity (last_updated 2026-11-10)
- https://create.roblox.com/docs/production/publishing/kids-and-select
- https://create.roblox.com/docs/production/monetization/private-servers
- https://create.roblox.com/docs/production/promotion/ads-manager (re-read)
- https://create.roblox.com/docs/production/promotion/comply-with-advertising-standards
- https://create.roblox.com/docs/production/analytics/acquisition
- Not read (HTTP 403 to automated fetches): the Advertising Standards help article
  https://en.help.roblox.com/hc/en-us/articles/13722260778260 and the Rules of Conduct article 203313410. Read them in a
  browser before writing ad creative.
- Not official, context only: a DevForum thread reporting description errors above about 980 characters (2499228).

All pages were read through a summarizing fetch tool, not line by line. Wording below is paraphrased.

## Key facts

### Icon
- One icon per locale. Square, at least 512 x 512; the docs recommend a 512 x 512 template. Some places scale it to
  about 150 x 150: preview it small. No file size or format list on the page.
- Upload: Creator Dashboard > Creations > the game > Configurations > Places > the start place (star) > Icon > media
  type Image > Change > Save Changes. Open Cloud can also set it.
- Every icon is moderated before others see it. No wait time is stated.
- Guidance only: unique, matches what players find in the game, no ambiguous graphics. **The page has no rule about
  text in icons.**

### Thumbnails (detail page and Home)
- Up to 10 images or videos on the detail page. 16:9, ideally 1920 x 1080; shown stretched to 16:9 whatever the upload
  shape. jpg, gif, png, tga, bmp. Auto-generated images come from Studio's camera at the last publish.
- Overlay text sparingly and only for gameplay context. Keep essential text and elements off the bottom: the player
  count metadata can cover it.
- Home personalization: 2 to 5 active thumbnails, uploads under 3 MB and 1920 x 1080; a Thumbnail Performance table
  fills after a few hours. Keep several active; test new ones with major updates.
- Videos: free, 3 uploads a month (rejections count), all reviewed, not shown on Xbox, PlayStation or VR. Must show real
  in-game content; allowed: camera angles, small brightness / contrast changes, logo overlays, highlight cuts, in-game UI
  text, Roblox catalog music. Rejected: misrepresented gameplay, graphics beyond what players see, real-life footage,
  any spoken audio or music with lyrics, advertising or promotional text, subjective claims.
- Where: Configurations > Places > a place > Thumbnails (Home Page and Experience Detail Page tabs); Videos in the left
  navigation.
- All uploads are moderated against the Community Rules and Terms of Use; no wait time is stated.

### Description
- About 1,000 characters in total (a forum report says over about 980 can error: aim under 950). The first ~160
  characters show in search snippets and on mobile before "more".
- Suggested order: a hook (title, core genre, the most unique feature, primary search terms, the main objective), an
  optional short update line, the core loop and selling points, then extras (devices, codes, Premium benefits, a short
  FAQ).
- Avoid: tags and hashtags (not used in ranking), listing controls (teach them in game), long FAQs, content not
  suitable for all ages.
- Title rules and title length are not on this page.

### Genre
- One genre and an optional subgenre, chosen by the creator under Publish Settings > Game Details. Roblox can change an
  inaccurate one (email, appeal through support). **Genre can be changed once every 30 days** (https://create.roblox.com/docs/production/publishing/experience-genres).
- Shooter (ranged weapons against players or enemies): Battle Royale, Deathmatch Shooter (main goal is eliminating the
  other player or team), PvE Shooter. Action has Battlegrounds & Fighting, Music & Rhythm, Open World Action.
- Genre shows on the page and places the game in genre charts; other discovery systems take a few days to follow.

### Maturity questionnaire (Publish settings > Content rating)
- Labels: Minimal, Mild, Moderate, Restricted (and Content May Vary for 16+). Minimal / Mild reach Roblox Kids (5 to 8)
  and Roblox Select (9 to 15); Moderate reaches Select and standard Roblox (16+); Restricted is 18+ age-verified only.
- **A game with no maturity information is restricted for all players.** Only the first question is needed for
  age-checked 16+ audiences; Kids, Select and some regions need the whole questionnaire.
- Violence: mild = implied or unrealistic (the docs' example: bodies disappear when health reaches zero); moderate =
  non-graphic but realistic-looking violence or death; strong (18+) = graphic. One realistic moment makes the whole game
  moderate or higher. Frequency: occasional or repeated. Weapons, shooting and ragdolls are not named: judge by the
  consequence shown.
- Blood: unrealistic (other colour or shape) or realistic; any realistic blood is at least "light".
- Also asked: fear, crude humor, unplayable gambling, strong language, romance, alcohol, social hangout, free-form user
  creation, sensitive issues (guns in a shooter are named as incidental, no disclosure), paid random items (Robux or a
  bought currency, random result), paid item trading, media sharing, content feeds with continuous loading or
  audio / video that plays automatically, viewing content captured from other games, generative AI interaction.
- Submitting publishes the label on the page at once; moderators may review later. Changed answers need a resubmit. A
  mismatch can get the label replaced and, if repeated, the game or account moderated.

### Roblox Kids and Select (who can play at all)
- Account types: Kids (5 to 8), Select (9 to 15; **anyone self-declared 9 or older who has not done an age check is in
  Select**), standard Roblox (age-checked 16+).
- To reach Kids and Select a game needs: an account in good standing; creator verification (facial age estimate under
  18, government ID 18+); 2-step verification; a Minimal, Mild or Moderate rating; a one-time refundable per-game fee or
  a Roblox Plus / Premium subscription held for 2 months in a row (no fee amount on the page); and an evaluation.
- Evaluation: the game is first available only to age-checked users 16+, until it reaches 100 unique plays by "highly
  engaged" age-checked users (account tenure, playtime, platform spend) within 60 days. Progress: Creator Hub > the game
  > Publish Settings > Manage Audience. Expedited review: a refundable 50,000 Robux per game.
- For group-owned games the page addresses the group owner. Fees refund 90 days after eligibility, or 90 days after
  payment if the game never qualifies.
- Ads Manager has a "Qualify for Kids and Select" objective that targets age-checked highly engaged players who count
  toward that threshold.

### Private servers
- Audience > Access Settings > Allow private servers; free or a monthly Robux price (no minimum stated). The game must
  be public. Not combinable with paid access. Changing the price cancels all subscriptions. Roblox Plus subscribers get
  paid private servers free (the creator earns up to 100 Robux per subscriber a month by time spent). Under-13 players
  may be blocked by their settings.

### Ads (Ads Manager)
- Placements: a sponsored Home tile and search results. Up to 10 thumbnails per campaign, shown evenly; 16:9 (others
  are resized). No pixel or file limits stated. Ads reviewed within about 24 hours; asset-library uploads within about 48.
- Audiences: All Players; New / Recent (10,000+) / Lapsed (20,000+); "Qualify for Kids and Select".
- The in-experience advertising standards page says ad content must not contain any hint of child endangerment,
  violence or personal information. It is written for ads shown inside games; whether it applies the same way to an
  experience's own Ads Manager thumbnails is not stated on the pages read. **Read the Advertising Standards article
  before making ad creative.**

### Analytics for the page
- Creator Dashboard > Creations > the game > Analytics > Acquisition: impressions per source (new and returning users),
  a Play through rate chart, conversion rate (new users who played after an impression), sources including Home
  recommendations, Search, Sponsored ads, Search ads, Friends, Charts.

## Gotchas
- A new game is 16+ age-checked only until it passes the Kids and Select evaluation, whatever its label. A launch
  aimed at under-16s reaches none of them until then.
- The icon page says nothing about text: a wordmark is allowed by omission, not by rule.
- Thumbnail text at the bottom can be covered by the player count.
- Genre locks for 30 days after a change: pick it carefully.
- "Content May Vary" has no content table in the page read.
- The descriptions page is "experimental"; its "don't list controls" advice is guidance, not a rule.

## Example patterns
- Icon: one 512 x 512 master checked at 150, 100 and 64 px on dark and light grounds before upload.
- Thumbnails: five on the detail page, three to four of them active for Home, each a different idea; text in the top
  half only.
- Description: hook under 160 characters with the genre words, then three short blocks; under 950 characters.
