# FINDINGS — /insurance/ (page 21) — 2026-11-30 ~03:26 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/insurance.astro`, `src/data/insurance-schema.json`,
`qa/verify-insurance.py`, `qa/FINDINGS-insurance.md`.
Build is 21 pages.

## Source
`paste-insurance-2026-11-30.md`, read fully (header notes first). Title "Water Damage Insurance Claim
in Fort Myers, FL | 24/7 Help" (**58** chars), meta 147, H1 "Water Damage Insurance Claim in Fort Myers,
FL: What's Covered and What to Do", canonical /insurance/, breadcrumb visible (current plain, not a link).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly after it — same as
  pages 1–6 and page 20 /cost/; NO separate intro section, NO second intro-cta button) + 7 content H2s +
  FAQ H2 = **8 H2s** (NO closing H2 — see the "Call-to-Action" label note below); H3 **18** (10 FAQ +
  8 chrome); tables **2** (coverage 3×6, adjuster 3×7); numbered lists **2** (The Clock 7 steps, If the
  Claim Is Denied 5 steps — counted from the paste); bullet lists **1** (Mitigation 3 bullets).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/insurance-schema.json`, no hand transcription, per the page-11 lesson). WebPage **HAS "name"
  but NO "description"** — no description added. Service **NO "description"** (has url), **NO
  mainEntityOfPage** — nothing added; serviceType kept exactly as pasted: "Water damage insurance claim
  support and restoration documentation". FAQPage keeps `isPartOf` #webpage. areaServed exactly 7 cities
  incl. Fort Myers Beach, no duplicates. No address node, no byline, no geo-tags.
- Byline (date line, no name this time) + page-tags header stripped: verified — neither string occurs in
  the saved file, the built page, or the schema (verifier gates).
- KEYWORD PLAN (Primary / Secondary / Tertiary) at the top of the paste is SEO METADATA ONLY — NOT
  rendered, NOT in schema, words EXCLUDED from the word-diff (documented in the verifier, same as the
  "Keyword Plan (1-1-1)" table on page 15 /appliance-leak/). The labels "Primary keyword" /
  "Secondary keyword" / "Tertiary keyword" occur nowhere in the built page (verifier gate).
- FAQ heading is the single word **"FAQ"** as pasted (NOT "Frequently Asked Questions") — render as pasted.
- This paste HAS a "## H1:" section heading (unlike page 19) — the H1 words come from it, so no
  table-derived H1 addition was needed in the verifier.

## Verifier — `qa/verify-insurance.py` exit 0, ALL PASS
(74 PASS; re-run exit 0 after build; sibling verifiers commercial + floors + cabinets +
water-heater-leak + slab-leak + first-hour-checklist also re-run exit 0): page words 1618 vs paste 1592;
word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste words only: breadcrumb "Home" ×1,
eyebrow, badge, buttons, "Call 239-356-3708" ×3); 0 em/en dashes; FAQ 10 visible == 10 schema, text ==
schema 10/10, no `<details>`, no links in FAQ answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper /
9.11:1 white; H3 6.85:1 / 7.47:1). No own catches — first run passed clean.

## Playwright probe — ALL PASS (own server :8910 serving dist/, killed after)
scrollW == viewport at 1440/390/320, wide [] at 1440; at 390 the two tables measure 421/402px
inside their `.table-wrap` swipe containers — page scrollW stays 390/320, same pattern as
commercial/cabinets/first-hour-checklist, not a defect. Real tap targets ≥44px (header Call 186×48,
hero 277×56, closing 277×56, float-call 301×59). Mobile menu opens at 390 (verified True + screenshot).

## Screenshots viewed with my own eyes
Desktop full in 13 true PIL slices, 11,065px tall; 390 top, 320 top, 390 menu: hero (H1 wraps cleanly
to 5 lines, accent on "in Fort Myers, FL", phone tel-linked in lede, hero Call button + "Answered
24/7." note), coverage table (all 6 rows), The Clock steps 01–07 (decimal-leading-zero numbering
correct — the shared fix from page 19), Mitigation bullets (all 3), adjuster table (all 7 rows),
crew-ends paragraph, denied-claim steps 01–05, matching-rule paragraph, condos paragraph, FAQ 10 all
open ("FAQ" heading, H3 in the distinct color), closing CTA (paragraph only, centered, + Call button —
NO "Call-to-Action" heading, per the owner's order), footer 4 cols (address once), bottom copyright
line. **Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour,
same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 7 "see ..." /
   "the ... page" mentions were left PLAIN TEXT per the standing rule: "the first-hour checklist covers
   the order" (/first-hour-checklist/), "water removal" (/water-removal/), "structural drying"
   (/drying/), "covered on the estimate page" (/cost/), "the floors page" (/floors/), "a condo leak"
   (/condo-leak/), "a vacant home loss" (/vacant-home/). Verifier gate enforces it: the only internal
   href inside `<main>` is `/` (breadcrumb Home). Same pending owner decision as the fourteen earlier
   link-free pages — the link-free pages are now **FIFTEEN, 135 mentions total**. (The coverage table
   also names flood cleanup, slab leak, ceiling leak, cast iron drain, AC drain line and sewage backup
   in passing — all plain text too, covered by the same 0-links gate.)
2. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as commercial/cabinets/floors/appliance-leak/cost). Hero still carries the Call
   button + "Answered 24/7." note + badge.
3. **NO "At a glance" table** — none in the paste, none invented.
4. **"Call-to-Action" heading NOT rendered** — per the owner's order 2026-11-30 ~03:13 PKT ("esi intro
   ctr final ct esi cheezye jo hisa na ho nikal do simple"): paste-structure labels are NOT content.
   The closing CTA is JUST the paragraph inside the closing band with the Call button — NO
   "Call-to-Action" heading above it, and NO separate "Call 239-356-3708 · Answered 24/7..." closing
   line. The words "Call-to-Action" are excluded from the word-diff (documented in the verifier), and
   there is NO closing H2 on this page (H2 count is 8, not 9).
5. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /insurance/: the intro is ONE paragraph and lives
   in the HERO as the lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6 and page 20 /cost/. NO separate intro
   section and NO second intro-cta button (verifier gates both: hero block has the btn-call after the
   lede; "intro-cta" occurs nowhere).

## Verifier note — breadcrumb "Home" IS a paste word here
The paste body DOES contain standalone "home" (2x by the verifier's tokenizer: "a system in the home",
"a vacant home loss"), so the breadcrumb's "Home" nav label needs NO exclusion from the word-diff
input — like floors/cabinets/commercial/first-hour-checklist, unlike pages 14 and 20. Documented in
`qa/verify-insurance.py` and in the page source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `insurance-hero.jpg` (hero, 880×660),
  `insurance-coverage.jpg` ("Does Homeowners Insurance Cover Water Damage in Fort Myers?..." section,
  1120×640), `insurance-adjuster.jpg` ("What to Hand the Adjuster" section, 1120×640). Hero renders the
  marked empty state; section figures render only when the file exists. No image sourced or installed by
  this build. Alt texts written with NO em dashes (per the page-19 lesson — alts land in dist once
  images install). Geo-tag: none on this page.

## Files
- `src/pages/insurance.astro`, `src/data/insurance-schema.json`, `qa/verify-insurance.py`,
  `qa/FINDINGS-insurance.md` — committed locally. Evidence: `qa/shots/insurance/` (ins-1440-full.png +
  13 slices, ins-1440-top, ins-390-top, ins-320-top, ins-390-menu, probe.json). Probe script
  `qa/probe-insurance.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-21 entry (plus pages 8–20 + Call-button
  rule) still needs folding in after the integrator lands. The paste file stays untracked (parent
  batches paste files later). No other coordinator's files touched.

## Gates table — 21 pages now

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
| /first-hour-checklist/ | 60 | 155 | 1 | 10==10 | 0/0 | 2 | 1 | 0 | exit 0 |
| /cost/ | 58 | 151 | 1 | 10==10 | 0/0 | 2 | 1 | 0 | (building) |
| **/insurance/** | **58** | **147** | **1** | **10==10** | **0/0** | **2** | **2** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| insurance-adjuster.jpg | 640x331 | uSr-cdld2Sc @ f011 (t≈100) | A hand holding an analog moisture meter against a wall, the meter held horizontal | INSTALL as-is |
| insurance-coverage.jpg | 640x360 | A5ADFInxg4s @ t=115 (corrected from t=30, a blurry out of focus wet ceiling) | The inside of an opened ceiling with a black pipe, white PVC pipe and standing brown water below | INSTALL as-is |
| insurance-hero.jpg | 441x331 | uSr-cdld2Sc @ t=90 | A hand holding a black analog moisture meter against a wall with a needle gauge visible | INSTALL as-is |

## Images (full-res batch 2) — hero installed, 2026-11-30 <!-- images-fullres-batch2 -->

`insurance-hero.jpg` replaced 441x331 with a 933x700 full-res frame
(uSr-cdld2Sc @ 0:90, 1080p, cloud-browser batch 2). Hand holding a black
analog Tramex moisture meter against a wall, needle gauge clearly visible;
sharp, well-lit, clean — no watermark, no cursor, no banner. Crop
(100,0,1033,700); the meter's dark pixels sit x567-953, the dark block
x>1219 + cursor x1219-1226 (shot B) are excluded by the right edge.
Disclosure: "TRAMEX Moisture Encounter Plus" is legible on the meter — a
real equipment label, same class as the DRI-EAZ branding caveat on
burst-pipe-drying. Alt unchanged. The same file is also the figure in the
"What to Hand the Adjuster" section (by design); it renders sharp in both
places. `width`/`height` on the img tag set from the real size. Crop viewed
at 100%. Verifier exit 0. Full batch-2 report:
`qa/FINDINGS-fullres-batch2.md`.

## Images (full-res batch 6) — adjuster figure installed (watermark removed), 2026-11-30 <!-- images-fullres-batch6 -->

`insurance-adjuster.jpg` replaced 640x331 with a 1372x710 full-res frame
(uSr-cdld2Sc @ 103s, 1080p, cloud-browser batch 6). Hand holding a TRAMEX
Moisture Encounter Plus analog meter horizontal against a wall; the gauge
dial, needle and brand are crisp and legible in the new crop (illegible in
the installed file). The channel watermark box at the bottom-right is
excluded by the crop (0,0,1372,710); the installed file carried the same
bottom-right sliver. Display-size side-by-side proves it
(`qa/images/stage-batch6/insurance-adjuster-side-by-side.jpg`). TRAMEX
brand legible — equipment label, disclosed. Alt unchanged.
`width`/`height` on the img tag set from the real size. Verifier exit 0.
Full batch-6 report: `qa/FINDINGS-fullres-batch6.md`.

## Images (full-res batch 9) — coverage held, 2026-11-30 <!-- images-fullres-batch9 -->

`insurance-coverage.jpg` HELD: new cloud-browser frame A5ADFInxg4s @ 121s
(2160p 4K) is a sharp white-PVC joint close-up, but it does NOT show the
alt's other two claims — the black pipe is not identifiable (the bottom is
a dark void) and the standing water reads as darkness, not brown water.
The installed 640x360 file shows the black pipe (top-left, with coupling)
AND the standing brown water (large reflective brown surface) clearly.
Display-size side-by-side
(`qa/images/stage-batch9/insurance-coverage-side-by-side.jpg`) proves the
installed file matches the alt better. Sharper but worse-matching is not
genuinely better. Installed file stays; no re-capture needed. Verifier
exit 0. Full batch-9 report: `qa/FINDINGS-fullres-batch9.md`.
