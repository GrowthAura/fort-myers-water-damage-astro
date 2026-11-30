# FINDINGS — /commercial/ (page 18) — 2026-11-30 ~03:09 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/commercial.astro`, `src/data/commercial-schema.json`,
`qa/verify-commercial.py`, `qa/FINDINGS-commercial.md`. Build is 18 pages.

## Source
`paste-commercial-2026-11-30.md`, read fully (header notes first). Title "Commercial Water Damage
Restoration in Fort Myers, FL | 24/7" (**60** chars), meta 152, H1 "Commercial Water Damage
Restoration in Fort Myers, FL: Dry the Building, Protect the Business", canonical /commercial/,
breadcrumb visible (current plain, not a link).

## Content
- TWO lede paragraphs (para 1 = hero lede, para 2 = intro section) + 11 content H2s + FAQ H2
  = **12 H2s** (11 content + FAQ, no closing heading); H3 **18** (10 FAQ + 8 chrome); tables **2** (responsibility 3×5,
  building-type 3×6); numbered lists **2** (first-hour 6 steps, after-arrival 8 steps — counted
  from the paste); bullet lists **2** (leaks-hide 5, records 8).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/commercial-schema.json`, no hand transcription, per the page-11 lesson). WebPage
  **HAS "name" but NO "description"** — no description added. Service **NO "description"**
  (has url), **NO mainEntityOfPage** — nothing added. FAQPage keeps `isPartOf` #webpage.
  areaServed exactly 7 cities incl. Fort Myers Beach, no duplicates. No address node, no
  byline, no geo-tags.
- Byline (date line, no name this time) + page-tags header stripped: verified — neither
  string occurs in the saved file, the built page, or the schema (verifier gates).
- FAQ heading is "Frequently Asked Questions" as pasted (not "Common Questions About ...").

## Verifier — `qa/verify-commercial.py` exit 0, ALL PASS
(78 PASS; re-run exit 0 after commit; sibling verifiers cabinets + floors + appliance-leak
also re-run exit 0): page words 2222 vs paste 2194; word-diff SET 0/0, MULTISET removed 0
(inserted = repeats of paste words only: breadcrumb "Home" ×1, eyebrow, badge, buttons);
0 em/en dashes; FAQ 10 visible == 10 schema, text == schema 10/10, no `<details>`, no links
in FAQ answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).
Own catches fixed in-round (both verifier-side, not page defects): (1) the plain-text
"See X" check compared against un-lowercased stripped text, so sentence-initial "The steps..."
and capitalised "See AC leaks" / "See ceiling leaks" / "See flood cleanup" failed — fixed by
lowercasing the stripped text and the check strings; (2) the first exit-code read came from
`tail`, not python (pipe masks it) — re-ran with the exit captured directly.

## Playwright probe — ALL PASS (own server :8909 serving dist/, killed after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the two tables measure
375px inside their `.table-wrap` swipe containers — page scrollW stays 320, same pattern
as cabinets/floors/water-heater-leak, not a defect. Real tap targets ≥44px (header Call
186×48, hero 277×56, **intro 277×56**, closing 277×56, float-call 301×59). Mobile menu opens
at 390 (verified True + screenshot).

## Screenshots viewed with my own eyes
Desktop full in 16 true PIL slices, 14,196px tall; 390 top, 320 top, 390 menu: hero (H1 wraps
cleanly to 6 lines, accent on "in Fort Myers, FL", phone tel-linked in lede para 1), hero Call
button + "Answered 24/7." note, intro paragraph 2 + intro Call button (mint pill, clean after
the intro), responsibility table (all 5 rows), building-type table (all 6 rows), first-hour
steps 01–06, leaks-hide bullets (all 5), arrival steps 01–08, working-around paragraph,
records bullets (all 8), business-interruption paragraphs, restaurants paragraph, storm-water
paragraph, prevention paragraph, FAQ 10 all open ("Frequently Asked Questions", H3 in the
distinct color), closing CTA (verbatim CTA paragraph + Call button, no heading), footer 4 cols
(address once), bottom copyright line. **Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element
behaviour, same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 10
   "See X" / "see ..." mentions were left PLAIN TEXT per the standing rule: "the steps in the
   burst pipe guide" (/burst-pipe/), "the first-hour checklist" (/first-hour-checklist/),
   "See AC leaks" (/ac-leak/), "See ceiling leaks" (/ceiling-leak/), "as described in water
   removal" (/water-removal/), "the same method used in structural drying" (/drying/), "see
   insurance and water damage claims" (/insurance/), "See flood cleanup" (/flood-cleanup/),
   "sewage cleanup" (/sewage-cleanup/), "much as you would a vacant home" (/vacant-home/).
   Verifier gate enforces it: the only internal href inside `<main>` is `/` (breadcrumb Home).
   Same pending owner decision as the eleven earlier link-free pages — the link-free pages
   are now **TWELVE, 111 mentions total**.
2. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip
   section was invented (same as cabinets/floors/appliance-leak). Hero still carries the Call
   button + "Answered 24/7." note + badge.
3. **NO "At a glance" table** — none in the paste, none invented.
4. **NO "Call-to-Action" heading** — the heading line in the paste is a structure label, not
   visible copy; removed per the owner's 2026-11-30 order (paste-structure labels are never
   rendered, keep it simple). The closing band holds only the verbatim CTA paragraph (phone
   inside) + Call button. There is NO separate "Call 239-356-3708 · Answered 24/7..."
   closing line on this page — none added.
5. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro
   kye baad call button lazmi"):** built in from the start on /commercial/: the hero already has
   one (H1 + lede para 1), and the INTRO section (lede para 2) carries a second `btn-call`
   ("Call 239-356-3708", `tel:+12393563708`, same hero markup, class `intro-cta`) right after
   the intro paragraph, before the first content H2. No paste words changed — the button text
   repeats paste words only, so the word-diff still passes 0/0. Verified by gate in
   `qa/verify-commercial.py` (intro block contains the btn-call before the first H2) + probe tap
   target 277×56 + viewed screenshot (slice02: mint pill button clean after the intro
   paragraph).

## Verifier note — breadcrumb "Home" IS a paste word here
The paste body DOES contain standalone "home" ("a home job", "a vacant home"), so the
breadcrumb's "Home" nav label needs NO exclusion from the word-diff input — like
floors/cabinets, unlike page 14. Checked programmatically on the content tokens with the
verifier's own tokenizer (count 3; the parent's count of 4 used a different tokenization
that also counts "home" inside "homeowners" — either way it is present). Documented in
`qa/verify-commercial.py` and in the page source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `commercial-hero.jpg` (hero,
  880×660), `commercial-buildings.jpg` ("The Building Type Changes the Plan" section,
  1120×640), `commercial-arrival.jpg` ("What Happens After We Arrive" section, 1120×640).
  Hero renders the marked empty state; section figures render only when the file exists. No
  image sourced or installed by this build. Geo-tag: none on this page.

## Files
- `src/pages/commercial.astro`, `src/data/commercial-schema.json`, `qa/verify-commercial.py`,
  `qa/FINDINGS-commercial.md` — committed locally. Evidence: `qa/shots/commercial/`
  (co-1440-full.png + 16 slices, co-1440-top, co-390-top, co-320-top, co-390-menu,
  probe.json). Probe script `qa/probe-commercial.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image
  integrator (in-flight); editing it now risked clobbering their changes, so the page-18
  entry must be folded in after the integrator lands (same as the page-8/9/10/11/12/13/14/
  15/16/17 entries). The paste file stays untracked (parent batches paste files later). No other
  coordinator's files touched.

## Gates table — 18 pages now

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
| **/commercial/** | **60** | **152** | **1** | **10==10** | **0/0** | **2** | **2** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| commercial-arrival.jpg | 638x360 | CtNsrCV_R3k @ t=28 | A crew member cutting drywall in an office hallway with plastic containment and a grey air mover in the foreground | INSTALL as-is |
| commercial-buildings.jpg | 638x360 | CtNsrCV_R3k @ t=5 (corrected from t=15, a caption bar and building icons mid frame) | An office room with a plastic containment barrier taped over a doorway, a dark wet floor and debris at the left | INSTALL as-is |
| commercial-hero.jpg | 354x266 | CtNsrCV_R3k @ t=10 | An office with plastic containment taped over a doorway and a person at the right | INSTALL as-is |

## Images (full-res batch 1) — hero installed (banner cropped out), 2026-11-30 <!-- images-fullres-batch1 -->

`commercial-hero.jpg` replaced 354x266 with a 747x560 full-res frame
(CtNsrCV_R3k @ 0:11, 2160p 4K, cloud-browser batch 1). The burned-in banner
"Water damage also affected eight offices" (top row y=638) is present at 0:06,
0:11 AND 0:16 — no banner-free frame in this scene — so the crop
(16,68,763,628) sits above the banner and keeps the taped doorway + sheeting +
gesturing hand; the person at the right is out of frame, so the alt is
corrected to "An office with plastic containment taped over a doorway".
`width`/`height` on the img tag set from the real size. Crop viewed at 100%:
no banner pixels. Verifier exit 0. Full batch-1 report:
`qa/FINDINGS-fullres-batch1.md`.

## Images (full-res batch 6) — arrival + buildings figures installed, 2026-11-30 <!-- images-fullres-batch6 -->

`commercial-arrival.jpg` replaced 638x360 with a 1453x820 full-res frame
(CtNsrCV_R3k @ 28s exact, 2160p 4K, cloud-browser batch 6). Crew member
pulling drywall in an office hallway, plastic containment at right,
grey/black air mover in the foreground bottom; sharp, well-lit (GoPro
wide-angle, slight hand motion); no banner/watermark visible in the crop.
`commercial-buildings.jpg` replaced 638x360 with a 1453x820 full-res
frame (CtNsrCV_R3k @ 5s exact, 4K). Office room with plastic containment
taped over a doorway at left, dark carpet floor, debris at the
bottom-left corner; much sharper than the installed file. The FIRST
capture (shot 035041) carried the YouTube progress-bar line + play pill
at the bottom-right — the 035050 retake is clean (grey-row scan finds no
progress bar), and it is the shot installed. The burned-in banners at ~2s
and ~6-16s were avoided by using exact 5s. Display-size side-by-side for
the buildings figure proves it
(`qa/images/stage-batch6/commercial-buildings-side-by-side.jpg`). Both
staged crops viewed at 100% before install. Alts unchanged.
`width`/`height` on both img tags set from the real sizes. Verifier exit
0. Full batch-6 report: `qa/FINDINGS-fullres-batch6.md`.
