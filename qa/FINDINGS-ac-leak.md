# FINDINGS — /ac-leak/ (Page 5) — Fort Myers Astro rebuild

Date: 2026-11-30 ~01:47–02:00 PKT. Local only. No push/deploy.

## Source
`paste-ac-leak-2026-11-30.md` (FINAL paste, read fully). The file was already staged in commit dceaa3c.

## SEO
- Title: "AC Leak Water Damage in Fort Myers, FL | 24/7 Drying" (52 chars)
- Meta: 141 chars, as given.
- H1: "AC Leak Water Damage in Fort Myers, FL" (1 per page).
- Canonical: https://fortmyerswaterdamagerestoration.us/ac-leak/
- Breadcrumb: Home > AC Leak Water Damage, rendered visibly; current page plain text, not a link.
- Trust strip: "Answered 24/7 · Moisture readings logged · Thermal camera mapping · Photos for your claim".
- Final CTA: "AC leaking in your Fort Myers home right now? Turn the system off, catch the water and call 239-356-3708, answered 24/7, including holidays and the days after a storm. The sooner the ceiling and walls are measured, the less has to be cut out." (closing CTA band with Call button).

## Content
- 13 content H2s + FAQ H2 + closing H2 = 15 H2s; H3 21 (13 FAQ + 8 chrome).
- Tables: 2 — what-you-see 3-col × 7 rows; where-water-goes 3-col × 4 rows.
- Numbered lists: 2 — do-this-first 6, condo steps 5 (both ol.steps numbered cards).
- Annotated links: 7 — /first-hour-checklist/ ("the first-hour water damage checklist"), /ceiling-leak/ ("ceiling leak water damage"), /drying/ ("Structural drying"), /floors/ ("Water-damaged floors"), /condo-leak/ ("Condo water damage"), /insurance/ ("How insurance handles water damage in Florida"), /vacant-home/ ("Water damage in vacant homes").
- Schema: pasted @graph VERBATIM (WebPage, BreadcrumbList, Service 7 cities + mainEntityOfPage, FAQPage). Service name is "AC Leak Water Damage Restoration in Fort Myers, FL" (with "Restoration"; the H1 does not have it) — verbatim, not a mismatch.
- Numbered labels "4. Page copy, part 2" / "5. FAQ and final CTA" are paste-structure markers, NOT visible copy.
- The paste has a bare line "Call 239-356-3708" after the lede (button-label line, no "Buttons:" prefix) — the verifier strips lines matching `^Call 239-356-3708$` from expected words.

## Rules honoured
- FAQs ALWAYS OPEN: 13 visible == 13 schema, visible text == schema text 13/13; no `<details>`; no links inside FAQ answers.
- GEO-TAG: NONE on this page (sitewide rule: only 5 total, all on homepage).
- No byline words anywhere. No address in schema (address lives on homepage #org only). Footer address exactly once.

## Verifier — ALL PASS first run
`qa/verify-ac-leak.py` exit 0 (2026-11-30 ~01:47 PKT): page words 2761 vs paste words 2710; word-diff SET 0/0, MULTISET removed 0; multiset inserted = repeats of paste words only; 0 em/en dashes; no "sheza"; H1=1, H2=15, H3=21; title 52; meta present; canonical /ac-leak/; FAQ 13 visible == 13 schema, visible text == schema text 13/13; no `<details>`; no links in FAQ answers; tables==2; numbered lists==2; breadcrumb visible, current not a link; no address in schema; footer address exactly once; closing CTA H2 present; exactly 1 JSON-LD block; schema == paste verbatim (values); BreadcrumbList item on both; references #org/#website; areaServed 7 cities incl. Fort Myers Beach; all internal hrefs in known set; 0 self-links in `<main>`; all 7 annotated slugs linked; contrast all pairs ≥4.5:1.

## Playwright probe — ALL PASS (2026-11-30 ~01:47 PKT)
- 1440: scrollW 1440, wide [], small [], heroBox [495, 371], H1 581px/60px.
- 390: scrollW 390, heroBox [342, 257]. 320: scrollW 320, heroBox [272, 204].
- Mobile menu opens: True.

## Screenshots — viewed with own eyes (2026-11-30 ~02:00 PKT)
- `ac-1440-top.png`: header one line, breadcrumb, eyebrow, H1 3 lines balanced ("in" + "Fort Myers, FL" mint), lede readable, phone intact, Call button, "Answered 24/7." line, hero empty-state + badge, floating pill bottom-right, wavy divider. Clean.
- `ac-1440-full.png` (16130px, sliced into 4, all viewed): trust strip 4 columns; H2s deep green; steps 01–06 horizontal cards; what-you-see table 7 rows; where-water-goes table 4 rows; causes bullets; backup-drain bullets; signs bullets; AC repair vs restoration bullets; drying bullets; condensate section; condo steps 01–05; insurance bullets; prevention bullets; FAQ 13 all open with terracotta H3 questions; closing CTA band; footer 4 columns (brand + address once, Services, Company + Areas, Emergency line). Clean — the 640px brace fix holds (footer 4 cols at 1440).
- `ac-390-top.png`: brand wraps 2 lines, tagline hidden, toggle 48px, no overflow, H1 3 lines, lede clean, Call button. Floating pill overlaps the "Answered 24/7." line — same fixed-element behaviour as sewage @390, expected, not a defect.
- `ac-320-top.png`: brand wraps "Fort Myers Water / Damage", tagline hidden, toggle 48px, no overflow, H1 readable, phone intact.
- `ac-390-menu.png`: menu opens, Services list clean.
- **Defects found: NONE.**

## Image slots (conditional, files do not exist yet)
- `public/images/ac-leak-hero.jpg` (hero)
- `public/images/ac-leak-mapping.jpg` ("AC repair versus restoration" section)
- `public/images/ac-leak-ceiling.jpg` ("How AC leak damage is dried" section)
- Alt texts provisional until pixel review. No agent briefed for these yet.

## Files
- `src/pages/ac-leak.astro`
- `src/data/ac-leak-schema.json` (FAQ 13; areaServed 7 cities incl. Fort Myers Beach)
- `qa/verify-ac-leak.py`
- `qa/FINDINGS-ac-leak.md` (this file)

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| ac-leak-ceiling.jpg | 640x360 | qAxJb0J1HH0 @ f002 (t≈10) | A long water stain streak on a white ceiling | INSTALL as-is |
| ac-leak-hero.jpg | 480x360 | UhdEyTKozII @ f003 (t≈20) | A hand touching a rust stained condensate drain pan under a ceiling air handler | INSTALL as-is |
| ac-leak-mapping.jpg | 640x284 | 6LHEO6giT2A @ f001 (t=0) | A hand holding a thermal camera showing a thermal image of a wall | INSTALL as-is |

## Images (full-res pilot) — 2026-11-30, local only <!-- images-fullres-pilot -->

Full-resolution photo replaces the round-2 fallback. Source: cloud-browser screenshot of YouTube video UhdEyTKozII at 0:21 (2160p 4K), player frame cropped to 4:3 (229,68,1138,750). Old 480x360 → new 909x682 (1.89x linear). HAND DISCLOSURE: the hand is fingertips-only at 0:21 (two fingertips touching the pan at the bottom-right corner). The 0:18 frame shows the full hand but carries a buffering spinner; the 0:20 frames are washed out — so 0:21 is the best clean full-res frame; the alt ("a hand touching...") stays accurate. The channel's small red Subscribe watermark at the frame's right edge is excluded by the centred crop. QA by viewed pixels at 100%: sharp, scene matches the alt (rust-stained condensate drain pan under a ceiling air handler), no captions, no overlays, no progress bar in the crop (bar top row measured y=758, crop ends y=750). Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads), nearest aHash dist 24. EXIF: ImageDescription only, no GPS, no XMP. Alt unchanged; img tag width/height set from the real file size. Verifier exit 0; overflow 0 at 1440/390/320; image loads (naturalWidth 909). Install script: `qa/images/install-fullres-pilot.py`. Full pilot report: `qa/FINDINGS-fullres-pilot.md`.

## Images (full-res batch 5) — mapping figure installed, alt corrected, 2026-11-30 <!-- images-fullres-batch5 -->

`ac-leak-mapping.jpg` replaced 640x284 with a 1037x460 full-res frame
(6LHEO6giT2A @ 0s exact, 1080p, cloud-browser batch 5). Thermal camera
close-up, yellow/pink thermal image, all three on-screen readings (73.2, 77.3,
70.0) fully visible. The burned-in "CALIBER HOME INSPECTIONS, LLC" banner
(white-text top row y=620) and the leg at top-right are both excluded by
ending the crop at x=1037 (crop (0,215,1037,675)). The camera's top curve and
E8 logo are cut by this crop — no clean crop keeps both the full display and
the camera top at the slot ratio; disclosed trade-off. The first staged crop
(0,30,1290,602) cut the display bottom and was rejected + restaged twice.
ALT CORRECTED: no hand is visible in any frame of this video — "a hand
holding a thermal camera" -> "a thermal camera". The installed alt was wrong
for the installed file too, and the installed file carried a tiny CALIBER
house-logo sliver at its bottom-right corner, which the new crop removes.
`width`/`height` on the img tag set from the real size. Verifier exit 0.
Full batch-5 report: `qa/FINDINGS-fullres-batch5.md`.

## Images (full-res batch 6) — ceiling figure installed, 2026-11-30 <!-- images-fullres-batch6 -->

`ac-leak-ceiling.jpg` replaced 640x360 with a 1458x820 full-res frame
(qAxJb0J1HH0 @ 9s, 1080p, cloud-browser batch 6). Long T-shaped water
stain streak on a white ceiling; faint in reality but clearly visible,
and crisper than the installed file at display size (side-by-side proves
it). The 12s burned-in text 'Water stains on your ceiling' was avoided.
The small SIC (Silver Cymbal) watermark the browser reported in the full
frame is NOT in the player crop: 0 red pixels in the bottom-right corner
by PIL scan. Alt unchanged. `width`/`height` on the img tag set from the
real size. Verifier exit 0. Full batch-6 report:
`qa/FINDINGS-fullres-batch6.md`.
