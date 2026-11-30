# FINDINGS — /cabinets/ (page 17) — 2026-11-30 ~03:04 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/cabinets.astro`, `src/data/cabinets-schema.json`,
`qa/verify-cabinets.py`, `qa/FINDINGS-cabinets.md`. Build is 17 pages.

## Source
`paste-cabinets-2026-11-30.md`, read fully (header notes first). Title "Water Damaged Cabinets in
Fort Myers, FL | Save or Replace?" (**59** chars), meta 154, H1 "Water Damaged Cabinets in Fort
Myers, FL: Dry Them or Replace Them", canonical /cabinets/, breadcrumb visible (current plain,
not a link).

## Content
- TWO lede paragraphs (para 1 = hero lede, para 2 = intro section) + 10 content H2s + FAQ H2
  = **11 H2s** (10 content + FAQ, no closing heading); H3 **18** (10 FAQ + 8 chrome); tables **2** (box-materials 3×6,
  water-source 3×4); numbered lists **1** (drying-in-place 7 steps — counted from the paste);
  bullet list **1** (signs, 6).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/cabinets-schema.json`, no hand transcription, per the page-11 lesson). WebPage
  **HAS "name" but NO "description"** — no description added. Service **NO "description"**
  (has url), **NO mainEntityOfPage** — nothing added. FAQPage keeps `isPartOf` #webpage.
  areaServed exactly 7 cities incl. Fort Myers Beach, no duplicates. No address node, no
  byline, no geo-tags.
- Byline (date line, no name this time) + page-tags header stripped: verified — neither
  string occurs in the saved file, the built page, or the schema (verifier gates).
- FAQ heading is "Frequently Asked Questions" as pasted (not "Common Questions About ...").

## Verifier — `qa/verify-cabinets.py` exit 0, ALL PASS first run
(re-run exit 0 after commit; sibling verifiers floors + appliance-leak + water-heater-leak
also re-run exit 0): page words 2234 vs paste 2208; word-diff SET 0/0, MULTISET removed 0
(inserted = repeats of paste words only: breadcrumb "Home" ×1, eyebrow, badge, buttons);
0 em/en dashes; FAQ 10 visible == 10 schema, text == schema 10/10, no `<details>`, no links
in FAQ answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).

## Playwright probe — ALL PASS (own server :8909 serving dist/, killed after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the two tables measure
390/334px inside their `.table-wrap` swipe containers — page scrollW stays 320, same pattern
as floors/water-heater-leak/flood-cleanup, not a defect. Real tap targets ≥44px (header Call
186×48, hero 277×56, **intro 277×56**, closing 277×56, float-call 301×59). Mobile menu opens
at 390 (verified True + screenshot).

## Screenshots viewed with my own eyes
Desktop full in 15 true PIL slices, 12,946px tall; 390 top, 320 top, 390 menu: hero (H1 wraps
cleanly to 5 lines, accent on "in Fort Myers, FL", phone tel-linked in lede para 1), hero Call
button + "Answered 24/7." note, intro paragraph 2 + intro Call button (mint pill, clean after
the intro), box-materials table (all 6 rows), water-source table (all 4 rows), signs bullets
(all 6), drying steps 01–07, countertops paragraphs, mold paragraphs, floodwater paragraph,
insurance paragraphs, before-the-next-leak paragraph, FAQ 10 all open ("Frequently Asked
Questions", H3 in the distinct color), closing CTA (verbatim CTA paragraph + Call button,
no heading), footer 4 cols (address once), bottom copyright line.
**Defects: NONE.** (390/320px floating-pill overlap of body text while scrolling is the known
fixed-element behaviour, same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 11
   "See X" / "see ..." mentions were left PLAIN TEXT per the standing rule: "see appliance
   leaks" (/appliance-leak/), "see ceiling leaks" (/ceiling-leak/), "see condo leaks"
   (/condo-leak/), "Structural drying" (/drying/), "as in water removal" (/water-removal/),
   "see how water damaged floors are handled" (/floors/), "the first-hour checklist"
   (/first-hour-checklist/), "See flood cleanup" (/flood-cleanup/), "sewage cleanup"
   (/sewage-cleanup/), "insurance and water damage claims" (/insurance/), "the steps for a
   burst pipe" (/burst-pipe/). Verifier gate enforces it: the only internal href inside
   `<main>` is `/` (breadcrumb Home). Same pending owner decision as the ten earlier
   link-free pages — the link-free pages are now **ELEVEN, 101 mentions total**.
2. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip
   section was invented (same as floors/appliance-leak/water-heater-leak). Hero still carries
   the Call button + "Answered 24/7." note + badge.
3. **NO "At a glance" table** — none in the paste, none invented.
4. **NO "Call-to-Action" heading** — the heading line in the paste is a structure label, not
   visible copy; removed per the owner's 2026-11-30 order (paste-structure labels are never
   rendered, keep it simple). The closing band holds only the verbatim CTA paragraph (phone
   inside) + Call button. There is NO separate "Call 239-356-3708 · Answered 24/7..."
   closing line on this page — none added.
5. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro
   kye baad call button lazmi"):** built in from the start on /cabinets/: the hero already has
   one (H1 + lede para 1), and the INTRO section (lede para 2) carries a second `btn-call`
   ("Call 239-356-3708", `tel:+12393563708`, same hero markup, class `intro-cta`) right after
   the intro paragraph, before the first content H2. No paste words changed — the button text
   repeats paste words only, so the word-diff still passes 0/0. Verified by gate in
   `qa/verify-cabinets.py` (intro block contains the btn-call before the first H2) + probe tap
   target 277×56 + viewed screenshot (slice02: mint pill button clean after the intro
   paragraph).

## Verifier note — breadcrumb "Home" IS a paste word here
The paste's first-read note suspected the body had NO standalone "home" (only "homes",
"house", "homeowners"). Checked programmatically on the content tokens (2208 tokens): the
body DOES contain standalone "home" ("how a flooded home is handled"), so the breadcrumb's
"Home" nav label needs NO exclusion from the word-diff input — like floors, unlike page 14.
Documented in `qa/verify-cabinets.py` and in the page source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `cabinets-hero.jpg` (hero,
  880×660), `cabinets-box.jpg` ("What the Box Is Made Of Decides the Outcome" section,
  1120×640), `cabinets-drying.jpg` ("What Drying Cabinets in Place Looks Like" section,
  1120×640). Hero renders the marked empty state; section figures render only when the file
  exists. No image sourced or installed by this build. Geo-tag: none on this page.

## Files
- `src/pages/cabinets.astro`, `src/data/cabinets-schema.json`, `qa/verify-cabinets.py`,
  `qa/FINDINGS-cabinets.md` — committed locally. Evidence: `qa/shots/cabinets/`
  (cb-1440-full.png + 15 slices, cb-1440-top, cb-390-top, cb-320-top, cb-390-menu,
  probe.json). Probe script `qa/probe-cabinets.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image
  integrator (in-flight); editing it now risked clobbering their changes, so the page-17
  entry must be folded in after the integrator lands (same as the page-8/9/10/11/12/13/14/
  15/16 entries). The paste file stays untracked (parent batches paste files later). No other
  coordinator's files touched.

## Gates table — 17 pages now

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
| /floors/ | 56 | 149 | 1 | 10==10 | 0/0 | 2 | 2 | 0 | exit 0 |
| **/cabinets/** | **59** | **154** | **1** | **10==10** | **0/0** | **2** | **1** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| cabinets-box.jpg | 640x360 | -epwO5ZawjM @ t=10 (corrected from t=8, a blurry hand on a countertop) | A swollen brown particleboard edge under a vanity countertop with water droplets on the cabinet door below | INSTALL as-is |
| cabinets-drying.jpg | 640x360 | vZlz3D_gt3Y @ f006 (t≈25) | A bathroom vanity with cabinet doors open and a black air mover on the floor in front | INSTALL as-is |
| cabinets-hero.jpg | 202x151 | 3GpzCWyD4Yw @ t=2 (corrected from t=10, blurry and washed) | A white kitchen cabinet with a swollen brown MDF core exposed at the bottom edge of a door | INSTALL as-is |

## Images (full-res pilot) — 2026-11-30, local only <!-- images-fullres-pilot -->

Full-resolution photo replaces the round-2 fallback. Source: cloud-browser screenshot of YouTube video 3GpzCWyD4Yw at 0:06 (1080p60), player frame cropped to 4:3 (437,300,965,696). Old 202x151 → new 528x396 (2.61x linear). QA by viewed pixels at 100%: sharp, scene matches the alt (white cabinet, swollen brown MDF core at the door's bottom edge), no captions, no overlays, no player chrome in the crop. Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads), nearest aHash dist 20. EXIF: ImageDescription only, no GPS, no XMP. Alt unchanged; img tag width/height set from the real file size. Verifier exit 0; overflow 0 at 1440/390/320; image loads (naturalWidth 528). Install script: `qa/images/install-fullres-pilot.py`. Full pilot report: `qa/FINDINGS-fullres-pilot.md`.

## Images (full-res batch 7) — 2 installed, 2026-11-30 <!-- images-fullres-batch7 -->

`cabinets-box.jpg` replaced 640x360 with a 1475x830 full-res frame
(-epwO5ZawjM @ 18s, 1080p, cloud-browser batch 7). Swollen brown
particleboard edge clearly visible under a vanity countertop, white cabinet
door below; sharp. Alt CORRECTED to "A swollen brown particleboard edge
under a vanity countertop above a white cabinet door" — water droplets are
NOT visible in this 18s frame (the 10s close-up showed them; 8-13s is a
ghosted transition). Display-size side-by-side
(`qa/images/stage-batch7/cabinets-box-side-by-side.jpg`, 1132x637) proves
the new frame reads clearly better than the installed close-up. Reuse net:
0 exact md5 vs the 99 PHP images (fresh disk reads), nearest aHash dist 14.

`cabinets-drying.jpg` replaced 640x360 with an 832x468 full-res frame
(vZlz3D_gt3Y @ 27s, 1080p, cloud-browser batch 7). Bathroom vanity with open
lower shelves, toilet, tub, and a black air mover on the floor in front at
right. The source is a vertical handheld video (832x828 frame); the 16:9
band (0,360,832,828) keeps the vanity + air mover and drops the mirror. The
installed file's black pillarbox bars are gone entirely. Trade-off: the air
mover is partially cut at the bottom edge (inherent to the source).
Display-size side-by-side
(`qa/images/stage-batch7/cabinets-drying-side-by-side.jpg`, 1132x637) proves
it. Reuse net: 0 exact md5; 1 close aHash flag (vs hero-sewage-cleanup.jpg,
dist 9) adjudicated NOT a reuse by full-size viewed pixels — the PHP photo
is a hazmat-suited technician vacuuming black sewage, a completely different
photo. Alt unchanged. `width`/`height` on both img tags set from the real
sizes. Verifier exit 0. Full batch-7 report:
`qa/FINDINGS-fullres-batch7.md`.
