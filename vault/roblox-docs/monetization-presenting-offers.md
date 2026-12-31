# Monetization: presenting offers honestly (discounts, limited-time offers, countdowns, minors)
Checked: 2026-11-19 (re-check by about 2027-02-19, and before any game ships a sale, a countdown or a limited offer)
Sources:
- https://create.roblox.com/docs/production/monetization (read through its `.md` variant; the page's metadata gave last_updated 2026-11-19)

Limits of this check: the page was read through a summarizing fetch tool, twice, not line by line. A web search
summary said the Danish version carries a broader scarcity rule than the English one; the English page, read
directly, does carry it (the "Don't" list below), so the two agree. No forum or video source is used here.

## Key facts
- **Transparent, honest, user-friendly.** Products must be presented so that users are never misled, confused or
  pressured into a purchase they didn't intend.
- **Discounts must be genuine and fair.**
  - Not genuine: an item that is always "on sale" for the same Robux price. A permanent price shown as a sale is a
    false discount.
  - Not fair: a discount offered for only a very short time, so that the user is pushed to decide fast. The page
    gives no number for "very short".
- **Don't** claim an item is almost out of stock, or available only for a short time, when it isn't true.
- **Don't** use a countdown timer that is inaccurate, or that restarts by itself for the same item.
- **Limited-time items and events are allowed**; the same page names them as a way to create excitement.
- **Minors:** avoid pushy or urgent wording with younger users. The page's own swaps: "GET IT NOW" becomes
  "View Item", "LAST CHANCE, ACT NOW" becomes "See Price", "BUY BEFORE IT'S GONE!" becomes "Open Shop".
- **PolicyService:** required to block features some users may not use (paid random items among them; see
  `paid-random-items-policy.md`). Fixed-content bundles and packs are not paid random items.
- Not covered on this page: bundles as such, and how many prompts per session.

## Gotchas
- A pack sold at one fixed price all year that shows a struck-out "worth" price and a "% OFF" badge risks the
  "always on sale" rule. Showing what the contents cost separately is a fact; calling the pack's permanent price a
  sale is the risk.
- A stated last day must be true for every player. A sale that ends at 00:00 UTC ends on the afternoon of the day
  before in the Americas, so "until the 31st" can be false there unless the end is moved or shown in local time.
- A daily rotating offer has an accurate countdown only if it really ends when the timer says, and a returning
  offer must not be labelled "last chance".
- The rules are written about Robux. Coin offers in a game where coins can't be bought aren't clearly covered;
  following them anyway costs nothing.

## Example patterns
- A dated pack: state the last day, and end the sale only after that day has passed in every time zone (12:00 UTC the
  next day); no countdown; buttons that say "BUY" or "SEE PACK".
- A rotating daily bundle: the shop's own countdown to the next reset (accurate, and it really changes then); the
  discount is real because the same items sell at the full price on other days.
