# FINDINGS — Homepage + /water-removal/ (pages 1–2) — 2026-11-30

## Verdict: READY (static + visual gates ALL PASS)
- Verifiers `qa/verify-homepage.py` and `qa/verify-water-removal.py` exit 0, ALL PASS.
- Playwright: overflow 0 at 320/390/1440; tap targets >=44px; mobile menu opens.
- Screenshots viewed with own eyes: desktop top + full page, mobile top, menu-open.

## Design system (Everett pattern, measured)
- Hero/footer #0A1D15, trust strip #1B4D35, mint CTA #45E08A with black text #0B1F17
  (10.05:1), mint-soft #7EE8A8, paper #F7F5EF, card white, border #E7E2D6.
- **H2 deep green #14532D** (8.36:1 on paper, 9.11:1 on white);
  **H3 sunset terracotta #93380E** (6.85:1 on paper, 7.47:1 on white).
  Eyebrow green #15803D (4.60:1 on paper). All pairs >=4.5:1 measured.
- Body 20px/1.7, container 1240px, H1 max-width 1180px (wide lines, no 780px cap).

## Homepage (/)
- Title "Water Damage Restoration & Repair in Fort Myers, FL | 24/7" (58),
  meta 150 chars, H1 "Water Damage Restoration in Fort Myers, FL", canonical apex,
  OG same title/description, en-US. H2 12, FAQ 8 visible == 8 schema.
- Schema @graph verbatim from paste (Organization #org, WebSite #website, WebPage
  #webpage, Service #service 7-city areaServed + Wikipedia sameAs, hoursAvailable
  00:00-23:59, FAQPage #faq 8) **plus the ONE owner-ordered addition: #org
  PostalAddress** (3560 Work Dr, Fort Myers, FL 33916, US). Recorded as such.
- Tables 3 (how-long 4-col, mitigation-vs-repair 2-col, water categories 4-col).
  Links: all 26 annotated slugs linked; 0 self-links in `<main>`.
- Footer address "3560 Work Dr, Fort Myers, FL 33916, USA" EXACTLY ONCE (footer only).
  Google Maps embed of that address in the service-area section (1 iframe + fallback
  link). Map is blank in VM Chromium (tunnel blocked) — loads live; iframe markup
  verified, map-wrap has a dark background so a failed load shows dark, not white.
- Word-diff vs paste: SET inserted 0, SET removed 0, MULTISET removed 0.
  **"Condos split coverage" bullet DELETED per owner order** (authorized removal,
  recorded here, NOT a defect). Double period in "Ask before you plan the rebuild.."
  kept verbatim.

## /water-removal/
- Title "Emergency Water Removal & Extraction in Fort Myers | 24/7" (57),
  meta 150 chars, H1 "Emergency Water Removal in Fort Myers, FL",
  canonical /water-removal/, breadcrumb Home > Emergency Water Removal (visible,
  current page plain text, not a link).
- H2 13, H3 19 (11 FAQ + 8 chrome), tables 3, steps 5, FAQ 11 visible == 11 schema,
  no links inside FAQ answers, no `<details>` (always open).
- Schema @graph VERBATIM (WebPage, BreadcrumbList with item on both, Service,
  FAQPage 11) — references homepage #org/#website; NO address node here.
- Links: all 18 annotated slugs linked in `<main>`; 0 self-links.
- Word-diff vs paste: SET 0/0, MULTISET removed 0. No "sheza"/byline anywhere
  (the paste's "Nov 30, 2026 · @Sheza" byline is doc metadata, stripped, never rendered).
- GEO-TAG: NONE on this page (sitewide rule below).

## Measured slots (desktop)
- Hero photo card 495x371 (390px: 342x257; 320px: 272x204).
- Section figures: container content width 1132 desktop / 342 @390 / 272 @320.

## Image slots (conditional render, files do not exist yet — honestly empty)
- Homepage (5): hero, crew-work, drying, leak-damage, flood-storm.
- Water-removal (3): hero, equipment, surge.
- GEO-TAG: NONE installed yet. Sitewide rule (owner confirmed 2026-11-30 ~01:29 PKT):
  EXACTLY 5 geo-tagged images OVERALL, all 5 on the homepage (hero + 4 most
  prominent). ZERO geo-tags on inner pages. Alt texts are provisional slot-intent
  descriptions — rewrite from pixels at integration.

## CSS defects found + fixed during these pages
1. **Nav dropdown specificity bug:** `.main-nav ul { display: flex }` (0,1,1) beat
   `.nav-drop { display: none }` (0,1,0) — dropdowns were always open as a 1670px
   flex row, page overflowed to scrollW 2153 at 1440. Fixed by scoping the hide/show
   rules to `.main-nav .nav-drop`.
2. **320px header overflow:** brand (flex-shrink:0) + 48px toggle + padding exceeded
   320px (scrollW 389). Fixed with a <=400px rule: brand may shrink, name wraps to
   two lines, tagline hides.
3. **Footer phone tap targets** 29px tall -> inline-flex min-height 44px.
   **Menu-toggle** shrank to 36px wide -> flex-shrink:0.
4. **Header brand/nav wrapping at 1440** (brand 3 lines, "How It Works" 2 lines) ->
   nowrap on brand + nav, brand-name 17px, nav 16px, breakpoint 1024px -> 1199px.
   Header now 81px at 1440 and 1100.
5. tel: links never break mid-number; map-wrap dark background.
   (A further CSS brace defect from fix #2 was caught on the sewage page and is
   recorded in FINDINGS-sewage-cleanup.md — fixed, all pages re-measured.)

## Standing rules (sitewide)
- GEO-TAG: exactly 5 overall, all on homepage; zero on inner pages.
- FAQs ALWAYS OPEN, never collapsed/accordion.
- Paste link annotations are the ONLY authority for links; a page never links to
  itself from its own body; paste-structure markers are never rendered as copy.
- Content verbatim; no invented facts, certifications, reviews, rates or addresses.

## Files
- `src/pages/index.astro`, `src/pages/water-removal.astro`,
  `src/data/home-schema.json`, `src/data/water-removal-schema.json`,
  `qa/verify-homepage.py`, `qa/verify-water-removal.py`, `src/layouts/Layout.astro`,
  `src/styles/global.css`
- Screenshots: `qa/shots/home-*.png`, `qa/shots/water-removal-*.png`

## Open
- Images: 5 homepage + 3 water-removal frames pending from the image subagent
  (spawned 2026-11-30 ~01:19 PKT, still running at last check). Integration = view
  pixels, resize to measured slots, geo-tag EXACTLY the 5 homepage files with the
  real 3560 Work Dr coordinates (geocode first, do not invent), real alt text,
  re-verify.
- The /drying/ 6-city areaServed flag awaits the owner's call (see FINDINGS-drying.md).

## Images — homepage (round 1 + round 2) <!-- images-round2 -->

Full sitewide image findings: `qa/FINDINGS-homepage-images.md`. Per-slot viewed-pixel verdicts:
`qa/images/INSTALL-VERDICTS.md`. Hunter report (round 2): `qa/images/IMAGE-REPORT-2.md`.

| file | installed px | source (YouTube) | alt (installed) | geo-tag |
| --- | --- | --- | --- | --- |
| hero.jpg (+ hero@2x.jpg 990x742) | 495x371 | Armstrong video jUabFiLsg-M t=0:08 | Standing water on the wood floor of a flooded living room | YES — 26.62038, -81.84318 |
| crew-work.jpg (+ crew-work@2x.jpg 1400x780) | 1132x631 | Flood & Fire video J6plwSo-KGw t=0:28 | Technician's gloved hand pressing a Delmhorst moisture meter against a wet wood stud, reading 19.8 percent moisture | YES — 26.62038, -81.84318 |
| leak-damage.jpg (+ leak-damage@2x.jpg 1920x1080) | 1132x637 | Armstrong video jUabFiLsg-M t=0:03 | Water-stained and sagging ceiling drywall above a stairwell | YES — 26.62038, -81.84318 |
| flood-storm.jpg (1x only, native 1280x610) | 1132x540 | FOX 4 video X1bZJ9VbJRM t=0:30 | Flood-ruined sofa and refrigerator piled on the front lawn of a Fort Myers Shores home after Hurricane Ian | YES — 26.62038, -81.84318 |
| drying.jpg | 640x360 | 8R7hLGBumgU @ t=20 | Two blue air movers and a dehumidifier running in a room with flood cut walls and floor drying mats | YES — 26.62038, -81.84318 (the 5th and last geo-tag) |

Geo-tag budget COMPLETE: 5/5, all on the homepage. Zero geo-tags on any inner page.
Caveats (disclosed): hero shows no extractor; crew-work is a Michigan job per narration (no place
markers visible in the pixels); leak-damage is the same Armstrong walkthrough as the hero (different
room, no shared landmarks); flood-storm is aftermath, no standing water; drying.jpg is a FALLBACK
(640x360 in a 1132px slot, ~1.77x CSS upscale, soft on desktop) — full-res replacement coordinates
in `qa/FINDINGS-homepage-images.md`.

## Images (full-res batch 8) — 1 installed, 2026-11-30 <!-- images-fullres-batch8 -->

`drying.jpg` (homepage figure) replaced 640x360 with a 1351x760 full-res
frame (8R7hLGBumgU @ 23s, 720p max, cloud-browser batch 8). Two blue air
movers and a black dehumidifier running in a room with flood cut walls and
floor drying mats, yellow hose; sharp, well-lit; same scene as the installed
file, much sharper. No banner or watermark in the crop. Alt unchanged.
Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads), no close
aHash flags. `width`/`height` on the img tag set from the real size.
Verifier exit 0. Full batch-8 report: `qa/FINDINGS-fullres-batch8.md`.
