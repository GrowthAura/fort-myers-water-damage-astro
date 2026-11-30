# FINDINGS — /ceiling-leak/ (Page 6) — Fort Myers Astro rebuild

Date: 2026-11-30 ~02:00–02:15 PKT. Local only. No push/deploy.

## Source
`paste-ceiling-leak-2026-11-30.md` (FINAL paste, read fully).

## SEO
- Title: "Water Leaking Through Ceiling in Fort Myers, FL | 24/7" (54 chars)
- Meta: 148 chars, as given.
- H1: "Water Leaking Through the Ceiling in Fort Myers, FL" (1 per page).
- Canonical: https://fortmyerswaterdamagerestoration.us/ceiling-leak/
- Breadcrumb: Home > Water Leaking Through the Ceiling, rendered visibly; current page plain text, not a link.
- Trust strip: "Answered 24/7 · Moisture and thermal-camera mapping · Wet insulation removal · Photos for your claim".
- Final CTA: "Ceiling leaking in your Fort Myers home right now? Keep everyone out from under it, cut power to wet fixtures and call 239-356-3708, answered 24/7, including holidays and the days after a storm. The sooner the ceiling is opened and dried, the less of it has to be replaced." (closing CTA band with Call button).

## Content
- 14 content H2s + FAQ H2 + closing H2 = 16 H2s; H3 20 (12 FAQ + 8 chrome).
- Tables: 3 — where-the-water-comes-from 4-col × 7 rows; roof type 3-col × 4 rows; attic insulation 3-col × 3 rows. (First-column cells bold via CSS `td:first-child`, same as ac-leak.)
- Numbered lists: 3 — do-this-right-now 6, how-a-wet-ceiling-is-dried 6, condo 4 (all ol.steps numbered cards).
- Annotated links: 6 — /flood-cleanup/ ("Storm and flood cleanup"), /drying/ ("How structural drying works"), /water-removal/ ("emergency water removal"), /condo-leak/ ("Condo water damage"), /burst-pipe/ ("Burst pipe water damage"), /insurance/ ("How insurance handles water damage in Florida").
- Schema: pasted @graph VERBATIM (WebPage, BreadcrumbList, Service 7 cities + mainEntityOfPage, FAQPage). Saved file's schema is pretty-printed — same nodes/values as pasted, whitespace only.
- Numbered labels "4. Page copy, part 2" / "5. FAQ and final CTA" are paste-structure markers, NOT visible copy. The paste has a bare line "Call 239-356-3708" after the lede (button-label line) — the verifier strips lines matching `^Call 239-356-3708$` from expected words.
- "Relieving a single bulge." rendered as a bold-lead paragraph (paste wording verbatim).
- Insurance bullet 1 rendered as PLAIN text + link (not a bold lead) — the paste bullet is one plain sentence; bolding the whole sentence would misrepresent its structure. (Caught and fixed during the build, before verification.)

## Rules honoured
- FAQs ALWAYS OPEN: 12 visible == 12 schema, visible text == schema text 12/12; no `<details>`; no links inside FAQ answers.
- GEO-TAG: NONE on this page (sitewide rule: only 5 total, all on homepage).
- No byline words anywhere. No address in schema (address lives on homepage #org only). Footer address exactly once.

## Verifier — ALL PASS first run
`qa/verify-ceiling-leak.py` exit 0 (2026-11-30 ~02:0x PKT): page words 2488 vs paste words 2438; word-diff SET 0/0, MULTISET removed 0; multiset inserted = repeats of paste words only (eyebrow, breadcrumb current page, trust-strip sub-lines, hero badge, buttons, "Answered 24/7." hero note); 0 em/en dashes (paste-file em dashes exist ONLY in header comments + the JSON-LD heading, never in content); no "sheza"; H1=1, H2=16, H3=20; title 54; meta present; canonical /ceiling-leak/; FAQ 12 visible == 12 schema, visible text == schema text 12/12; no `<details>`; no links in FAQ answers; tables==3; numbered lists==3; breadcrumb visible, current not a link; no address in schema; footer address exactly once; closing CTA H2 present; exactly 1 JSON-LD block; schema == paste verbatim (values); BreadcrumbList item on both; references #org/#website; areaServed 7 cities incl. Fort Myers Beach; all internal hrefs in known set; 0 self-links in `<main>`; all 6 annotated slugs linked; contrast all pairs ≥4.5:1.

## Playwright probe — ALL PASS (2026-11-30 ~02:0x PKT)
- 1440: scrollW 1440, wide [], small [], heroBox [495, 371], H1 581px/60px.
- 390: scrollW 390, heroBox [342, 257]. 320: scrollW 320, heroBox [272, 204].
- Mobile menu opens: True.

## Screenshots — viewed with own eyes (2026-11-30 ~02:10 PKT)
- `cl-1440-top.png`: header one line, breadcrumb, eyebrow, H1 4 lines balanced ("in Fort Myers, FL" mint), lede readable, phone intact, Call button, "Answered 24/7." line, hero empty-state + badge, floating pill bottom-right. Clean.
- `cl-1440-full.png` (16340px, sliced into 4, all viewed): trust strip 4 columns; H2s deep green; steps 01–06 horizontal cards (do-this-now + how-dried + condo 01–04); sagging bullets + bold-lead "Relieving a single bulge." paragraph; where-water table 7 rows; why-isn't-it-raining; why-so-common bullets; roof table 4 rows with "Storm and flood cleanup" link; insulation table 3 rows; attic bullets; popcorn section; insurance bullets with "Burst pipe water damage" link (plain) + "How insurance handles water damage in Florida" link; prevention bullets; FAQ 12 all open with terracotta H3 questions; closing CTA band; footer 4 columns (brand + address once, Services incl. "Ceiling leak water damage", Company + Areas, Emergency line). Clean.
- `cl-390-top.png`: brand wraps 2 lines, tagline hidden, toggle 48px, no overflow, H1 4 lines, lede clean. Floating pill overlaps the Call button — same fixed-element behaviour as ac-leak @390, expected, not a defect.
- `cl-320-top.png`: brand wraps "Fort Myers Water / Damage", tagline hidden, toggle 48px, no overflow, H1 readable, phone intact.
- `cl-390-menu.png`: menu opens, Services list clean (includes "Ceiling leak water damage").
- **Defects found: NONE.**

## Image slots (conditional, files do not exist yet)
- `public/images/ceiling-leak-hero.jpg` (hero)
- `public/images/ceiling-leak-sagging.jpg` ("Is a sagging ceiling..." section)
- `public/images/ceiling-leak-drying.jpg` ("How a wet ceiling is dried..." section)
- Alt texts provisional until pixel review. No agent briefed for these yet.

## Files
- `src/pages/ceiling-leak.astro`
- `src/data/ceiling-leak-schema.json` (7800 bytes; FAQ 12; areaServed 7 cities incl. Fort Myers Beach)
- `qa/verify-ceiling-leak.py`
- `qa/FINDINGS-ceiling-leak.md` (this file)

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| ceiling-leak-drying.jpg | 640x360 | jg45cIRuBHM @ t=25 | A blue air mover on a tile floor against a wall with a black floor drying mat | INSTALL as-is |
| ceiling-leak-hero.jpg | 480x360 | kMcbTJaVPuU @ t=230 | A white ceiling with a dark square hole and brown water stains around it | INSTALL as-is |
| ceiling-leak-sagging.jpg | 544x360 | UerSWuet54Y @ t=570 | A ceiling panel sagging down with a large brown water stain | INSTALL as-is |

## Images (full-res batch 3) — hero installed, 2026-11-30 <!-- images-fullres-batch3 -->

`ceiling-leak-hero.jpg` replaced 480x360 with a 940x705 full-res frame
(kMcbTJaVPuU @ 235s, 1080p, cloud-browser batch 3). Ceiling with a dark
square hole and peeling water-stained paint around it. Crop
(180,0,1120,705): the mouse cursor (x~1160) and the red YouTube Subscribe
button (bottom-right corner) are excluded by the right edge. ALT CORRECTED:
the ceiling is beige/tan, not white — "white" -> "beige". `width`/`height`
on the img tag set from the real size. Crop viewed at 100%. Verifier exit
0. Full batch-3 report: `qa/FINDINGS-fullres-batch3.md`.

## Images (full-res batch 5) — sagging figure installed, 2026-11-30 <!-- images-fullres-batch5 -->

`ceiling-leak-sagging.jpg` replaced 544x360 with a 1251x828 full-res frame
(UerSWuet54Y @ 576s, 720p max, cloud-browser batch 5; requested 570s had a
man drilling obscuring the panel). Popcorn ceiling panel sagging down with a
large brown water stain, worker in mask/ear protection bottom-right not
obscuring the panel; slight softness; no banner/watermark. Crop
(110,0,1361,828). `width`/`height` on the img tag set from the real size.
Verifier exit 0. Full batch-5 report: `qa/FINDINGS-fullres-batch5.md`.

## Images (full-res batch 7) — 1 installed, 2026-11-30 <!-- images-fullres-batch7 -->

`ceiling-leak-drying.jpg` replaced 640x360 with a 1475x830 full-res frame
(jg45cIRuBHM @ 26s, 1080p, cloud-browser batch 7). Blue air mover on a tile
floor against a wall; the black floor drying mat is mostly obscured behind
the air mover (only a dark edge at top). Alt CORRECTED to "A blue air mover
on a tile floor against a wall" — the mat clause is dropped. Display-size
side-by-side (`qa/images/stage-batch7/ceiling-leak-drying-side-by-side.jpg`,
1132x637) proves the new frame reads clearly better than the installed file
(the mover's details legible, the installed file mushy). Source is
soft/shaky handheld; the new frame is still much sharper. Reuse net: 0
exact md5 vs the 99 PHP images (fresh disk reads), nearest aHash dist 16.
`width`/`height` on the img tag set from the real size. Verifier exit 0.
Full batch-7 report: `qa/FINDINGS-fullres-batch7.md`.
