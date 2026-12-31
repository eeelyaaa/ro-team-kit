# Images for badges, developer products and groups (communities)
Checked: 2026-11-16 (re-check by about 2027-02-16, and before uploading if the upload dialog says otherwise)
Sources:
- https://create.roblox.com/docs/production/publishing/badges
- https://create.roblox.com/docs/production/monetization/developer-products
- https://create.roblox.com/docs/projects/groups
- Not official: https://devforum.roblox.com/t/group-banner-size/4147171 (players, 2025-12-12 to 12-18) for the group banner size

## Badges
- Image: "a template of 512×512 pixels". The upload crops it to a **circle**: keep everything important inside
  the circle. The page names no file type; PNG works as for any image.
- Cost: **5 badges free per game per 24 h (GMT)**, then **100 Robux each**. So a list of 16 badges takes four days to create for free.
- Steps: Creator Dashboard > the game's thumbnail ⋯ menu > **Create Badge** > upload and confirm the icon > Name,
  Description (what to do to earn it), "Badge is Enabled" > **Create Badge**. It then sits under
  Engagement > Badges and, if enabled, on the game page. Awarding is done on the server (`BadgeService`).

## Developer products
- Steps: Creations > the game > Monetization > **Developer Products** > Create developer product > icon, name,
  description, category (sorts the in-game shop list), price > Save Changes.
- Icon: **optional** ("if you don't add one, Roblox shows a default icon"), but recommended. At most
  **512×512**, keep details inside the **circle**, **.jpg, .png or .bmp**.
- Price 1 to 1,000,000,000 Robux. No fee to create a product.

## Groups (now called communities)
- Creating a group costs **100 Robux**. Creator Dashboard > account switcher (top left) > **+** > upload the
  group logo, enter the name > **Purchase**. Social links (up to three) and other details are set on the group's
  profile page afterwards.
- Logo: the docs give **no size or format**. Use a square **512×512 PNG** with the content inside a circle so it
  survives either a rounded-square or a circular frame.
- Banner: groups gained a banner in December 2025 (when Guilded was folded into communities). The docs page
  doesn't mention it. Players on the DevForum report the upload takes **1440×456 or 720×228 (60:19)**. Unverified:
  make 1440×456 and check the upload dialog's own size note before uploading. Keep text and the emblem away from
  the edges, since the page may crop it differently on a phone.

## Not covered by these pages
- Exact display sizes on each device. Check every icon at 64 to 150 px, where players actually see it.
- Moderation: every image is reviewed after upload; an image can show as pending for a while.
