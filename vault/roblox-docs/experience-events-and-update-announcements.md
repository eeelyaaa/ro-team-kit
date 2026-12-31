# Experience Events (the event card with "Notify Me") and update announcements
Read this one to plan and create an event. For the event's and the ads' art use `experience-events.md`.
Checked: 2026-11-30 (re-check by about 2027-02-28, and before creating any event)
Read through a summarizing fetch tool (the live page and the creator-docs source).
Sources:
- https://create.roblox.com/docs/production/promotion/experience-events
- https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/experience-events.md

## Key facts
- **What it is.** A dated card for one experience: thumbnail, category, title, subtitle, optional description, start and end
  date and time, the place it opens. An upcoming event shows a **Notify Me** button; a running one shows **Join Event**.
- **Who can create one.** Group-owned experience: a member with the "Manage experience events" permission (or the older
  "Edit experiences" one). User-owned: the owner. Path: Creator Dashboard > the experience > Engagement > Events & Updates >
  Create Event or Update.
- **Limit.** At most 10 ongoing or upcoming events at once.
- **Thumbnail.** Optional. With none, the experience's main thumbnail is used. A unique one is recommended. Assets waiting
  for review or moderated show a placeholder.
- **Privacy.** Public or private. A public event is discoverable on the experience's detail page as soon as it is created.
  A private one is seen only by people with elevated access and can be made public later.
- **Where it shows.** Its own event details page (share button, copyable link; the page stays after the end, joining stops);
  the Events section of the experience's detail page; the group's Events tab (an admin can feature one in About); and the
  "Trending Events in Experiences" chart, which needs an active event started within the last 7 days, **at least 1,000
  RSVPs**, and public visibility, ranked by the experience's DAU.
- **What Notify Me does.** The player gets a notification in their Roblox inbox when the event **starts**, and can opt into
  a push notification that takes them into the experience. The inbox notification stays for the event's length.
- **Attribution in the game.** A join through the event (the notification or the Join button) carries the event id:
  `player:GetJoinData().GameJoinContext.EventId`, read on the server. So the game can count event joins, or greet them.
- **Update announcements (separate, older form).** 60 characters, at most **one every three days**, sent to players who
  turned on notifications for the experience. Stats: views, visit rate, unfollow rate. The page asks for specific text
  ("bug fixes" is not useful) and not too many in a short time.
- **Off-platform featuring (free, selective).** Toggle "Submit for Featuring" when creating. Needs: creator 13+ with a linked
  email, a time-limited event or significant update, **submitted at least 7 days before the start**, public, complete
  metadata. The page says the best events run 7 to 30 days. No feedback when not selected.

## Gotchas
- **Not stated on the page:** thumbnail size or format, the category list, a maximum length or how far ahead an event may be
  scheduled, whether the experience must already be public, how long thumbnail review takes. Treat each as **unverified**;
  read the form itself when creating the event. Working guess for the picture: 16:9 like an experience thumbnail.
- The page documents **no** in-game RSVP call (nothing like a "prompt RSVP" method on this page). An in-game "Notify Me"
  button is **unverified**; do not design on it without reading the engine reference first.
- The notification fires at the event's **start time**, so the update must be live in the published game before that
  minute. Publish first, then let the event start.
- An event created less than 7 days ahead cannot be submitted for off-platform featuring.
- A new game will not reach the Trending Events chart (1,000 RSVPs). The card's value for a new game is the Events
  section on the game page and the inbox notification.
- Creating an event is a Creator Dashboard change. It is the manager's, or an agent's only when the manager has approved that event.
- Roblox's rules on offer wording apply to the card too: a stated end date is the real end, no false scarcity
  (`monetization-presenting-offers.md`).

## Example patterns
- Tease, then start: create a public event several days ahead with a silhouette picture and a title that names the kind of
  thing coming ("new zone", "new boss") without showing it; publish the update shortly before the start time; the event
  runs 7 days or more so late joiners still see "Join Event".
- Count the result: log `GameJoinContext.EventId` joins on the server as one custom analytics field, and compare with the
  dashboard's numbers.
