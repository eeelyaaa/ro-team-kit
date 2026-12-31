# Experience Events (event cards, Notify Me) and the ads creative check
Read this one for the art (event thumbnail, ad creative, icon sizes). For planning an event, who can create it, join attribution and update posts use `experience-events-and-update-announcements.md`.
Checked: 2026-11-30 (re-check by about 2027-02-28, and before every event is created: the image fields are not documented)
Sources:
- https://create.roblox.com/docs/production/promotion/experience-events (no last-updated date shown)
- https://create.roblox.com/docs/production/promotion/ads-manager (re-read for creative sizes; no date shown)
- https://create.roblox.com/docs/production/publishing/thumbnails (re-read)
- https://create.roblox.com/docs/production/publishing/experience-icons (re-read)
- Not read (HTTP 403 to automated fetches): the Advertising Standards help article
  https://en.help.roblox.com/hc/en-us/articles/13722260778260. A person reads it in a browser before an ad campaign.

Read through a summarizing fetch tool; wording paraphrased.

## Key facts

### Experience Events
- Fields: an optional **thumbnail**, a category, a **title**, a subtitle, an optional description, start and end
  date and time, the place players join, public or private. No character limits are stated for any field.
- **No pixel size, aspect ratio, format or file limit is stated for the event thumbnail.** Without one, the event
  uses the game's primary thumbnail, and the page recommends a unique event thumbnail. Working assumption: make it to
  the thumbnail spec (16:9, 1920 x 1080, png or jpg, under 3 MB) and check the upload field's own hint in Creator Hub
  (`UNVERIFIED`).
- At most **10** ongoing or upcoming events per game. No limit is stated on how far ahead one can be scheduled.
- **Notify Me:** shown for an upcoming event; players who press it get an inbox notification when it starts (and
  may opt in to push). It is Roblox's button, not part of the image.
- Shown on: the game's detail page (Events section, Join Event / Notify Me), the event details page and the Events
  page (shareable links), the group page's Events tab (and About, if featured), Trending Events in charts (public,
  started within 7 days, 1,000+ RSVPs), and off-platform featuring if selected. Home is not mentioned.
- Content: the description should portray the event accurately; for an update, summarize what it adds. Assets follow
  the Community Standards. Don't edit an event after submitting it for featuring.
- The older "Updates" format: 60 characters, once every three days, specific wording ("bug fixes" is too vague).

### Ads Manager creatives (re-read)
- One format on the page: **sponsored game thumbnails**, on Home (beside Recommended for You) and in search results.
- **16:9**; other shapes are resized. No pixel size, format or file limit stated: make them to the thumbnail spec
  (1920 x 1080, under 3 MB). Up to **10** per campaign, shown evenly, each can be switched off after launch.
- Review about 24 hours per ad; asset library uploads about 48 hours. Games that copy others get poor delivery.

### Icon and thumbnails (re-read, unchanged from `game-page-icon-description-genre-maturity-audience.md`)
- Icon: square, at least 512 x 512, previewed at about 150 x 150; no rule on text; moderated.
- Thumbnails: 16:9, 1920 x 1080, jpg/gif/png/tga/bmp, under 3 MB for Home personalization, nothing essential along
  the bottom (player-count overlay). Videos must not show "graphics beyond what players see"; images are held to
  "relevant imagery" and moderation.

## Gotchas
- The event image size is undocumented: an image made to 16:9 may be cropped on some event surfaces. Keep the key art
  and title in the middle.
- An event must be real: a teaser for an update promises that update on that date.
- Generated "improvements" of screenshots are not forbidden for images by anything read, but the video rule and the
  "matches the game" guidance point the same way: keep edits to light, depth and polish.
