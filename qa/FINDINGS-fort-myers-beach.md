# FINDINGS — /fort-myers-beach/ (page 25, FOURTH AREA PAGE) — 2026-11-30 ~03:44 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/fort-myers-beach.astro`, `src/data/fort-myers-beach-schema.json`,
`qa/verify-fort-myers-beach.py`, `qa/FINDINGS-fort-myers-beach.md`.
Build is 25 pages (28 routes built in dist/ including the sibling estero/bonita-springs/areas pages built in parallel).

## Source
`paste-fort-myers-beach-2026-11-30.md`, read fully (header notes first). Title "Water Damage Restoration
on Fort Myers Beach, FL | 24/7" (**55** chars), meta 119, H1 "Water Damage Restoration on Fort Myers Beach,
FL: Surge, Condos and Rentals", canonical /fort-myers-beach/, breadcrumb visible (3 levels — see below).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly after it — same as
  pages 1–6, 20, 21, 22, 23 and 24; NO separate intro section, NO second intro-cta button) + 7 content H2s +
  FAQ H2 = **8 H2s** (NO closing H2 — see the "Call-to-Action" label note below); H3 **16** (8 FAQ +
  8 chrome); tables **1** (who-handles-what 2×5); numbered lists **1** (re-entry order, 7 steps, renders
  01–07); bullet lists **3** (services 9, enclosures 3, rentals 4).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/fort-myers-beach-schema.json`, no hand transcription, per the page-11 lesson). WebPage **HAS
  "name" but NO "description"** — no description added. Service **NO "description"** (has url), **NO
  mainEntityOfPage** — nothing added; serviceType kept exactly as pasted: "Water damage
  restoration". FAQPage keeps `isPartOf` #webpage. **areaServed is a SINGLE OBJECT, not an array of
  7 cities:** City "Fort Myers Beach" with containedInPlace AdministrativeArea "Lee County, Florida" —
  kept exactly as pasted (same shape as Cape Coral, NOT "Place" like Lehigh Acres / North Fort Myers);
  the verifier gates on that, not "7 cities". **BreadcrumbList has THREE
  items:** Home (/) > Service Areas (/areas/) > Water Damage Restoration on Fort Myers Beach, FL
  (/fort-myers-beach/) — schema verbatim. No address node, no byline, no geo-tags.
- Date line (no name) STRIPPED per the standing byline rule — verified absent from the built page
  (verifier gate: no "nov 30, 2026" anywhere). There was NO page-tags header on this paste.
- KEYWORD PLAN (Primary / Secondary / Tertiary) at the top of the paste is SEO METADATA ONLY — NOT
  rendered, NOT in schema, words EXCLUDED from the word-diff (documented in the verifier, same as
  the keyword plan on pages 15, 21, 22, 23 and 24). The labels "Primary keyword" / "Secondary keyword" /
  "Tertiary keyword" occur nowhere in the built page (verifier gate), and the secondary/tertiary
  phrases do not occur as contiguous phrases either.
- FAQ heading is the single word **"FAQ"** as pasted (NOT "Frequently Asked Questions") — render as pasted.
- "ZIP Codes and Where the Town Ends" is a PARAGRAPH, not a table (like Lehigh Acres and North Fort
  Myers) — rendered as a paragraph, NOT turned into a table (verifier gate).

## Verifier — `qa/verify-fort-myers-beach.py` exit 0, ALL PASS
(77 PASS; sibling verifiers cape-coral + lehigh-acres + north-fort-myers + insurance + cost + commercial +
first-hour-checklist also re-run exit 0):
page words 1232 vs paste 1215; word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste
words only: "water/damage/restoration/on/fort/myers/beach" ×1 from the eyebrow + H1, "Call 239-356-3708"
×3, "Answered 24/7." ×2); 0 em/en dashes; FAQ 8 visible == 8 schema, text == schema 8/8, no `<details>`,
no links in FAQ answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).

## Own catches (verifier-side, fixed before delivery)
1. The first verifier run failed 1 gate: my "intro paragraph is the lede" check string used the literal
   ’ character, but the built HTML carries `island&rsquo;s` (entity). The page was correct throughout
   (word-diff 0/0); only the check string was wrong. Fixed the string to `island&rsquo;s`, re-ran exit 0.
2. **DIST RACE (the known verification-race lesson, 2026-11-30 ~02:57 PKT):** the re-run right after the
   fix hit `FileNotFoundError: dist/fort-myers-beach/index.html` — NOT a real defect: the estero and
   areas builders were running `astro build` concurrently (both seen in `ps`), and Astro wipes + regenerates
   dist/ at build start, so the file was momentarily absent. Waited ~90s for both builds to finish,
   re-ran: exit 0, FAILURES: none. Rule re-confirmed: a single missing dist file while a parallel
   coordinator is rebuilding means re-check after a minute, never report the page missing.

## Playwright probe — ALL PASS (own server :8912 serving dist/, killed after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the one table measures 270px
inside its `.table-wrap` — page scrollW stays 320, no swipe needed. Real tap targets ≥44px (header Call
186×48, hero 277×56, closing 277×56, float-call 301×59). Mobile menu opens at 390 (verified True +
screenshot).

## Screenshots viewed with my own eyes
Desktop full in 10 true PIL slices, 9,557px tall; 390 top, 320 top, 390 menu: hero (3-level breadcrumb
— Home link white, "Service Areas" plain muted, current plain wrapping to 2 lines; eyebrow; H1 wraps
cleanly, accent on "on Fort Myers Beach, FL", phone tel-linked in lede, hero Call button + "Answered
24/7." note, hero-photo empty state + badge), re-entry steps 01–07 (decimal-leading-zero numbering
correct), who-handles-what table (all 5 rows), services bullets (all 9), ZIP paragraph (33931, 33932
for PO boxes — NOT a table), enclosures bullets (all 3), 50%-rule paragraph, condos/rentals bullets
(all 4), FAQ 8 all open ("FAQ" heading, H3 in the distinct color), closing CTA (paragraph only,
centered, + Call button — NO "Call-to-Action" heading, per the owner's order), footer 4 cols
(address once), bottom copyright line. **Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour,
same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 11 mentions
   were left PLAIN TEXT per the standing rule — counted ONLY from THIS paste file (grep-verified before
   the build, per the Cape Coral builder's catch): the 10 service names in "Water Damage Services on
   Fort Myers Beach" (/flood-cleanup/, /sewage-cleanup/, /condo-leak/, /ac-leak/, /water-heater-leak/,
   /water-removal/, /drying/, /commercial/) plus "the insurance page" (/insurance/). Two of the ten
   name services with NO page on this site and stay plain like every other mention — "Roof and window
   leak damage on Fort Myers Beach" and "Vacation rental water damage on Fort Myers Beach" (no link
   invented, no page invented). Verifier gate enforces it: the only internal href inside `<main>` is
   `/` (breadcrumb Home). Same pending owner decision as the eighteen earlier link-free pages — the
   link-free pages are now **NINETEEN, 189 mentions total** (corrected base: 151 across 16 pages after
   the Cape Coral 17→16 correction, +14 Lehigh Acres +13 North Fort Myers +11 here).
2. **PENDING LINK — breadcrumb "Service Areas" is PLAIN TEXT, not a link.** The visible breadcrumb
   renders all three levels, but the /areas/ page is NOT built yet in this rebuild, so "Service Areas"
   stays plain until that page is built (a target with no page yet stays plain, per the standing rule).
   When /areas/ is built, connect it here. The schema breadcrumb stays verbatim (it is schema, not a
   visible link). (The shared footer chrome also links "All Service Areas" to /areas/ — same layout as
   every other page, not something this page introduced.)
3. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as commercial/cabinets/floors/appliance-leak/cost/insurance/cape-coral/
   lehigh-acres/north-fort-myers). Hero still carries the Call button + "Answered 24/7." note + badge.
4. **NO "At a glance" table** — none in the paste, none invented.
5. **"Call-to-Action" heading NOT rendered** — per the owner's order 2026-11-30 ~03:13 PKT ("esi intro
   ctr final ct esi cheezye jo hisa na ho nikal do simple"): paste-structure labels are NOT content.
   The closing CTA is JUST the paragraph inside the closing band with the Call button — NO
   "Call-to-Action" heading above it, and NO separate "Call 239-356-3708 · Answered 24/7..." closing
   line. The words "Call-to-Action" are excluded from the word-diff (documented in the verifier), and
   there is NO closing H2 on this page (H2 count is 8, not 9).
6. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /fort-myers-beach/: the intro is ONE paragraph and lives
   in the HERO as the lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6, 20, 21, 22, 23 and 24. NO separate intro section and
   NO second intro-cta button (verifier gates both: hero block has the btn-call after the lede;
   "intro-cta" occurs nowhere).

## Verifier note — breadcrumb "Service" is NOT a paste word here (NEW handling)
The paste body DOES contain standalone "home" (6x by the verifier's tokenizer) and "areas" (1x:
"ground-level areas"), but NO standalone "service" — only "Services" (2x, in the H2 "Water Damage
Services on Fort Myers Beach"). So the breadcrumb's "Service" nav label is site chrome, not paste copy,
and the breadcrumb paragraph is stripped from the word-diff input ONLY — the same documented pattern
as pages 14 and 20 (where "Home" was the missing word). The breadcrumb itself is still verified
visible with the current item plain. Documented in `qa/verify-fort-myers-beach.py` and in the page
source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `fort-myers-beach-hero.jpg` (hero, 880×660),
  `fort-myers-beach-reentry.jpg` ("Can You Go Back..." section, 1120×640),
  `fort-myers-beach-enclosures.jpg` ("Enclosures Under Elevated Homes" section, 1120×640). Hero renders
  the marked empty state; section figures render only when the file exists. No image sourced or
  installed by this build. Alt texts written with NO em dashes (per the page-19 lesson — alts land in
  dist once images install). Geo-tag: none on this page.

## Files
- `src/pages/fort-myers-beach.astro`, `src/data/fort-myers-beach-schema.json`, `qa/verify-fort-myers-beach.py`,
  `qa/FINDINGS-fort-myers-beach.md` — committed locally. Evidence: `qa/shots/fort-myers-beach/` (fmb-1440-full.png +
  10 slices, fmb-1440-top, fmb-390-top, fmb-320-top, fmb-390-menu, probe.json). Probe script
  `qa/probe-fort-myers-beach.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-25 entry (plus pages 8–24 + Call-button
  rule + labels rule) still needs folding in after the integrator lands. The paste file stays untracked
  (parent batches paste files later). No other coordinator's files touched (the estero, bonita-springs
  and areas builders committed in parallel while this page was built).

## Gates table — 25 pages now

| Page | Title | Meta | H1 | FAQ vis==schema | Word-diff SET | Tables | Lists | Body links | Verifier |
|---|---|---|---|---|---|---|---|---|---|
| / (home) | 58 | 150 | 1 | 8==8 | 0/0 | 3 | — | 26 | exit 0 |
| /water-removal/ | 57 | 150 | 1 | 11==11 | 0/0 | 3 | 5 steps | 18 | exit 0 |
| /drying/ | 57 | 139 | 1 | 10==10 | 0/0 | 3 | 2 | 11 | exit 0 |
| /sewage-cleanup/ | 56 | 135 | 1 | 14==14 | 0/0 | 2 | 3 | 6 | exit 0 |
| /ac-leak/ | 52 | 141 | 1 | 13==13 | 0/0 | 3 | 3 | 7 | exit 0 |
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
| /cost/ | 58 | 151 | 1 | 10==10 | 0/0 | 2 | 1 | 0 | exit 0 |
| /insurance/ | 58 | 147 | 1 | 10==10 | 0/0 | 2 | 2 | 0 | exit 0 |
| /cape-coral/ | 54 | 136 | 1 | 8==8 | 0/0 | 2 | 2 | 0 | exit 0 |
| /lehigh-acres/ | 56 | 135 | 1 | 8==8 | 0/0 | 1 | 2 | 0 | exit 0 |
| /north-fort-myers/ | 55 | 144 | 1 | 8==8 | 0/0 | 1 | 2 | 0 | exit 0 |
| **/fort-myers-beach/** | **55** | **119** | **1** | **8==8** | **0/0** | **1** | **3** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| fort-myers-beach-enclosures.jpg | 640x360 | COvfTSpnWrU @ f026 (t≈250) | A man sweeping the concrete slab floor of the ground level enclosure under an elevated home with stilt columns | INSTALL as-is |
| fort-myers-beach-hero.jpg | 480x360 | COvfTSpnWrU @ f009 (t≈80) | An elevated home on white stilts with a white exterior staircase, a worker on the stairs and a ground level enclosure below | INSTALL as-is |
| fort-myers-beach-reentry.jpg | 640x360 | COvfTSpnWrU @ f007 (t≈60) | A man in a white shirt, a respirator and red ear protection with storm debris and a damaged home behind him | INSTALL, alt corrected: the man wears a WHITE SHIRT, not a white Tyvek suit (see INSTALL-VERDICTS.md) |

## Images (full-res batch 4) — hero installed, 2026-11-30 <!-- images-fullres-batch4 -->

`fort-myers-beach-hero.jpg` replaced 480x360 with a 1000x750 full-res frame
(COvfTSpnWrU @ 160s, 1080p, cloud-browser batch 4). The ledger's t≈80 was
WRONG — at 1:20 the video shows the bathroom demo; the exterior shot is brief
at ~2:40. Crop (250,0,1250,750) shaves the bottom to kill the red progress-bar
seek dot (the only player-chrome artifact in the batch). The browser claimed a
small channel watermark bottom-right — none exists in the pixels at 100%.
ALT CORRECTED: the worker is in the yard BESIDE the stairs, not on them.
`width`/`height` on the img tag set from the real size. Verifier exit 0.
Full batch-4 report: `qa/FINDINGS-fullres-batch4.md`.

## Images (full-res batch 9) — enclosures installed, 2026-11-30 <!-- images-fullres-batch9 -->

`fort-myers-beach-enclosures.jpg` replaced 640x360 with a 950x534
full-res frame (COvfTSpnWrU @ 254s, 1080p, cloud-browser batch 9). Man
sweeping the concrete slab of the ground-level enclosure under an elevated
home, broom and black bag beside him, stilt post left, white chairs
behind. The delivered screenshot is the RIGHT PORTION of the player frame
(950x760), excluding the YouTube end-screen overlays on the left (DIY
facecam circle + 'Installing a Subpanel' card); the install crop
(0,100,950,634) contains NO overlay, verified by viewing the staged crop
at 100%. Trade-off: the 16:9 band cuts the chairs' tops; the man, broom,
bag and stilt post are fully in. Alt unchanged. `width`/`height` on the
img tag set from the real size. Display-size side-by-side proves it
(`qa/images/stage-batch9/fort-myers-beach-enclosures-side-by-side.jpg`).
Verifier exit 0. Full batch-9 report: `qa/FINDINGS-fullres-batch9.md`.

## Images (full-res batch 10) — reentry held, 2026-11-30 <!-- images-fullres-batch10 -->

`fort-myers-beach-reentry.jpg` HELD (640x360 stays). The new
cloud-browser frame @ 47s (COvfTSpnWrU, 1080p) is a DIFFERENT scene: a
man in a white protective SUIT removing drywall in a gutted interior,
small and door-framed. It does NOT show the alt's white shirt or outdoor
storm debris (the exact 60s frame is a debris truck with no such man).
The installed file matches its alt exactly (man in a white shirt, a
respirator and red ear protection with storm debris and a damaged home
behind him) and carries the reentry/storm context the slot is about.
Display-size side-by-side proves it
(`qa/images/stage-batch10/fort-myers-beach-reentry-side-by-side.jpg`).
Installed file stays; no re-capture needed. Verifier exit 0. Full
batch-10 report: `qa/FINDINGS-fullres-batch10.md`.
