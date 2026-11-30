# FINDINGS — /estero/ (page 26, FIFTH AREA PAGE) — 2026-11-30 ~03:40 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/estero.astro`, `src/data/estero-schema.json`,
`qa/verify-estero.py`, `qa/FINDINGS-estero.md`.
Build is 28 pages (27 routes — incl. /areas/ and /bonita-springs/, built in parallel by their
own coordinators — + 404).

## Source
`paste-estero-2026-11-30.md`, read fully (header notes first). Title "Water Damage Restoration
in Estero, FL | 24/7 Help" (**50** chars), meta 134, H1 "Water Damage Restoration in Estero, FL:
Condos, Coach Homes and Gated Communities", canonical /estero/, breadcrumb visible (3 levels —
see below).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly after it — same as
  pages 1–6, 20, 21, 22, 23, 24 and 25; NO separate intro section, NO second intro-cta button) +
  7 content H2s + FAQ H2 = **8 H2s** (NO closing H2 — see the "Call-to-Action" label note below);
  H3 **16** (8 FAQ + 8 chrome); tables **1** (who-pays 3×4); numbered lists **0** (none on this
  page); bullet lists **3** (services 8, back-for-season 5, first-hour 4).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/estero-schema.json`, no hand transcription, per the page-11 lesson). WebPage **HAS
  "name" but NO "description"** — no description added. Service **NO "description"**, serviceType
  kept exactly as pasted: "Water damage restoration". FAQPage keeps `isPartOf` #webpage.
  **areaServed is a SINGLE OBJECT, not an array of 7 cities:** City "Estero" with containedInPlace
  AdministrativeArea "Lee County, Florida" — kept exactly as pasted (same shape as Cape Coral and
  Fort Myers Beach, NOT "Place" like Lehigh Acres / North Fort Myers); the verifier gates on that,
  not "7 cities". **BreadcrumbList has THREE items:** Home (/) > Service Areas (/areas/) > Water
  Damage Restoration in Estero, FL (/estero/) — schema verbatim. No address node, no byline, no
  geo-tags.
- Date line (no name) on this paste — STRIPPED per the standing byline rule (verified: the string
  occurs nowhere in the saved file, the page, or the schema). There was NO page-tags header on this
  paste — nothing else to strip.
- KEYWORD PLAN (Primary / Secondary / Tertiary) at the top of the paste is SEO METADATA ONLY — NOT
  rendered, NOT in schema, words EXCLUDED from the word-diff (documented in the verifier, same as
  the keyword plan on pages 15, 21, 22, 23, 24 and 25). The labels "Primary keyword" /
  "Secondary keyword" / "Tertiary keyword" occur nowhere in the built page (verifier gate), and the
  three keyword phrases do not occur as contiguous phrases either.
- FAQ heading is the single word **"FAQ"** as pasted (NOT "Frequently Asked Questions") — render as pasted.
- "ZIP Code and Access" is a PARAGRAPH, not a table (like Lehigh Acres, North Fort Myers and Fort
  Myers Beach) — rendered as a paragraph, NOT turned into a table (verifier gate).
- **"Coach home: condo or HOA?" rendered as a BOLD LABEL, not a heading tag.** Inside the first H2
  section, after the 718.111(11) paragraph, the paste has the standalone line "Coach home: condo or
  HOA?" followed by its paragraph. The paste gives no heading marker, so it renders as
  `<p><strong>Coach home: condo or HOA?</strong></p>`, following the "At a glance" precedent on
  pages 9–11 (verifier gates both the bold-label presence and that no H2/H3 carries the text).
  The save-time annotation "(bold label, not a heading — see header note)" on that line in the
  paste file is NOT paste content — it is stripped from the word-diff input (documented in the
  verifier), same class as the "Final CTA" heading-line exclusion.

## Verifier — `qa/verify-estero.py` exit 0, ALL PASS
(80 PASS; sibling verifiers cape-coral + lehigh-acres + north-fort-myers + fort-myers-beach +
insurance + cost + commercial + first-hour-checklist also re-run exit 0):
page words 1015 vs paste 1000; word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste
words only: breadcrumb current-item words, H1 words, buttons, "Call 239-356-3708" ×3); 0 em/en
dashes; FAQ 8 visible == 8 schema, text == schema 8/8, no `<details>`, no links in FAQ answers;
contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).

## Own catch (verifier-side, fixed before delivery)
The first verifier run failed 2 gates: word-diff SET/MULTISET removed `['**coach', 'hoa?**']`. The
paste file marks the "Coach home: condo or HOA?" label in markdown bold (`**...**`), which the
page renders as plain bold text without asterisks — but the verifier's tokenizer did not strip
`*`, so it read the asterisks as part of the words. The page was correct throughout (word-diff
0/0 on the content side); only the tokenizer was wrong. Fixed `tokens()` to strip `*` (with a
comment recording the catch), re-ran exit 0.

## Verifier note — breadcrumb chrome exclusion (page-14 precedent)
The paste body DOES contain standalone "home" (7x by the verifier's tokenizer) and "areas" (4x),
but NOT singular "service" — the H2 says "Services" (plural). So the breadcrumb nav label
"Service Areas" would inject the non-paste word "service" into the word-diff. The breadcrumb
paragraph is therefore stripped from the word-diff input ONLY (documented in
`qa/verify-estero.py`, same method as page 14's "Home" exclusion); the breadcrumb itself is still
verified visible by separate gates and its current-item text is paste words. Documented in the
page source comment too.

## Playwright probe — ALL PASS (own server :8912 serving dist/, killed after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the one table measures 384px
inside its `.table-wrap` swipe container — page scrollW stays 320, same pattern as
commercial/cabinets/first-hour-checklist/insurance/cape-coral, not a defect. Real tap targets ≥44px
(header Call 186×48, hero 277×56, closing 277×56, float-call 301×59). Mobile menu opens at 390
(verified True + screenshot). H1 581×403 at 1440.

## Screenshots viewed with my own eyes
Desktop full in 9 true PIL slices, 8,486px tall; 390 top, 320 top, 390 menu: hero (3-level breadcrumb
— Home link white, "Service Areas" plain muted, current plain; eyebrow; H1 wraps cleanly to 6 lines,
accent on "in Estero, FL", phone tel-linked in lede, hero Call button + "Answered 24/7." note,
hero-photo empty state + badge), who-pays table (all 4 rows), 718.111(11) paragraph, bold label
"Coach home: condo or HOA?" (bold, NOT a heading), services bullets (all 8), ZIP paragraph (33928,
gated communities — NOT a table), back-for-season bullets (all 5), permits paragraph, utilities
paragraph, first-hour bullets (all 4), FAQ 8 all open ("FAQ" heading, H3 in the distinct color),
closing CTA (paragraph only, centered, + Call button — NO "Call-to-Action" heading, per the owner's
order), footer 4 cols (address once, "Estero" in Areas We Serve), bottom copyright line.
**Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour,
same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 11 mentions
   were left PLAIN TEXT per the standing rule — counted FROM THIS PASTE ONLY (grep-verified): the 9
   service names in "Water Damage Services in Estero" (/condo-leak/, /vacant-home/,
   /water-heater-leak/, /appliance-leak/, /water-removal/, /drying/, /ceiling-leak/, /flood-cleanup/
   — 8 bullets, one bullet carries two names), "the insurance page" (/insurance/), "the first-hour
   checklist" (/first-hour-checklist/). Verifier gate enforces it: the only internal href inside
   `<main>` is `/` (breadcrumb Home). Same pending owner decision as the nineteen earlier link-free
   pages — the link-free pages are now **TWENTY, 200 mentions total** (corrected base 151 across 16
   pages per the parent's 2026-11-30 ~03:33 PKT correction + 14 lehigh + 13 north-fort-myers + 11
   fort-myers-beach + 11 estero).
2. **"AC closet overflow in Estero" has NO page on this site** — it stays plain text like every other
   mention; do NOT invent a link or a page for it (same as "Septic backup cleanup" on lehigh-acres
   and north-fort-myers). Verifier gates its presence as plain text.
3. **PENDING LINK — breadcrumb "Service Areas" is PLAIN TEXT, not a link.** The visible breadcrumb
   renders all three levels, but the /areas/ page is NOT built yet in this rebuild, so "Service
   Areas" stays plain until that page is built (a target with no page yet stays plain, per the
   standing rule). When /areas/ is built, connect it here. The schema breadcrumb stays verbatim (it
   is schema, not a visible link). (The shared footer chrome also links "All Service Areas" to
   /areas/ — same layout as every other page, not something this page introduced.)
4. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as commercial/cabinets/floors/appliance-leak/cost/insurance/cape-coral/
   lehigh-acres/north-fort-myers/fort-myers-beach). Hero still carries the Call button +
   "Answered 24/7." note + badge.
5. **NO "At a glance" table** — none in the paste, none invented.
6. **"Call-to-Action" heading NOT rendered** — per the owner's order 2026-11-30 ~03:13 PKT ("esi intro
   ctr final ct esi cheezye jo hisa na ho nikal do simple"): paste-structure labels are NOT content.
   The closing CTA is JUST the paragraph inside the closing band with the Call button — NO
   "Call-to-Action" heading above it, and NO separate "Call 239-356-3708 · Answered 24/7..." closing
   line. The words "Call-to-Action" are excluded from the word-diff (documented in the verifier), and
   there is NO closing H2 on this page (H2 count is 8, not 9).
7. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /estero/: the intro is ONE paragraph and lives
   in the HERO as the lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6, 20, 21, 22, 23, 24 and 25. NO separate
   intro section and NO second intro-cta button (verifier gates both: hero block has the btn-call
   after the lede; "intro-cta" occurs nowhere).

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `estero-hero.jpg` (hero, 880×660),
  `estero-pays.jpg` ("Who Pays..." section, 1120×640),
  `estero-season.jpg` ("Back for the Season?" section, 1120×640). Hero renders the marked empty
  state; section figures render only when the file exists. No image sourced or installed by this
  build. Alt texts written with NO em dashes (per the page-19 lesson — alts land in dist once images
  install). Geo-tag: none on this page.

## Files
- `src/pages/estero.astro`, `src/data/estero-schema.json`, `qa/verify-estero.py`,
  `qa/FINDINGS-estero.md` — committed locally. Evidence: `qa/shots/estero/` (es-1440-full.png +
  9 slices, es-1440-top, es-390-top, es-320-top, es-390-menu, probe.json). Probe script
  `qa/probe-estero.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-26 entry (plus pages 8–25 + Call-button
  rule + labels rule) still needs folding in after the integrator lands. The paste file stays untracked
  (parent batches paste files later). No other coordinator's files touched (the fort-myers-beach,
  bonita-springs and areas builders were working in parallel; my build saw 28 pages).

## Gates table — 26 pages now

| Page | Title | Meta | H1 | FAQ vis==schema | Word-diff SET | Tables | Lists | Body links | Verifier |
|---|---|---|---|---|---|---|---|---|---|
| / (home) | 58 | 150 | 1 | 8==8 | 0/0 | 3 | — | 26 | exit 0 |
| /water-removal/ | 57 | 150 | 1 | 11==11 | 0/0 | 3 | 5 steps | 18 | exit 0 |
| /drying/ | 57 | 139 | 1 | 10==10 | 0/0 | 3 | 2 | 11 | exit 0 |
| /sewage-cleanup/ | 56 | 135 | 1 | 14==14 | 0/0 | 2 | 3 | 6 | exit 0 |
| /ac-leak/ | 52 | 141 | 1 | 13==13 | 0/0 | 3 | 2 | 7 | exit 0 |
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
| /fort-myers-beach/ | 55 | 119 | 1 | 8==8 | 0/0 | 1 | 3 | 0 | exit 0 |
| **/estero/** | **50** | **134** | **1** | **8==8** | **0/0** | **1** | **3** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| estero-hero.jpg | 360x270 | 22nuvW5z1tQ @ f001 (t≈0) | A damaged apartment ceiling with a hole, water stains, peeling paint and a bucket hanging to catch drips | INSTALL as-is |
| estero-pays.jpg | 640x360 | GUecuymrTVM @ f003 (t≈20) | An opened wall with a blue riser pipe and a technician pointing at it | INSTALL as-is |
| estero-season.jpg | 640x360 | XEG6wl3htec @ f003 (t≈20) | A man pointing at a stained ceiling in a home | INSTALL as-is |

## Images (full-res batch 1) — hero installed (banner cropped out), 2026-11-30 <!-- images-fullres-batch1 -->

`estero-hero.jpg` replaced 360x270 with a 787x590 full-res frame (22nuvW5z1tQ
@ 0:04, 1080p, cloud-browser batch 1). The blue banner "Water coming through
your ceiling" (top row y=668) is present at 0:01, 0:04 and 0:09 — no
banner-free frame in this opening shot — so the crop (170,68,957,658) sits
above the banner and keeps the torn ceiling hole, stains, peeling paint and
the hanging bucket; the alt matches exactly and is unchanged. Left edge clears
the "-10" seek overlay (rightmost x=150); right edge clears the channel logo
(x>1210). `width`/`height` on the img tag set from the real size. Crop viewed
at 100%: no banner, no logo, no overlay. Verifier exit 0. Full batch-1 report:
`qa/FINDINGS-fullres-batch1.md`.

## Images (full-res batch 8) — 2 installed, 2 alt corrections, 2026-11-30 <!-- images-fullres-batch8 -->

`estero-pays.jpg` replaced 640x360 with a 1351x760 full-res frame
(GUecuymrTVM @ 27s, 2160p 4K, cloud-browser batch 8). Opened wall with a
blue riser pipe and a technician standing beside it; sharp. **Alt corrected**
to "An opened wall with a blue riser pipe and a technician standing beside
it" — at 27s his hand is on his HIP, not pointing (the pointing gesture is
at ~22-24s, under the "5 floors affected" text overlay that was correctly
avoided). RCR branding on the cap + shirt (same video as how-it-works-hero
— already disclosed there). No banner/watermark in the crop.

`estero-season.jpg` replaced 640x360 with a 1351x760 full-res frame
(XEG6wl3htec @ 39s, 720p max, cloud-browser batch 8). A man pressing a
moisture meter to a stained ceiling in a home; the meter is clearly visible
in his raised hand (the installed file's meter is out of frame entirely).
**Alt corrected** to "A man pressing a moisture meter to a stained ceiling
in a home" — neither file shows pointing. Display-size side-by-side
(`qa/images/stage-batch8/estero-season-side-by-side.jpg`) proves the new
frame is genuinely better. The channel watermark at bottom-right reported by
the browser is NOT in the player crop (verified by viewing the bottom strip
at 100%).

Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads) on both, no
close aHash flags. `width`/`height` on both img tags set from the real size.
Verifier exit 0. Full batch-8 report: `qa/FINDINGS-fullres-batch8.md`.
