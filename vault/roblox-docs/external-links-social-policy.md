# External links in an experience: Discord, social media, PolicyService
Checked: 2026-11-17 (re-check by about 2027-02-17, and before any game puts an off-platform name or link on screen)
Sources:
- https://create.roblox.com/docs/production/promotion/social-media-links (Social media links)
- https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/PolicyService.yaml (the API
  reference's source, `GetPolicyInfoForPlayerAsync`; the rendered Creator Hub page did not list the fields when fetched)
- Not official, read for context only: devforum threads "Discord (or social) links in game | PolicyService" (3139899)
  and "Is a button to a discord invite allowed?" (3133460). Forum replies disagree with each other; the two official
  pages above decide.

## Key facts
- **No social media links inside the game.** The social links page says the Community Standards only permit social
  media links on the game's main details page, and that you cannot share them directly within a game. Its own example
  of what is not allowed is text like "Join our Discord" with an invite code.
- **What is allowed in the game:** pointing players to the details page's links in words that name no site, e.g.
  "Links on our game's page".
- **Who sees the details-page links:** only users who have verified their age as at least 16 (the page, checked
  2026-11-17; older forum posts say 13+, which is out of date). Up to three links, set in the Creator Dashboard; they
  show on the game details page, Creator Store asset pages and user profiles.
- **`PolicyService:GetPolicyInfoForPlayerAsync` `AllowedExternalLinkReferences` is a legacy field that always returns an
  empty array** (API reference). Gating an in-game Discord button on "Discord" being in that list hides it from
  everyone, and the gate no longer makes an in-game link allowed. The many forum posts and old tutorials that show this
  gate are out of date.
- Other `GetPolicyInfoForPlayerAsync` fields (same reference): `AreAdsAllowed`, `ArePaidRandomItemsRestricted`,
  `IsContentSharingAllowed`, `IsEligibleToPurchaseCommerceProduct`, `IsEligibleToPurchaseSubscription`,
  `IsPaidItemTradingAllowed`, `IsPhotoToAvatarAllowed`, `IsSubjectToChinaPolicies`, `IsEndlessContentLoadAllowed`,
  `IsEndlessContentAutoplayAllowed`. Wrap it in `pcall`; a client may call it only for the local player; more than 100
  calls waiting at once fail.

## What this means for a game
- Put the Discord invite in the experience's (and the group's) social links, not in the UI.
- In the game, at most a line that sends players to "the links on our game's page", with no site name, logo or code.
- Re-check this page before building anything that names an off-platform site: the rule changed at least once
  (the PolicyService field used to carry real values).
