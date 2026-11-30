# FINDINGS — /floors/ (page 16) — 2026-11-30 ~02:53 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/floors.astro`, `src/data/floors-schema.json`,
`qa/verify-floors.py`, `qa/FINDINGS-floors.md`. Build is 16 pages.

## Source
`paste-floors-2026-11-30.md`, read fully (header notes first). Title "Water Damaged Floors in
Fort Myers, FL | Dry or Replace?" (**56** chars), meta 149, H1 "Water Damaged Floors in Fort
Myers, FL", canonical /floors/, breadcrumb visible (current plain, not a link).

## Content
- TWO lede paragraphs (para 1 = hero lede, para 2 = intro section with tel-linked phone) +
  9 content H2s + FAQ H2 = **10 H2s** (no closing heading - structure label removed per owner order 2026-11-30); H3 **18** (10 FAQ + 8 chrome);
  tables **2** (how-to-tell 2×5, floor-by-floor 3×9); numbered lists **2**
  (check-under-floor 6, drying 7 — counted from the paste).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/floors-schema.json`, no hand transcription, per the page-11 lesson). WebPage
  **HAS "name" but NO "description"** — no description added. Service **NO "description"**
  (has url), **NO mainEntityOfPage** — nothing added. FAQPage keeps `isPartOf` #webpage.
  areaServed exactly 7 cities incl. Fort Myers Beach, no duplicates. No address node, no
  byline, no geo-tags.
- Byline (date line, no name this time) + page-tags header stripped: verified — neither
  string occurs in the saved file, the built page, or the schema (verifier gates).

## Verifier — `qa/verify-floors.py` exit 0, ALL PASS first run
(re-run exit 0 after commit; sibling verifiers water-heater-leak + appliance-leak +
flood-cleanup + slab-leak also re-run exit 0): page words 1782 vs paste 1758; word-diff
SET 0/0, MULTISET removed 0 (inserted = repeats of paste words only: breadcrumb "Home",
eyebrow, badge, buttons); 0 em/en dashes; FAQ 10 visible == 10 schema, text == schema
10/10, no `<details>`, no links in FAQ answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper /
9.11:1 white; H3 6.85:1 / 7.47:1).

## Playwright probe — ALL PASS (own server :8909 serving dist/, killed after)
scrollW == viewport at 1440/390/320, wide [] at 1440; at 390/320 the 3-col floor-by-floor
table measures 402px but sits inside `.table-wrap` (overflow-x:auto) — page scrollW stays
390/320, same pattern as water-heater-leak/flood-cleanup/slab-leak/burst-pipe/mobile-home,
not a defect. Real tap targets ≥44px (header Call 186×48, hero 277×56, closing 277×56,
float-call 301×59). Mobile menu opens at 390 (verified True + screenshot).

## Screenshots viewed with my own eyes
Desktop full in 14 true PIL slices, 12,560px tall; 390 top, 320 top, 390 menu: hero (H1
wraps cleanly to 3 lines, accent on "in Fort Myers, FL"), intro paragraph 2, check-under-
floor steps 01–06, how-to-tell table (all 5 rows), floor-by-floor table (all 9 rows),
two-cautions paragraph, under-the-floor bullets (all 6), drying steps 01–07, humidity
paragraph, new-flooring + mold-watch paragraphs, matching paragraph, insurance bullets
(all 4), protecting bullets (all 5), FAQ 10 all open, closing CTA (verbatim CTA paragraph
+ Call button, no heading), footer 4 cols (address once), bottom
copyright line. **Defects: NONE.** (390/320px floating-pill overlap of body text while
scrolling is the known fixed-element behaviour, same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 7
   "See X" / "see ..." mentions were left PLAIN TEXT per the standing rule: "the first-hour
   water damage checklist" (/first-hour-checklist/), "See slab leak water damage"
   (/slab-leak/), "See water damaged kitchen cabinets" (/cabinets/), "see mobile home water
   damage" (/mobile-home/), "See emergency water removal." (/water-removal/), "See structural
   drying." (/drying/), "water damage insurance in Florida" (/insurance/). Verifier gate
   enforces it: the only internal href inside `<main>` is `/` (breadcrumb Home). Same pending
   owner decision as the nine earlier link-free pages — the link-free pages are now
   **TEN, 90 mentions total**.
2. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip
   section was invented (same as appliance-leak/water-heater-leak). Hero still carries the
   Call button + "Answered 24/7." note + badge.
3. **NO "At a glance" table** — none in the paste, none invented.
4. **NO "Call-to-Action" heading** — the heading line in the paste is a structure label, not
   visible copy; removed per the owner's 2026-11-30 order (paste-structure labels are never
   rendered, keep it simple). The closing band holds only the verbatim CTA paragraph (phone
   inside) + Call button. There is NO separate "Call 239-356-3708 · Answered 24/7..."
   closing line on this page — none added.
5. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro
   kye baad call button lazmi"):** after EVERY page's intro a real Call button must appear.
   Built in from the start on /floors/: the hero already has one (H1 + lede para 1), and the
   INTRO section (lede para 2) now carries a second `btn-call` ("Call 239-356-3708",
   `tel:+12393563708`, same hero markup, class `intro-cta`) right after the intro paragraph,
   before the first content H2. No paste words changed — the button text repeats paste words
   only, so the word-diff still passes 0/0. Verified by gate in `qa/verify-floors.py` (intro
   block contains the btn-call before the first H2) + probe tap target 277×56 + viewed
   screenshot (slice01: mint pill button clean after the intro paragraph). The rule applies
   to ALL future pages; pages 1–15 get it via a separate retrofit coordinator.

## Verifier note — breadcrumb "Home" is a paste word here
Unlike page 14, this paste's body contains standalone "home" ("shows in your home"), so
the breadcrumb's "Home" nav label needs NO exclusion from the word-diff input. Documented
in `qa/verify-floors.py`.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `floors-hero.jpg` (hero,
  880×660), `floors-types.jpg` ("Floor by Floor: What Gets Saved" section, 1120×640),
  `floors-drying.jpg` ("How Wet Floors Are Dried" section, 1120×640). Hero renders the
  marked empty state; section figures render only when the file exists. No image sourced
  or installed by this build. Geo-tag: none on this page.

## Files
- `src/pages/floors.astro`, `src/data/floors-schema.json`, `qa/verify-floors.py`,
  `qa/FINDINGS-floors.md` — committed locally. Evidence: `qa/shots/floors/`
  (fl-1440-full.png + 14 slices, fl-1440-top, fl-390-top, fl-320-top, fl-390-menu,
  probe.json). Probe script `qa/probe-floors.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image
  integrator (in-flight); editing it now risked clobbering their changes, so the page-16
  entry must be folded in after the integrator lands (same as the page-8/9/10/11/12/13/14
  entries). The paste file stays untracked (parent batches paste files later). No other
  coordinator's files touched.

## Gates table — 16 pages now

| Page | Title | Meta | H1 | FAQ vis==schema | Word-diff SET | Tables | Lists | Body links | Verifier |
|---|---|---|---|---|---|---|---|---|---|
| / (home) | 58 | 150 | 1 | 8==8 | 0/0 | 3 | — | 26 | exit 0 |
| /water-removal/ | 57 | 150 | 1 | 11==11 | 0/0 | 3 | 5 steps | 18 | exit 0 |
| /drying/ | 57 | 139 | 1 | 10==10 | 0/0 | 3 | 2 | 11 | exit 0 |
| /sewage-cleanup/ | 56 | 135 | 1 | 14==14 | 0/0 | 2 | 3 | 6 | exit 0 |
| /ac-leak/ | 52 | 141 | 1 | 13==13 | 0/0 | 2 | 2 | 7 | exit 0 |
| /ceiling-leak/ | 54 | 148 | 1 | 12==12 | 0/0 | 3 | 3 | 6 | exit 0 |
| /condo-leak/ | 54 | 150 | 1 | 12==12 | 0/0 | 3 | 2 | 0 | exit 0 |
| /cast-iron-pipe/ | 55 | 149 | 1 | 12==12 | 0/0 | 3 | 3 | 0 | exit 0 |
| /vacant-home/ | 59 | 141 | 1 | 9==9 | 0/0 | 3 | 3 | 0 | exit 0 |
| /burst-pipe/ | 56 | 141 | 1 | 10==10 | 0/0 | 4 | 2 | 0 | exit 0 |
| /mobile-home/ | 58 | 143 | 1 | 10==10 | 0/0 | 4 | 2 | 0 | exit 0 |
| /slab-leak/ | 55 | 152 | 1 | 10==10 | 0/0 | 4 | 2 | 0 | exit 0 |
| /flood-cleanup/ | 58 | 151 | 1 | 10==10 | 0/0 | 2 | 2 | 0 | exit 0 |
| /water-heater-leak/ | 57 | 152 | 1 | 10==10 | 0/0 | 3 | 2 | 0 | exit 0 |
| /appliance-leak/ | 60 | 146 | 1 | 10==10 | 0/0 | 3 | 2 | 0 | exit 0 |
| **/floors/** | **56** | **149** | **1** | **10==10** | **0/0** | **2** | **2** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| floors-drying.jpg | 640x360 | HE9aVU_9D-A @ f009 (t≈80) | A man kneeling beside a yellow air mover on a hardwood floor with a blue dehumidifier behind him | INSTALL as-is |
| floors-hero.jpg | 480x360 | lX8-FL29btU @ t=55 (corrected from t=35, a dry floor) | Vinyl planks with a section removed, black underlayment exposed with water beading on it and a lifted plank | INSTALL as-is |
| floors-types.jpg | 640x360 | zpZH6OFPBFA @ f010 (t≈90) | Water pooling at vinyl plank seams on a floor | INSTALL as-is |

## Images (full-res batch 3) — hero installed, 2026-11-30 <!-- images-fullres-batch3 -->

`floors-hero.jpg` replaced 480x360 with a 940x705 full-res frame
(lX8-FL29btU @ 59s, 1080p, cloud-browser batch 3). Vinyl planks with a
section removed, black underlayment exposed with water beading on it and a
lifted plank; exact match, sharp, well-lit. Crop (160,0,1100,705): the
mouse cursor (x~1255) is excluded by the right edge. Alt unchanged.
`width`/`height` on the img tag set from the real size. Crop viewed at
100%. Verifier exit 0. Full batch-3 report: `qa/FINDINGS-fullres-batch3.md`.

## Images (full-res batch 9) — drying + types installed, 2026-11-30 <!-- images-fullres-batch9 -->

`floors-drying.jpg` replaced 640x360 with a 1351x760 full-res frame
(HE9aVU_9D-A @ 84s, 1080p, cloud-browser batch 9). Man kneeling beside a
yellow air mover on a hardwood floor, blue dehumidifier behind him; same
moment as the installed file, visibly crisper (air-mover grille, man's
face). "Timberland" on his sleeve is in-scene clothing branding.
`floors-types.jpg` replaced 640x360 with a 1351x760 full-res frame
(zpZH6OFPBFA @ 95s, 1080p). Water pooling at vinyl-plank seams, shoe
right; same moment, sharper. The ~1:31 frame's burned-in 'Free guide +
project resources at DIYBandit.com' banner and HOME EMERGENCY card were
avoided by using 1:35; the DIY Bandit watermark bottom-right in the full
frame is NOT in the crop (corner viewed at 100%). Both alts unchanged.
`width`/`height` on the img tags set from the real sizes. Display-size
side-by-sides prove both (`qa/images/stage-batch9/floors-drying-side-by-side.jpg`,
`qa/images/stage-batch9/floors-types-side-by-side.jpg`). Verifier exit 0.
Full batch-9 report: `qa/FINDINGS-fullres-batch9.md`.
