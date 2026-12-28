# LATAM Aligned Abundance Residency — Instagram carousel

**Status:** Review-ready creative, not posted. 8 ordered portrait JPEGs, 1080 × 1350 (4:5), sRGB/RGB. Owner: Muneer Nawab; posting reviewer: Marco. 
Source verified 2026-12-27 Toronto: [mn_share residency](https://digzoman.github.io/mn_share/retreats/latam-residency/), source branch main at `ac66c152da4bb8a0fad4c7be75987c31aad7b094` before this asset commit; [production residency](https://ampgrowth.com/retreats/latam-residency/) returned HTTP 200 and has the same planning qualifiers. [Work issue #228](https://github.com/digzoman/a-rep-Fred/issues/228).

## Slide order

| # | File | Beat |
|---|---|---|
| 01 | slides/01-hook.jpg | Invitation: Who’s coming with me to Latin America? |
| 02 | slides/02-who.jpg | Who it is for / shared living, not a packed retreat |
| 03 | slides/03-pillars.jpg | Abundance, fitness and connection |
| 04 | slides/04-destinations.jpg | Planned Jan–Mar 2027 route |
| 05 | slides/05-day.jpg | Flexible typical day |
| 06 | slides/06-cost.jpg | Estimated contribution, planned inclusions and exclusions |
| 07 | slides/07-host.jpg | Genuine host portrait and book |
| 08 | slides/08-cta.jpg | Pick your path / interest survey |

[Caption and hashtags](caption.md) · [Alt text by slide](alt-text.md) · [Contact sheet](preview.jpg) · [Editable Python layout](build_carousel.py).

## Posting notes
- Use all eight JPEGs in order; do not crop to square. No music needed. Set the custom alt text for each slide if supported.
- Exact CTA: **Express your interest → visit https://ampgrowth.com/retreats/latam-residency/ → Pick your path → complete the short interest survey.** Confirm the link in the profile is set to the residency page if using “link in bio” in Instagram; otherwise use the exact URL given and do not claim it is in the bio. No auto-DMs or paid ads authorized here.
- Before posting, Marco must open live site and confirm offer, CTA and dates have not changed. The route is planned only, not exact dates. The $600 contribution is an estimate with no confirmed currency; no guaranteed accommodation, bathroom arrangement or meal coverage. No reservation, payment, deadline, scarcity or confirmed event implication. No guaranteed outcome.
- Photo permissions: the host solo portrait and book cover were supplied for the residency website; used here as relevant existing brand assets. Other selected images are the website's illustrative Pexels images (not attendees, testimonials or booked properties). [Photo sources](https://digzoman.github.io/mn_share/retreats/latam-residency/photo-credits.html) and [Pexels licence](https://www.pexels.com/license/) (marketing use allowed; no implied endorsement). Do not use the personal group dinner photograph in the social post without checking consent from the people pictured. No private dating/chat images used. No third-party private personal photo is included. 
- Inspiration from [Yanetta’s Tomorrowland post](https://www.instagram.com/p/Dhd3wcgI1C5/): direct travel invitation, visible destinations, inclusions, energetic community feeling; public first-image preview and caption inspected, not the full swipe sequence. No image/text/logo from her post is reused. Brand is the source site's forest, cream, gold, sage, terracotta; Cormorant Garamond, DM Sans and DM Mono.
- No confirmed participant reviews/testimonials are on the source. Host and authentic book provide credibility without fabricated proof.

## Editable source and reproduction
`build_carousel.py` is the editable type, geometry and copy source. Requires Python 3, Pillow, curl and local Google Fonts Cormorant Garamond / DM Sans / DM Mono. Set `FONT_ROOT` to a folder with the font paths/names listed in the script; photo images are fetched from the published sources if not already present in a local `photos/` directory. Run `python build_carousel.py` from this folder; exports go into `slides/`. Photo sources are identified by their source-file IDs in the script; avoid republishing the standalone stock assets. Font files are not redistributed. No Canva account needed.
