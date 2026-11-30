# Internal links — 1–2 per link-free page (owner order 2026-11-30 ~13:02 PKT)

Owner's words: "Ur jitnye pages sye links nahi ja rha waha koi 1-2 internal linking
nechye khyei lazmi kr besg ever anchor text ur relvant services pr ya homepage
kye kesi variation pr agr nazr aye" + "Ya un kye lye hye Jin sye koi link nahi
ja rua" + "Baqki ua sab set krdye" + "Baqki all good".
Translation: on whichever pages NO links go out, add 1–2 internal linkings
somewhere below, necessarily, with best-ever anchor text, on relevant services
or on some variation of the homepage if it looks right. This is for the pages
from which no link goes out. Set all the rest too. The rest is all good.

## How the set was determined

Scanned all 34 page files (`src/pages/*.astro`) for `<a href="/...">` in body
copy AFTER removing the hero section (breadcrumb + hero CTA are chrome, not
body links; header/footer live in `Layout.astro`, not in page files).
Result: **6 pages already have outgoing body links, 28 are link-free** — this
matches the earlier 28-page / 268-mention count exactly.

Pages WITH outgoing body links (NOT touched — 6):
- index (homepage) — 26 links
- water-removal — 18 links
- drying — 11 links
- ac-leak — 7 links
- ceiling-leak — 6 links
- sewage-cleanup — 6 links

Link-free pages (28): about, appliance-leak, areas, bonita-springs, burst-pipe,
cabinets, cape-coral, cast-iron-pipe, commercial, condo-leak, contact, cost,
disclaimer, estero, first-hour-checklist, flood-cleanup, floors,
fort-myers-beach, how-it-works, insurance, lehigh-acres, mobile-home,
north-fort-myers, privacy-policy, slab-leak, terms, vacant-home,
water-heater-leak.

**about.astro is SKIPPED** — the design round's item D (About "What We Do"
cards) is adding that page's outgoing links; this round does not touch
about.astro at all.

## Scope of THIS order (narrow — NOT the 268 mentions)

An earlier links coordinator was spawned on a misreading of "Links do" and was
CLOSED before doing anything (no commits, no edits — parent-verified). The full
268-mention linking was NEVER ordered. This order is **1–2 links per link-free
page ONLY** (27 pages × 2 = 54 links). Do NOT link all 268 mentions.

## Rules applied

- Exactly 1–2 links per page, placed in a LOWER section (FAQ, closing section,
  or the last content sections — never the hero/intro).
- Anchor = the page's own existing plain-text mention (best-ever anchor text).
  Targets: relevant SERVICE pages first; the homepage (/) only where a
  homepage variation fits better ("water damage restoration in Fort Myers").
- One link per target per page. NO self-links. Only the 34 existing live pages.
- Words VERBATIM — existing mention text wrapped in `<a>` tags; no new
  sentences, no word changes, no invented anchor text.
- Area-name anchors come from the FAQ/coverage lines ("Call ..., answered 24/7,
  for ... in Fort Myers, North Fort Myers, Lehigh Acres, Estero and Bonita
  Springs") where no better service mention exists in the lower part.

## Links added (27 pages, 54 links)

| Page | Anchor → target | Section (lower part) | Why |
|---|---|---|---|
| appliance-leak | "cabinets" → /cabinets/ | Common Questions About Appliance Leaks (FAQ) | Relevant service: "Will my cabinets need to be replaced after an appliance leak?" |
| appliance-leak | "North Fort Myers" → /north-fort-myers/ | FAQ | First area in the FAQ coverage line |
| areas | "Cape Coral" → /cape-coral/ | FAQ | First area page in "Do you cover my area of Lee County?" list |
| areas | "Lehigh Acres" → /lehigh-acres/ | FAQ | Second area page in the same list |
| bonita-springs | "first-hour checklist" → /first-hour-checklist/ | The First Hour After a Leak | Natural cross-ref: "The order is on the first-hour checklist." |
| bonita-springs | "Estero" → /estero/ | FAQ | "Do you also cover Estero and Fort Myers?" |
| burst-pipe | "Lehigh Acres" → /lehigh-acres/ | Common Questions About Burst Pipe Water Damage (FAQ) | First area in the FAQ coverage line |
| burst-pipe | "North Fort Myers" → /north-fort-myers/ | FAQ | Second area in the same line |
| cabinets | "burst pipe" → /burst-pipe/ | Before the Next Leak | Natural cross-ref: "the steps for a burst pipe cover it." |
| cabinets | "North Fort Myers" → /north-fort-myers/ | Frequently Asked Questions (FAQ) | First area in the FAQ coverage line |
| cape-coral | "first-hour checklist" → /first-hour-checklist/ | The First Hour in a Cape Slab Home | Natural cross-ref: "Every step in order is on the first-hour checklist." |
| cape-coral | "cast iron pipes" → /cast-iron-pipe/ | FAQ | "Do older Cape Coral homes have cast iron pipes?" (plural anchor → singular page) |
| cast-iron-pipe | "Lehigh Acres" → /lehigh-acres/ | Closing section (after "Cast Iron Drain Stacks in Condo Buildings") | First area in the closing coverage line |
| cast-iron-pipe | "North Fort Myers" → /north-fort-myers/ | Closing section | Second area in the same line |
| commercial | "vacant home" → /vacant-home/ | Prevention for Managers | "much as you would a vacant home" — relevant service |
| commercial | "water damage restoration in Fort Myers" → / | Frequently Asked Questions (FAQ) | Homepage variation (5 words): "Who handles commercial water damage restoration in Fort Myers?" |
| condo-leak | "vacant homes" → /vacant-home/ | Condo Leaks in Seasonal Fort Myers Buildings | "See water damage in vacant homes." (plural anchor → singular page) |
| condo-leak | "Estero" → /estero/ | Questions About Condo Water Damage in Fort Myers (FAQ) | "Is there condo leak help in Estero, Bonita Springs and Fort Myers Beach?" |
| contact | "service areas" → /areas/ | Areas Covered Across Lee County | "Call and ask, or see all service areas." |
| contact | "emergency water removal" → /water-removal/ | FAQ | "before any work beyond emergency water removal." |
| cost | "flood cleanup" → /flood-cleanup/ | Florida Insurance: What Changed for Restoration Companies | "See flood cleanup for how storm water is handled" |
| cost | "water damage restoration in Fort Myers" → / | Frequently Asked Questions (FAQ) | Homepage variation (5 words): "Does insurance cover water damage restoration in Fort Myers?" |
| disclaimer | "Contact page" → /contact/ | Questions | "or see our Contact page." |
| disclaimer | "Privacy Policy" → /privacy-policy/ | Questions | "Related pages: Privacy Policy · Terms of Use · About" |
| estero | "first-hour checklist" → /first-hour-checklist/ | The First Hour in a Condo | Natural cross-ref: "The order is on the first-hour checklist." |
| estero | "Cape Coral" → /cape-coral/ | FAQ | First area page in the FAQ coverage list |
| first-hour-checklist | "structural drying" → /drying/ | The 24 to 48 Hour Clock | "structural drying runs until readings, not appearances, say the building is dry" |
| first-hour-checklist | "cabinets" → /cabinets/ | Frequently Asked Questions (FAQ) | "the inside of cabinets and closets" |
| flood-cleanup | "burst pipe" → /burst-pipe/ | Flood Insurance Is Not Homeowners Insurance | "A burst pipe or a leaking roof inside the same house is a different claim" |
| flood-cleanup | "North Fort Myers" → /north-fort-myers/ | Common Questions About Flood Cleanup (FAQ) | First area in the FAQ coverage line |
| floors | "North Fort Myers" → /north-fort-myers/ | Common Questions About Water Damaged Floors (FAQ) | First area in the FAQ coverage line |
| floors | "Lehigh Acres" → /lehigh-acres/ | FAQ | Second area in the same line |
| fort-myers-beach | "Bonita Springs" → /bonita-springs/ | FAQ | First area page in the FAQ coverage list |
| fort-myers-beach | "Cape Coral" → /cape-coral/ | FAQ | Second area page in the same list |
| how-it-works | "first-hour checklist" → /first-hour-checklist/ | After a Hurricane | "use the waiting time for the steps on the first-hour checklist." |
| how-it-works | "service areas" → /areas/ | After a Hurricane | "which the service areas page explains." |
| insurance | "condo leak" → /condo-leak/ | Condos, Mortgages and Second Homes | "so a condo leak needs both on the phone early." |
| insurance | "vacant home" → /vacant-home/ | Condos, Mortgages and Second Homes | "a vacant home loss is worth reading your policy for" |
| lehigh-acres | "first-hour checklist" → /first-hour-checklist/ | The First Hour With a Well | "The full order is on the first-hour checklist." |
| lehigh-acres | "Cape Coral" → /cape-coral/ | FAQ | "Do you also cover Fort Myers, Cape Coral and Gateway?" |
| mobile-home | "North Fort Myers" → /north-fort-myers/ | Common Questions About Mobile Home Water Damage (FAQ) | First area in the FAQ coverage line |
| mobile-home | "Lehigh Acres" → /lehigh-acres/ | FAQ | Second area in the same line |
| north-fort-myers | "first-hour checklist" → /first-hour-checklist/ | The First Hour in a Manufactured Home | "The full order is on the first-hour checklist." |
| north-fort-myers | "mobile home" → /mobile-home/ | FAQ | "Florida's mobile home park law requires..." |
| privacy-policy | "Terms of Use" → /terms/ | Contact us | "Related pages: Terms of Use · Disclaimer · Contact" |
| privacy-policy | "Disclaimer" → /disclaimer/ | Contact us | Same Related pages line |
| slab-leak | "North Fort Myers" → /north-fort-myers/ | Common Questions About Slab Leak Water Damage (FAQ) | First area in the FAQ coverage line |
| slab-leak | "Lehigh Acres" → /lehigh-acres/ | FAQ | Second area in the same line |
| terms | "Privacy Policy" → /privacy-policy/ | Contact us | "Related pages: Privacy Policy · Disclaimer · Contact" |
| terms | "Disclaimer" → /disclaimer/ | Contact us | Same Related pages line |
| vacant-home | "flood and storm cleanup" → /flood-cleanup/ | If a Storm Hits While You're Away | "If water came in from outside, see flood and storm cleanup." |
| vacant-home | "cabinets" → /cabinets/ | Common Questions About Vacant Home Water Damage (FAQ) | "reached under flooring, cabinets or walls" |
| water-heater-leak | "appliance leak water damage" → /appliance-leak/ | Keeping the Next Heater From Flooding the House | "For other appliances, see appliance leak water damage." |
| water-heater-leak | "cabinets" → /cabinets/ | Common Questions About Water Heater Leaks (FAQ) | "into walls and cabinets" |

## Pages where no suitable link could be placed

None. All 27 link-free pages (excluding about.astro, handled by the design
round) received exactly 2 links each from existing mentions in their lower
sections.

## Verification

- Per-page verifier (`qa/verify-<slug>.py`) exit 0, FAILURES: none, word-diff 0
  (link tags do not change visible words — proven by the 6 already-linked
  pages, which pass with 6–26 body links each).
- `npm run build` exit 0.
- Overflow probe 0 at 1440/390/320 on the changed pages.
- Screenshots viewed for a sample of 3 changed pages (desktop + mobile):
  links sit in the lower part and look natural.
