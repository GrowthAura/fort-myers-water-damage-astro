# FINDINGS — /cape-coral/ (page 22, FIRST AREA PAGE) — 2026-11-30 ~03:32 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/cape-coral.astro`, `src/data/cape-coral-schema.json`,
`qa/verify-cape-coral.py`, `qa/FINDINGS-cape-coral.md`.
Build is 22 pages.

## Source
`paste-cape-coral-2026-11-30.md`, read fully (header notes first). Title "Water Damage Restoration
in Cape Coral, FL | Call 24/7" (**54** chars), meta 136, H1 "Water Damage Restoration in Cape Coral,
FL: Slab Homes, Canals and Old Drains", canonical /cape-coral/, breadcrumb visible (3 levels — see
below).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly after it — same as
  pages 1–6, 20 and 21; NO separate intro section, NO second intro-cta button) + 6 content H2s +
  FAQ H2 = **7 H2s** (NO closing H2 — see the "Call-to-Action" label note below); H3 **16** (8 FAQ +
  8 chrome); tables **2** (clue 3×6, ZIP 3×4); numbered lists **0** (none on this page); bullet lists
  **2** (services 11 bullets, first-hour 4 bullets).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/cape-coral-schema.json`, no hand transcription, per the page-11 lesson). WebPage **HAS
  "name" but NO "description"** — no description added. Service **NO "description"** (has url), **NO
  mainEntityOfPage** — nothing added; serviceType kept exactly as pasted: "Water damage
  restoration". FAQPage keeps `isPartOf` #webpage. **areaServed is a SINGLE OBJECT, not an array of
  7 cities:** City "Cape Coral" with containedInPlace AdministrativeArea "Lee County, Florida" —
  kept exactly as pasted; the verifier gates on that, not "7 cities". **BreadcrumbList has THREE
  items:** Home (/) > Service Areas (/areas/) > Water Damage Restoration in Cape Coral, FL
  (/cape-coral/) — schema verbatim. No address node, no byline, no geo-tags.
- NO byline on this paste — it arrived with NO date line and NO page-tags header, nothing to strip.
- KEYWORD PLAN (Primary / Secondary / Tertiary) at the top of the paste is SEO METADATA ONLY — NOT
  rendered, NOT in schema, words EXCLUDED from the word-diff (documented in the verifier, same as
  the keyword plan on pages 15 and 21). The labels "Primary keyword" / "Secondary keyword" /
  "Tertiary keyword" occur nowhere in the built page (verifier gate), and the secondary/tertiary
  phrases do not occur as contiguous phrases either.
- FAQ heading is the single word **"FAQ"** as pasted (NOT "Frequently Asked Questions") — render as pasted.
- ZIP table kept VERBATIM: ZIP **33909 appears in BOTH** the Central row (33909, 33990, 33991) and
  the North and northwest row (33909, 33993) — as pasted, NOT "fixed" (verifier gate + viewed in
  slice 04/05).
- This paste HAS a "## H1:" section heading — the H1 words come from it, so no table-derived H1
  addition was needed in the verifier.

## Verifier — `qa/verify-cape-coral.py` exit 0, ALL PASS
(74 PASS; sibling verifiers insurance + cost + commercial + first-hour-checklist also re-run exit 0):
page words 1204 vs paste 1178; word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste
words only: breadcrumb "Home" ×1, "Service Areas" ×1, H1 words, buttons, "Call 239-356-3708" ×3);
0 em/en dashes; FAQ 8 visible == 8 schema, text == schema 8/8, no `<details>`, no links in FAQ
answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).

## Own catch (verifier-side, fixed before delivery)
The first verifier run failed 1 gate: my mention list had a 17th entry, "the kind of flood cleanup
job" — that phrase is from the **INSURANCE** paste, NOT this paste (grep: 0 hits in
paste-cape-coral-2026-11-30.md). The real count on this page is **16**: 12 service names + the
insurance page + the first-hour checklist + a slab leak + a cast iron drain. The page itself was
correct throughout (word-diff 0/0); only the verifier's list was wrong. Fixed the list + check name,
re-ran exit 0. NOTE FOR THE PARENT: the earlier count of "17 mentions / 152 total across 16 pages"
was built on that same carried-over phrase — the correct scope is **16 mentions on this page, 151
total across 16 link-free pages**.

## Playwright probe — ALL PASS (own server :8911 serving dist/, killed after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the two tables measure 389/368px
inside their `.table-wrap` swipe containers — page scrollW stays 320, same pattern as
commercial/cabinets/first-hour-checklist/insurance, not a defect. Real tap targets ≥44px (header Call
186×48, hero 277×56, closing 277×56, float-call 301×59). Mobile menu opens at 390 (verified True +
screenshot).

## Screenshots viewed with my own eyes
Desktop full in 10 true PIL slices, 8,625px tall; 390 top, 320 top, 390 menu: hero (3-level breadcrumb
— Home link white, "Service Areas" plain muted, current plain; eyebrow; H1 wraps cleanly to 6 lines,
accent on "in Cape Coral, FL", phone tel-linked in lede, hero Call button + "Answered 24/7." note,
hero-photo empty state + badge), clue table (all 6 rows), services bullets (all 11), ZIP table (all 4
rows, 33909 in both Central and North rows), hookups paragraph, canal-flooding paragraph, first-hour
bullets (all 4), FAQ 8 all open ("FAQ" heading, H3 in the distinct color), closing CTA (paragraph
only, centered, + Call button — NO "Call-to-Action" heading, per the owner's order), footer 4 cols
(address once), bottom copyright line. **Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour,
same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 16 mentions
   were left PLAIN TEXT per the standing rule: the 12 service names in "Water Damage Services in
   Cape Coral" (/water-removal/, /drying/, /slab-leak/, /cast-iron-pipe/, /ac-leak/, /burst-pipe/,
   /water-heater-leak/, /sewage-cleanup/, /flood-cleanup/, /floors/, /vacant-home/, /commercial/),
   "the insurance page" (/insurance/), "the first-hour checklist" (/first-hour-checklist/), "a slab
   leak" (/slab-leak/), "a cast iron drain" (/cast-iron-pipe/). Verifier gate enforces it: the only
   internal href inside `<main>` is `/` (breadcrumb Home). Same pending owner decision as the fifteen
   earlier link-free pages — the link-free pages are now **SIXTEEN, 151 mentions total** (corrected
   from 152 — see the own catch above). (The clue table also names an AC failure and canal surge in
   passing — plain text too, covered by the same 0-links gate.)
2. **PENDING LINK — breadcrumb "Service Areas" is PLAIN TEXT, not a link.** The visible breadcrumb
   renders all three levels, but the /areas/ page is NOT built yet in this rebuild, so "Service
   Areas" stays plain until that page is built (a target with no page yet stays plain, per the
   standing rule). When /areas/ is built, connect it here. The schema breadcrumb stays verbatim (it
   is schema, not a visible link). (The shared footer chrome also links "All Service Areas" to
   /areas/ — same layout as every other page, not something this page introduced.)
3. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as commercial/cabinets/floors/appliance-leak/cost/insurance). Hero still carries
   the Call button + "Answered 24/7." note + badge.
4. **NO "At a glance" table** — none in the paste, none invented.
5. **"Call-to-Action" heading NOT rendered** — per the owner's order 2026-11-30 ~03:13 PKT ("esi intro
   ctr final ct esi cheezye jo hisa na ho nikal do simple"): paste-structure labels are NOT content.
   The closing CTA is JUST the paragraph inside the closing band with the Call button — NO
   "Call-to-Action" heading above it, and NO separate "Call 239-356-3708 · Answered 24/7..." closing
   line. The words "Call-to-Action" are excluded from the word-diff (documented in the verifier), and
   there is NO closing H2 on this page (H2 count is 7, not 8).
6. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /cape-coral/: the intro is ONE paragraph and lives
   in the HERO as the lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6, 20 and 21. NO separate intro section and
   NO second intro-cta button (verifier gates both: hero block has the btn-call after the lede;
   "intro-cta" occurs nowhere).

## Verifier note — breadcrumb words ARE paste words here
The paste body DOES contain standalone "home" (8x by the verifier's tokenizer), "areas" (1x: "in
garages, lanais and living areas") and "service" (1x: "Every service has its own page"), so every
breadcrumb word ("Home", "Service Areas", "Water Damage Restoration in Cape Coral, FL") is a paste
word and NO breadcrumb exclusion is needed — like floors/cabinets/commercial/first-hour-checklist/
insurance, unlike pages 14 and 20. Documented in `qa/verify-cape-coral.py` and in the page source
comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `cape-coral-hero.jpg` (hero, 880×660),
  `cape-coral-water.jpg` ("Which Water Is It in Cape Coral..." section, 1120×640),
  `cape-coral-zip.jpg` ("ZIP Codes and Parts of the Cape We Cover" section, 1120×640). Hero renders
  the marked empty state; section figures render only when the file exists. No image sourced or
  installed by this build. Alt texts written with NO em dashes (per the page-19 lesson — alts land in
  dist once images install). Geo-tag: none on this page.

## Files
- `src/pages/cape-coral.astro`, `src/data/cape-coral-schema.json`, `qa/verify-cape-coral.py`,
  `qa/FINDINGS-cape-coral.md` — committed locally. Evidence: `qa/shots/cape-coral/` (cc-1440-full.png +
  10 slices, cc-1440-top, cc-390-top, cc-320-top, cc-390-menu, probe.json). Probe script
  `qa/probe-cape-coral.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-22 entry (plus pages 8–21 + Call-button
  rule + labels rule) still needs folding in after the integrator lands. The paste file stays untracked
  (parent batches paste files later). No other coordinator's files touched (the lehigh-acres builder
  was working in parallel; my build saw 22 pages).

## Gates table — 22 pages now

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
| /cost/ | 58 | 151 | 1 | 10==10 | 0/0 | 2 | 1 | 0 | exit 0 |
| /insurance/ | 58 | 147 | 1 | 10==10 | 0/0 | 2 | 2 | 0 | exit 0 |
| **/cape-coral/** | **54** | **136** | **1** | **8==8** | **0/0** | **2** | **2** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| cape-coral-hero.jpg | 480x360 | gF-M9Kx5ojA @ f011 (t≈100) | A square hole cut through tile flooring into a concrete slab with muddy water at the bottom | INSTALL as-is |
| cape-coral-water.jpg | 640x320 | cOkqhYAlu4U @ f021 (t≈200) | A flooded drinking water meter box in grass with brown water and the meter visible | INSTALL as-is |
| cape-coral-zip.jpg | 640x360 | MJW2b4WY6Bo @ f006 (t≈50) | A Cape Coral canal with slab homes, screened lanais, docks and boat lifts | INSTALL as-is |

## Images (full-res batch 3) — hero installed, 2026-11-30 <!-- images-fullres-batch3 -->

`cape-coral-hero.jpg` replaced 480x360 with a 940x705 full-res frame
(gF-M9Kx5ojA @ 104s, 1080p60, cloud-browser batch 3). Square hole cut
through tile flooring into a concrete slab with muddy water at the bottom;
fisheye wide-angle, sharp, well-lit. Crop (200,0,1140,705): the mouse
cursor (x~1170) and the red YouTube Subscribe button (bottom-right corner)
are excluded by the right edge. The worker's shoe-cover foot at the bottom
is part of the scene. Alt unchanged. `width`/`height` on the img tag set
from the real size. Crop viewed at 100%. Verifier exit 0. Full batch-3
report: `qa/FINDINGS-fullres-batch3.md`.

## Images (full-res batch 5) — water figure installed, 2026-11-30 <!-- images-fullres-batch5 -->

`cape-coral-water.jpg` replaced 640x320 with a 1474x737 full-res frame
(cOkqhYAlu4U @ 201s, 2160p 4K, cloud-browser batch 5). Flooded
drinking-water meter box in grass, dark/brown water, meter visible in the
centre, probe stick at left; exact match, sharp/well-lit. The tiny channel
subscribe mark at the extreme bottom-right edge is excluded by ending the
crop at y=737 (crop (0,0,1474,737)). `width`/`height` on the img tag set from
the real size. Verifier exit 0. Full batch-5 report:
`qa/FINDINGS-fullres-batch5.md`.

## Images (full-res batch 7) — 1 installed, 2026-11-30 <!-- images-fullres-batch7 -->

`cape-coral-zip.jpg` replaced 640x360 with a 1470x827 full-res frame
(MJW2b4WY6Bo @ 50s exact, 1440p, cloud-browser batch 7). Cape Coral canal
with slab homes, screened lanais at left, docks and a boat on a lift at
right; excellent, sharp, well-lit. No banner or watermark in the crop. Alt
unchanged. Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads),
nearest aHash dist 15. `width`/`height` on the img tag set from the real
size. Verifier exit 0. Full batch-7 report:
`qa/FINDINGS-fullres-batch7.md`.
