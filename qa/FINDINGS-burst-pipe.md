# FINDINGS — /burst-pipe/ (page 10, Astro rebuild, LOCAL ONLY)

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed.**
Commit: (see git log — `Fort Myers Astro rebuild: /burst-pipe/ (page 10, local only)`),
author Noorullahmian <noorullahchhachher3@gmail.com>. Shared preview :8901 serves
/burst-pipe/ at 200 with the correct title.

## Source
- `paste-burst-pipe-2026-11-30.md`, read fully (header notes first). Title "Burst Pipe
  Water Damage in Fort Myers, FL | 24/7 Cleanup" (**56** chars — the paste table gives no
  char count for this page; measured), meta 141 chars as given, H1 "Burst Pipe Water
  Damage in Fort Myers, FL", canonical /burst-pipe/, breadcrumb Home > Burst Pipe Water
  Damage in Fort Myers, FL (rendered visibly, current item plain, not a link).
- Byline + page-tags header stripped from the saved file per the standing rule; neither
  string occurs in the saved file, the built page, or the schema (verifier gates).

## Content (counted from the paste, not from the brief)
- Intro: lede + trust line (exactly 2 items) + "When a pipe bursts..." paragraph +
  "At a glance" facts table (2-col × 7 rows, label rendered as a bold paragraph, NOT a
  heading — same as vacant-home) + 4 intro bullets.
- 11 content H2s + FAQ H2 + closing H2 = **13 H2s**; H3 **18** (10 FAQ + 8 chrome).
- Tables **4**: at-a-glance 2-col × 7, pipe types 4-col × 6, supply-vs-drain 3-col × 4,
  who-does-what 2-col × 5.
- Numbered lists **2**: do-this-now 9, cleanup 6. (Counted from the paste; the brief
  listed the same counts and they checked out.)
- FAQ H2 "Common Questions About Burst Pipe Water Damage", **10 Q&As**, always open,
  no links inside answers.

## Schema (verbatim from paste — the paste is the authority where it differs)
- @graph WebPage / BreadcrumbList / Service / FAQPage. Schema JSON was extracted
  programmatically from the paste file (no hand transcription) and matches the paste
  @graph exactly (verifier gate `schema == paste @graph verbatim`).
- WebPage **HAS "name" but NO "description"** — no description added (differs from
  vacant-home, whose WebPage has neither).
- Service **NO "description"** (has url), **NO mainEntityOfPage** — nothing added.
- FAQPage keeps `isPartOf` #webpage. areaServed exactly 7 cities incl. Fort Myers
  Beach, no duplicates. No address node, no byline, no geo-tags.

## Verifier — `qa/verify-burst-pipe.py` exit 0, ALL PASS first run
- Page words 2222 vs paste 2191; word-diff SET 0/0, MULTISET removed 0 (inserted =
  repeats of paste words only: eyebrow, breadcrumb, badge, buttons, trust sub-line
  "Readings logged daily" — words from the paste body "with readings logged daily").
- 0 em/en dashes; no byline words; H1=1, H2=13, H3=18; title 56, meta 141.
- FAQ 10 visible == 10 schema, text == schema 10/10, no `<details>`, no links in
  FAQ answers.
- Contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).
- Footer address exactly once (3560 Work Dr, Fort Myers, FL 33916, USA); no address
  in schema.

## Playwright probe — `qa/probe-burst-pipe.py` (own server :8904 serving dist/, killed after)
- 1440: scrollW == viewport, wide [], H1 581×202, title correct.
- 390: scrollW == 390; the pipe-types table measures 479px but sits inside
  `.table-wrap` (overflow-x:auto) — page scrollW stays 390, table swipes inside its
  wrapper, same pattern as ceiling-leak/condo-leak/cast-iron-pipe/vacant-home, not a
  defect.
- 320: scrollW == 320; table widths [272, 479, 381, 270] all inside wrappers.
- Tap targets ≥44px: header Call 186×48, hero 277×56, closing 277×56, float-call
  301×59. Mobile menu opens at 390 (verified True + screenshot).

## Screenshots viewed with my own eyes
- Desktop full in 17 true PIL chunks (15,294px tall), 390 top, 320 top, 390 menu:
  hero (H1 wraps cleanly to 3 lines, accent on "in Fort Myers, FL"), trust strip 2
  items, intro paragraph, at-a-glance table (Help row phone linked), 4 intro bullets,
  steps 01–09, why-burst 8 bullets, pipe-types table (all 6 rows), signs 8 bullets,
  how-far bullets, supply-vs-drain table, who-does-what table, cleanup steps 01–06,
  clean-water paragraph, insurance bullets, prevent bullets, FAQ 10 all open,
  closing CTA (middle-dot call line intact), footer 4 cols (address once), bottom
  copyright line. **Defects: NONE.** (390/320px floating-pill overlap of body text
  while scrolling is the known fixed-element behaviour, same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]`
   annotations. All 11 "See X" / "see ..." mentions were left PLAIN TEXT per the
   standing rule (links only from annotations, never inferred): "See appliance leak
   water damage." (/appliance-leak/), "See water heater leak cleanup."
   (/water-heater-leak/), "See ceiling leak water damage." (/ceiling-leak/), "See
   water damaged kitchen cabinets." (/cabinets/), "See condo water damage."
   (/condo-leak/), "see cast iron pipe water damage" (/cast-iron-pipe/), "See
   emergency water removal." (/water-removal/), "See structural drying." (/drying/),
   "See water damage in vacant homes." (/vacant-home/), "water damage insurance in
   Florida" (/insurance/), "the first-hour water damage checklist"
   (/first-hour-checklist/). Verifier gate enforces it: the only internal href
   inside `<main>` is `/` (breadcrumb Home). Same pending owner decision as
   condo-leak / cast-iron-pipe / vacant-home — the link-free pages are now FOUR,
   38 mentions total.
2. **NO trust-strip invention.** The paste trust line has only 2 items, so the strip
   has exactly 2 ("Answered 24/7", "Moisture readings logged") with sub-lines built
   from paste words only ("Call 239-356-3708", "Readings logged daily").

## Images
- Slots defined, UNFILLED, for the separate image coordinator:
  `burst-pipe-hero.jpg` (hero, 880×660), `burst-pipe-pipes.jpg` (What Kind of Pipe
  section, 1120×640), `burst-pipe-drying.jpg` (How Burst Pipe Damage Is Cleaned Up
  and Dried section, 1120×640). Hero renders the marked empty state; section
  figures render only when the file exists. No image sourced or installed by this
  build. Geo-tag: none on this page.

## Files
- `src/pages/burst-pipe.astro`, `src/data/burst-pipe-schema.json`,
  `qa/verify-burst-pipe.py`, `qa/FINDINGS-burst-pipe.md` — committed (4 files only).
- Evidence: `qa/shots/burst-pipe/` (bp-1440-full.png + 17 slices, bp-1440-top,
  bp-390-top, bp-320-top, bp-390-menu, probe.json). Probe script
  `qa/probe-burst-pipe.py` left uncommitted (helper, same as other pages' evidence).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image
  integrator (in-flight); editing it now risked clobbering their changes, so the
  page-10 entry must be folded in after the integrator lands (same as the page-8
  and page-9 entries). The paste file stays untracked (parent batches paste files
  later). No other coordinator's files touched.

## Gates table — 10 pages now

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
| **/burst-pipe/** | **56** | **141** | **1** | **10==10** | **0/0** | **4** | **2** | **0** | **exit 0** |

## Call button after intro - retrofit 2026-11-30 (owner's standing rule)
- Owner's order 2026-11-30 ~02:54 PKT ("har intro kye baad call button lazmi"): a real Call button MUST follow every intro. Retrofit: a `btn-call` button ("Call 239-356-3708", tel:+12393563708, exact hero markup, no hero-note) added inside the INTRO section, immediately after the 4 intro bullets (the intro's last element, below the "At a glance" table) and before the first content H2. No paste words changed; the button text repeats paste words only, so the word-diff still passes (verifier exit 0, no verifier change needed).
- Verified: rebuild + qa/verify-burst-pipe.py exit 0; retrofit probe (qa/probe-cta.py) PASS - intro button 277x56 at 1440 (tap target >=44px), scrollW 1440/390/320. Screenshots viewed (desktop intro crop): button styled like the hero button, correct spacing below the bullets, no overflow.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| burst-pipe-drying.jpg | 640x360 | 7sjMewv3wJg @ t=20 | A man laying out black floor drying mats with a yellow hose in a kitchen | INSTALL as-is |
| burst-pipe-hero.jpg | 480x360 | OP30okjpCko @ f009 (t≈80) | A person bent over under a bathroom sink cabinet with water spraying out | INSTALL as-is |
| burst-pipe-pipes.jpg | 640x360 | A5ADFInxg4s @ t=120 | White PVC drain pipes with red PEX pipe behind them in an opened ceiling | INSTALL as-is |

## Images (full-res batch 2) — hero HELD, 2026-11-30 <!-- images-fullres-batch2 -->

`burst-pipe-hero.jpg` (480x360) HELD — the new cloud-browser frame
(OP30okjpCko @ 0:85, 1080p) is NOT genuinely better at display size.
Side-by-side at display size (495px wide, `qa/images/stage-batch2/
compare-burst.png`): the new @85s frame is the same dark/hazy/shaky scene
family as the installed @80s frame — a person bent over under a bathroom
sink cabinet, water spraying — with a looser framing (toilet visible at
left, door frame intruding at right). The installed 480x360 is the tighter
composition, and the hero displays at 495x371, so the installed file is
already ~native (1.03x) — there is NO display-size gain. The installed
file stays; no illustration (the slot already holds a real photo of the
right scene). A genuinely better hero needs a different video (this source
is blurry/shaky/dark throughout 80-85s). Verifier re-run exit 0. Full
batch-2 report: `qa/FINDINGS-fullres-batch2.md`.

## Images (full-res batch 7) — 2 installed, 2026-11-30 <!-- images-fullres-batch7 -->

`burst-pipe-drying.jpg` replaced 640x360 with an 1156x650 full-res frame
(7sjMewv3wJg @ 25s, 1080p, cloud-browser batch 7). Man kneeling laying out
floor drying mats in a kitchen, two blue air movers, DRI-EAZ bag behind him;
sharp. Alt CORRECTED to "A man laying out clear floor drying mats in a
kitchen with blue air movers" — the mats are clear/translucent, not black,
and no yellow hose is visible in this frame. The video carries a faint
full-width ghost watermark across the bottom ("Pla..." / "...ema..." /
"...dicul..." / "...ols", text top y~655): two tighter crops still caught
it; the final crop (0,0,1156,650) ends above it and is verified clean at
100%. Trade-off: the bottom mats' bottom edges are cut. DRI-EAZ branding on
the bag is in-scene equipment branding (already disclosed in round 2).
Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads), nearest
aHash dist 16.

`burst-pipe-pipes.jpg` replaced 640x360 with a 1470x827 full-res frame
(A5ADFInxg4s @ 121s, 2160p 4K, cloud-browser batch 7). White PVC drain pipes
in an opened ceiling with red PEX pipe behind/below them; excellent, sharp,
well-lit. The small DIY ELIE watermark is in the player black bar, outside
the crop (verified by viewing the full frame at 100%). Alt unchanged. Reuse
net: 0 exact md5, nearest aHash dist 17. `width`/`height` on both img tags
set from the real sizes. Verifier exit 0. Full batch-7 report:
`qa/FINDINGS-fullres-batch7.md`.

## Images (hunt round 1) — 2026-11-30
- burst-pipe-hero (480x360 stays) — HELD. New videos checked by the cloud browser, no frame captured: primary hCyPFPdnlF0 (1080p, 0-60s checked: all crawlspace/under-house footage, dark/blurry; at ~10s water streams in crawlspace dirt, but no person bent over under a bathroom sink cabinet with spraying water); alternate VVYvJrCDUd8 (2160p, 0-60s: studio talking-head holding a pipe, no spraying sink scene). Still needs a different video, or an illustration if no real frame is found in a further hunt.

## Images (illustration round 4) — 2026-11-30
- burst-pipe-hero (480x360 round-2 frame replaced) — **960x720 flat-3D ILLUSTRATION installed**. Honestly labelled as an illustration, NOT a photo. Hunt round 3's browser capture (browser-task:647999b5) found NO good real frame: primary Z-CtSZL88j0 (4K, all talking-head), alternate 2OhPo_5AEhs (wall-pipe repair, THIPRO.COM watermark), backup Short oy9pFpoo0Mk (vertical, burned-in text, no spraying person) — the third hunt round with no scene-exact landscape video. Per the owner's standing order, a 3D illustration was generated instead (person in overalls kneeling, bent over under an open bathroom sink cabinet, water spraying out from a cracked pipe, wrench in hand). Viewed at 100%: wrench hand natural (fingers wrapped around the handle), second hand natural, face not visible (head bowed, seen from behind/side), no text, no logos, no phone (the wrench carries a tiny illegible tool marking, in-scene equipment marking, same class as the earlier TRAMEX/ZEUS disclosures). Alt UNCHANGED — the illustration shows exactly what it claims. EXIF ImageDescription only, no GPS/XMP, no AI metadata (fresh PIL save). Probe FAILURES: none (overflow 0 at 1440/390/320; figure loads at 960x720, displays 493x369 @1440, exact 4:3; desktop + mobile screenshots viewed, hero legible in place). Full report: `qa/FINDINGS-illustration-round4.md`.
