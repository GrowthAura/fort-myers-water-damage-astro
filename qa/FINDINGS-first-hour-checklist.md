# FINDINGS — /first-hour-checklist/ (page 19) — 2026-11-30 ~03:16 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 5 files: `src/pages/first-hour-checklist.astro`, `src/data/first-hour-checklist-schema.json`,
`qa/verify-first-hour-checklist.py`, `qa/FINDINGS-first-hour-checklist.md`, `src/styles/global.css` (1-line step-number fix, see below).
Build is 19 pages.

## Source
`paste-first-hour-checklist-2026-11-30.md`, read fully (header notes first). Title "What to Do After Water Damage
in Fort Myers, FL | First Hour" (**60** chars), meta 155, H1 "What to Do After Water Damage in Fort Myers, FL: The
First-Hour Checklist", canonical /first-hour-checklist/, breadcrumb visible (current plain, not a link).

## Content
- TWO intro paragraphs (para 1 = hero lede, para 2 = intro section) + 7 content H2s + FAQ H2 = **8 H2s** (NO closing
  H2 — see the "Call-to-Action" label note below); H3 **18** (10 FAQ + 8 chrome); tables **2** (shut-off 3×4,
  by-situation 3×9); numbered lists **1** (first-hour checklist 10 steps — counted from the paste); bullet lists **2**
  (what-not-to-do 7, photos-and-notes 7).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/first-hour-checklist-schema.json`, no hand transcription, per the page-11 lesson). WebPage **HAS "name"
  but NO "description"** — no description added. Service **NO "description"** (has url), **NO mainEntityOfPage** —
  nothing added; serviceType kept exactly as pasted: "Water damage first-hour response". FAQPage keeps `isPartOf`
  #webpage. areaServed exactly 7 cities incl. Fort Myers Beach, no duplicates. No address node, no byline, no geo-tags.
- Byline (date line, no name this time) + page-tags header stripped: verified — neither string occurs in the saved
  file, the built page, or the schema (verifier gates).
- FAQ heading is "Frequently Asked Questions" as pasted (not "Common Questions About ...").
- This paste has NO "## H1:" section heading (the H1 lives in the SEO fields table) — the verifier adds the H1
  line from the table to the expected words, so its "FL" is a paste word (documented in the verifier).

## Verifier — `qa/verify-first-hour-checklist.py` exit 0, ALL PASS
(75 PASS; re-run exit 0 after commit; sibling verifiers commercial + floors + cabinets + water-heater-leak +
slab-leak also re-run exit 0): page words 1921 vs paste 1889; word-diff SET 0/0, MULTISET removed 0
(inserted = repeats of paste words only: breadcrumb "Home" ×1, eyebrow, badge, buttons, "Call 239-356-3708" ×4);
0 em/en dashes; FAQ 10 visible == 10 schema, text == schema 10/10, no `<details>`, no links in FAQ answers;
contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).
Own catches fixed in-round (both verifier-side, not page defects): (1) the first run failed word-diff on two
counts — the "Call-to-Action" exclusion regex ran AFTER the generic H2-strip, which had already reduced the
heading line to a bare "Call-to-Action" token (fixed by removing the label line BEFORE the generic strip), and
"fl" showed as inserted because the H1 lives in the SEO fields table, not in a "## H1:" section (fixed by
adding the H1 line to expected words); (2) my three image alt texts used em dashes — the homepage pattern
uses none, and alts land in dist once images are installed, so all three were rewritten without dashes
before the first build.

## Playwright probe — ALL PASS (own server :8909 serving dist/, killed after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the two tables measure 324/367px
inside their `.table-wrap` swipe containers — page scrollW stays 320, same pattern as commercial/cabinets,
not a defect. Real tap targets ≥44px (header Call 186×48, hero 277×56, **intro 277×56**, closing 277×56,
float-call 301×59). Mobile menu opens at 390 (verified True + screenshot).

## Screenshots viewed with my own eyes
Desktop full in 14 true PIL slices, 11,779px tall; 390 top, 320 top, 390 menu: hero (H1 wraps cleanly
to 5 lines, accent on "in Fort Myers, FL", phone tel-linked in lede para 1), hero Call button + "Answered
24/7." note, intro paragraph 2 + intro Call button (mint pill, clean after the intro), shut-off table
(all 4 rows), first-hour steps 01–10, what-not-to-do bullets (all 7), photos-and-notes bullets (all 7),
by-situation table (all 9 rows, "More on it" column plain text), after-storm paragraphs, 24-to-48-hour
paragraphs, FAQ 10 all open ("Frequently Asked Questions", H3 in the distinct color), closing CTA
(paragraph only, centered, + Call button — NO "Call-to-Action" heading, per the owner's new order),
footer 4 cols (address once), bottom copyright line. **Defects after fix: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour,
same as every other page.)

## Real defect found and fixed in-round — step number "010"
The first screenshot pass showed step 10 rendering as **"010"**: the shared stylesheet numbered steps
with `content: "0" counter(step)`, which is correct for steps 1–9 but wrong for step 10. This is the
first page with 10 steps, so the bug never showed before. Fixed in `src/styles/global.css`:
`content: counter(step, decimal-leading-zero)` — renders 01–09 identically and 10 correctly. Rebuilt,
re-verified (this verifier + commercial + floors + cabinets + water-heater-leak + slab-leak all exit 0),
re-shot, and re-viewed slice 05 with my own eyes: step 10 now reads "10". The fix is shared, so it
also protects every future page with 10+ steps.

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 12 "See X" /
   "see ..." mentions were left PLAIN TEXT per the standing rule: "the claim side is covered in insurance
   and water damage claims" (/insurance/), and the "More on it" table column — "Burst pipe"
   (/burst-pipe/), "Water heater leaks" (/water-heater-leak/), "Appliance leaks" (/appliance-leak/),
   "AC leaks" (/ac-leak/), "Ceiling leaks" (/ceiling-leak/), "Slab leaks" (/slab-leak/), "Condo leaks"
   (/condo-leak/), "Flood cleanup" (/flood-cleanup/), "Sewage cleanup" (/sewage-cleanup/) — plus "as
   described in water removal" (/water-removal/) and "structural drying" (/drying/). Verifier gate
   enforces it: the only internal href inside `<main>` is `/` (breadcrumb Home). Same pending owner
   decision as the twelve earlier link-free pages — the link-free pages are now **THIRTEEN, 123 mentions
   total**.
2. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as commercial/cabinets/floors/appliance-leak). Hero still carries the Call button
   + "Answered 24/7." note + badge.
3. **NO "At a glance" table** — none in the paste, none invented.
4. **"Intro" label NOT rendered** — the paste labels the opening section with the single word "Intro".
   Treated as a paste-structure marker, NOT visible copy (same as the numbered paste labels): it does
   NOT appear as a heading or label anywhere on the page, and the word-diff excludes that one label
   word (documented in the verifier). FLAG: if he wants "Intro" visible, say so and it gets added.
5. **"Call-to-Action" heading NOT rendered** — per the owner's order 2026-11-30 ~03:13 PKT ("esi intro
   ctr final ct esi cheezye jo hisa na ho nikal do simple"): paste-structure labels are NOT content.
   The closing CTA is JUST the paragraph inside the closing band with the Call button — NO
   "Call-to-Action" heading above it. The words "Call-to-Action" are excluded from the word-diff
   (documented in the verifier), and there is NO closing H2 on this page (H2 count is 8, not 9).
   A separate retrofit coordinator is removing the same heading from the earlier built pages.
6. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /first-hour-checklist/: the hero already has one
   (H1 + lede para 1), and the INTRO section (lede para 2) carries a second `btn-call`
   ("Call 239-356-3708", `tel:+12393563708`, same hero markup, class `intro-cta`) right after the
   intro paragraph, before the first content H2. No paste words changed — the button text repeats
   paste words only, so the word-diff still passes 0/0. Verified by gate in
   `qa/verify-first-hour-checklist.py` (intro block contains the btn-call before the first H2) +
   probe tap target 277×56 + viewed screenshot (slice02: mint pill button clean after the intro
   paragraph).

## Verifier note — breadcrumb "Home" IS a paste word here
The paste body DOES contain standalone "home" (3x by the verifier's tokenizer: "a Fort Myers Home",
"a wet home", "a home or its contents"), so the breadcrumb's "Home" nav label needs NO exclusion
from the word-diff input — like floors/cabinets/commercial, unlike page 14. Documented in
`qa/verify-first-hour-checklist.py` and in the page source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `first-hour-checklist-hero.jpg` (hero,
  880×660), `first-hour-checklist-shutoff.jpg` ("Where Is the Water Shut-Off Valve in a Fort Myers
  Home? Start at the Garage Wall" section, 1120×640), `first-hour-checklist-checklist.jpg` ("The
  First-Hour Checklist, in Order" section, 1120×640). Hero renders the marked empty state; section
  figures render only when the file exists. No image sourced or installed by this build. Geo-tag: none
  on this page.

## Files
- `src/pages/first-hour-checklist.astro`, `src/data/first-hour-checklist-schema.json`,
  `qa/verify-first-hour-checklist.py`, `qa/FINDINGS-first-hour-checklist.md`,
  `src/styles/global.css` (1-line step-number fix) — committed locally. Evidence:
  `qa/shots/first-hour-checklist/` (fh-1440-full.png + 14 slices, fh-1440-top, fh-390-top, fh-320-top,
  fh-390-menu, probe.json). Probe script `qa/probe-first-hour-checklist.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-19 entry must be folded in after the
  integrator lands (same as the page-8/9/10/11/12/13/14/15/16/17/18 entries). The paste file stays
  untracked (parent batches paste files later). No other coordinator's files touched.

## Gates table — 19 pages now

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
| /cabinets/ | 59 | 154 | 1 | 10==10 | 0/0 | 2 | 1 | 0 | exit 0 |
| /commercial/ | 60 | 152 | 1 | 10==10 | 0/0 | 2 | 2 | 0 | exit 0 |
| **/first-hour-checklist/** | **60** | **155** | **1** | **10==10** | **0/0** | **2** | **1** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| first-hour-checklist-checklist.jpg | 640x360 | jg45cIRuBHM @ t=30 | A blue dehumidifier on a tile office floor with a desk chair beside it | INSTALL as-is |
| first-hour-checklist-hero.jpg | 480x360 | 4fD6fy2PNM0 @ t=8 | A hand turning a blue washer supply valve on a green wall with a second blue valve beside it | INSTALL as-is |
| first-hour-checklist-shutoff.jpg | 640x360 | 7-cCcYviJqQ @ f014 (t≈65) | Two hands working on the brass drain valve at the bottom of a water heater tank with blue PEX pipe beside it | INSTALL as-is |

## Images (full-res batch 3) — hero installed, 2026-11-30 <!-- images-fullres-batch3 -->

`first-hour-checklist-hero.jpg` replaced 480x360 with a 940x705 full-res
frame (4fD6fy2PNM0 @ 8s exact, 1080p, cloud-browser batch 3). Hand turning
a blue washer supply valve on a green wall with a second blue valve beside
it; exact match. Crop (180,0,1120,705): the mouse cursor (x~1210) and the
tiny channel watermark (bottom-right) are excluded by the right edge. Alt
unchanged. `width`/`height` on the img tag set from the real size. Crop
viewed at 100%. Verifier exit 0. Full batch-3 report:
`qa/FINDINGS-fullres-batch3.md`.

## Images (full-res batch 9) — both slots held, 2026-11-30 <!-- images-fullres-batch9 -->

`first-hour-checklist-checklist.jpg` HELD: new cloud-browser frame
jg45cIRuBHM @ 30s exact (1080p) is visibly motion-blurred — the blue
dehumidifier (the subject) is smeared diagonally and the whole frame is
soft (shaky walkthrough). The installed 640x360 file is a different,
static moment of the same dehumidifier in the same office — sharp, the
Dri-Eaz label legible. Display-size side-by-side
(`qa/images/stage-batch9/first-hour-checklist-checklist-side-by-side.jpg`)
proves the installed file is better. No re-capture needed (the installed
photo is the good sharp view). `first-hour-checklist-shutoff.jpg` HELD:
new frame 7-cCcYviJqQ @ 70s (1080p) shows two hands COVERING the brass
drain-valve cap — the valve itself is not visible. The installed 640x360
file shows two hands working on the brass valve AND the brass valve
clearly visible (gold, centre) with the blue PEX pipe right. Display-size
side-by-side
(`qa/images/stage-batch9/first-hour-checklist-shutoff-side-by-side.jpg`)
proves it. No re-capture needed. Verifier exit 0. Full batch-9 report:
`qa/FINDINGS-fullres-batch9.md`.
