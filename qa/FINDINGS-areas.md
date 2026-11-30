# FINDINGS — /areas/ (page 28, THE AREAS HUB PAGE) — 2026-11-30 ~03:40 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/areas.astro`, `src/data/areas-schema.json`,
`qa/verify-areas.py`, `qa/FINDINGS-areas.md`.
Build is 28 pages.

## Source
`paste-areas-2026-11-30.md`, read fully (header notes first). Title "Water Damage Help Across
Lee County, FL | 24/7 Service Areas" (**60** chars), meta 140, H1 "Water Damage Restoration
Across Lee County, FL: Find Your Area", canonical /areas/, breadcrumb visible (**TWO items** —
see below).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly after it — same
  as pages 1–6, 20, 21, 22, 23, 24, 25, 26 and 27; NO separate intro section, NO second
  intro-cta button) + 5 content H2s + FAQ H2 = **6 H2s** (NO closing H2 — see the
  "Call-to-Action" label note below); H3 **16** (8 FAQ + 8 chrome); tables **2** (permits 2×7,
  areas 3×9); numbered lists **0** (none on this page); bullet lists **1** (what to expect,
  6 bullets).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/areas-schema.json`, no hand transcription, per the page-11 lesson). WebPage **HAS
  "name" but NO "description"** — no description added. Service **NO "description"** — nothing
  added; serviceType kept exactly as pasted: **"Water damage restoration service areas"** (NOT
  "Water damage restoration"). FAQPage keeps `isPartOf` #webpage. **areaServed is an ARRAY of TEN
  entries — the FIRST array areaServed since the service pages, mixing types, in this exact
  order:** City Fort Myers, City Cape Coral, Place Lehigh Acres, Place North Fort Myers, City
  Fort Myers Beach, City Sanibel, **Place Pine Island (NO sameAs — as pasted, none added)**,
  City Estero, City Bonita Springs, AdministrativeArea "Lee County, Florida" — kept exactly as
  pasted; the verifier gates on the 10-entry array, not a single object and not "7 cities".
  **BreadcrumbList has TWO items ONLY:** Home (/) > Water Damage Help Across Lee County, FL
  (/areas/) — schema verbatim. The hub has no "Service Areas" parent (it IS the areas page).
  No address node, no byline, no geo-tags.
- NO byline on this paste — it arrived with NO date line and NO page-tags header, nothing to strip.
- KEYWORD PLAN (Primary / Secondary / Tertiary) at the top of the paste is SEO METADATA ONLY — NOT
  rendered, NOT in schema, words EXCLUDED from the word-diff (documented in the verifier, same as
  the keyword plan on pages 15, 21, 22, 23, 24, 25, 26 and 27). The labels "Primary keyword" /
  "Secondary keyword" / "Tertiary keyword" occur nowhere in the built page (verifier gate), and the
  primary/secondary phrases do not occur as contiguous phrases either. **NOTE (tertiary phrase,
  new on this page): unlike pages 15/21/22, the tertiary phrase "Lee County building department
  water damage permit" DOES occur in the body copy itself ("This is the Lee County building
  department water damage permit question most homeowners never get answered up front."), so it is
  NOT gated absent here — only the primary and secondary phrases are. Documented in the verifier.**
- FAQ heading is the single word **"FAQ"** as pasted (NOT "Frequently Asked Questions") — render as pasted.
- This paste HAS a "## H1:" section heading — the H1 words come from it, so no table-derived H1
  addition was needed in the verifier.

## Verifier — `qa/verify-areas.py` exit 0, ALL PASS
(74 PASS; sibling verifiers cape-coral + lehigh-acres + north-fort-myers + insurance + cost +
commercial also re-run exit 0):
page words 845 vs paste 821; word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste
words only: breadcrumb "Home" ×1, current-item words, H1 words, buttons, "Call 239-356-3708" ×3);
0 em/en dashes; FAQ 8 visible == 8 schema, text == schema 8/8, no `<details>`, no links in FAQ
answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).

## Playwright probe — ALL PASS (own server :8913 serving dist/, confirmed down after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the two tables measure 289/361px
inside their `.table-wrap` swipe containers — page scrollW stays 320, same pattern as
commercial/cabinets/first-hour-checklist/insurance/cape-coral, not a defect. Real tap targets ≥44px
(header Call 186×48, hero 277×56, closing 277×56, float-call 301×59). Mobile menu opens at 390
(verified True + screenshot). H1 measures 581×269 at 1440 (4 lines, accent on "Across Lee County, FL").

## Screenshots viewed with my own eyes
Desktop full in 9 true PIL slices, 7,752px tall; 390 top, 320 top, 390 menu: hero (TWO-item
breadcrumb — Home link white, current plain, NO "Service Areas" crumb; eyebrow; H1 wraps cleanly
to 4 lines, accent on "Across Lee County, FL", phone tel-linked in lede, hero Call button +
"Answered 24/7." note, hero-photo empty state + badge), permits table (all 7 rows, incl. the long
unincorporated-areas row), 50% rule paragraph, areas table (all 9 rows: Cape Coral, Lehigh Acres,
North Fort Myers, Fort Myers Beach, Estero, Bonita Springs, Fort Myers, Sanibel and Captiva, Pine
Island and Matlacha), coast-or-inland paragraph, what-to-expect bullets (all 6), address-says
paragraph, FAQ 8 all open ("FAQ" heading, H3 in the distinct color), closing CTA (paragraph only,
centered, + Call button — NO "Call-to-Action" heading, per the owner's order), footer 4 cols
(address once), bottom copyright line. **Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour,
same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page — THE MOST VISIBLE ONE.** The paste carries NO
   `[link → ...]` annotations. All 13 mentions were left PLAIN TEXT per the standing rule, counted
   FROM THIS paste file only (grep-verified before building): the **9 area-table rows** (Cape Coral
   /cape-coral/, Lehigh Acres /lehigh-acres/, North Fort Myers /north-fort-myers/, Fort Myers Beach
   /fort-myers-beach/, Estero /estero/, Bonita Springs /bonita-springs/, Fort Myers — no dedicated
   page, Sanibel and Captiva — no dedicated page, Pine Island and Matlacha — no dedicated page) +
   the **4 page mentions** in "What to Expect Anywhere in Lee County" ("the first-hour checklist"
   /first-hour-checklist/, "the commercial page" /commercial/, "how it works" /how-it-works/,
   "the insurance page" /insurance/). Verifier gate enforces it: the only internal href inside
   `<main>` is `/` (breadcrumb Home). **This is the HUB page — its area names are the links a
   visitor most expects, and they are all plain text.** The permits table names the same
   jurisdictions as permit authorities, and FAQ answer 1 lists 13 covered areas by name — plain
   text too, covered by the same 0-links gate. Same pending owner decision as the twenty-one
   earlier link-free pages — the link-free pages are now **TWENTY-TWO**. (Running total: the
   parent's corrected base is 165 mentions at 17 pages; +13 (page 24) +11 (page 25) = 189 at
   19 pages — pages 26/27 counts are in the parent's records, so no grand total is stated here.)
2. **THIS PAGE UNLOCKS THE SIX PENDING BREADCRUMB LINKS.** The "Service Areas" breadcrumb items
   on pages 22–27 (cape-coral, lehigh-acres, north-fort-myers, fort-myers-beach, estero,
   bonita-springs) were recorded as pending links "to connect when /areas/ is built". That target
   NOW EXISTS. Those pages were NOT edited here (separate coordinators own them / they are already
   committed) — the parent runs a small retrofit to connect the six breadcrumb items to /areas/.
   (The shared footer chrome also links "All Service Areas" to /areas/ — same layout as every
   other page, not something this page introduced.)
3. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as the other area pages and commercial/cabinets/floors/appliance-leak/cost/
   insurance). Hero still carries the Call button + "Answered 24/7." note + badge.
4. **NO "At a glance" table** — none in the paste, none invented.
5. **"Call-to-Action" heading NOT rendered** — per the owner's order 2026-11-30 ~03:13 PKT ("esi intro
   ctr final ct esi cheezye jo hisa na ho nikal do simple"): paste-structure labels are NOT content.
   The closing CTA is JUST the paragraph inside the closing band with the Call button — NO
   "Call-to-Action" heading above it, and NO separate "Call 239-356-3708 · Answered 24/7..." closing
   line. The words "Call-to-Action" are excluded from the word-diff (documented in the verifier), and
   there is NO closing H2 on this page (H2 count is 6, not 7).
6. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /areas/: the intro is ONE paragraph and lives
   in the HERO as the lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6, 20, 21, 22, 23, 24, 25, 26 and 27. NO
   separate intro section and NO second intro-cta button (verifier gates both: hero block has the
   btn-call after the lede; "intro-cta" occurs nowhere).

## Verifier note — breadcrumb words ARE paste words here
The paste body DOES contain standalone "home" (4x by the verifier's tokenizer), "across" (3x),
"help" (2x) and "fl" (1x), so every breadcrumb word ("Home", "Water Damage Help Across Lee
County, FL") is a paste word and NO breadcrumb exclusion is needed — like floors/cabinets/
commercial/first-hour-checklist/insurance/cape-coral, unlike pages 14 and 20. Documented in
`qa/verify-areas.py` and in the page source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `areas-hero.jpg` (hero, 880×660),
  `areas-permits.jpg` ("Which Part of Lee County Is Your Home In?..." section, 1120×640),
  `areas-areas.jpg` ("Water Damage Restoration Service Areas in Lee County" section, 1120×640).
  Hero renders the marked empty state; section figures render only when the file exists. No image
  sourced or installed by this build. Alt texts written with NO em dashes (per the page-19 lesson —
  alts land in dist once images install). Geo-tag: none on this page.

## Files
- `src/pages/areas.astro`, `src/data/areas-schema.json`, `qa/verify-areas.py`,
  `qa/FINDINGS-areas.md` — committed locally. Evidence: `qa/shots/areas/` (ar-1440-full.png +
  9 slices, ar-1440-top, ar-390-top, ar-320-top, ar-390-menu, probe.json). Probe script
  `qa/probe-areas.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-28 entry (plus pages 8–27 + Call-button
  rule + labels rule) still needs folding in after the integrator lands. The paste file stays untracked
  (parent batches paste files later). No other coordinator's files touched (pages 23–27 builders were
  working in parallel; my build saw 28 pages). Process note: my first attempt to stop the :8913
  probe server used `pkill -f "http.server 8913"`, which matched my own shell and SIGTERM'd the
  exec — the server did stop (port confirmed closed after), no files were affected; kill-by-PID only
  from now on.

## Gates table — area pages (22–28)

| Page | Title | Meta | H1 | FAQ vis==schema | Word-diff SET | Tables | Lists | Body links | Verifier |
|---|---|---|---|---|---|---|---|---|---|
| /cape-coral/ | 54 | 136 | 1 | 8==8 | 0/0 | 2 | 2 | 0 | exit 0 |
| /lehigh-acres/ | 56 | 135 | 1 | 8==8 | 0/0 | 1 | 3 | 0 | exit 0 |
| /north-fort-myers/ | 55 | 144 | 1 | 8==8 | 0/0 | 1 | 3 | 0 | exit 0 |
| /fort-myers-beach/ | 55 | 119 | 1 | 8==8 | — | — | — | — | building (own coordinator) |
| /estero/ | 50 | 134 | 1 | 8==8 | — | — | — | — | building (own coordinator) |
| /bonita-springs/ | 53 | 113 | 1 | 8==8 | — | — | — | — | building (own coordinator) |
| **/areas/** | **60** | **140** | **1** | **8==8** | **0/0** | **2** | **1** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| areas-areas.jpg | 640x360 | jr-2j699XF8 @ t=55 | A woman standing on a flooded porch with floodwater and damaged palms behind her in Lee County, Florida | INSTALL as-is |
| areas-hero.jpg | 480x360 | ANsiGdDGyT8 @ f008 (t≈35) | A gutted room with flood cut walls and a bathtub in Fort Myers | INSTALL as-is |
| areas-permits.jpg | 640x360 | ANsiGdDGyT8 @ f006 (t≈25) | A SERVPRO truck on a flooded residential street in Fort Myers | INSTALL as-is |

## Images (full-res pilot) — illustration STANDBY, real photo kept, 2026-11-30 <!-- images-fullres-pilot -->

An illustration of this slot's scene was generated per the owner's order (flat-3D gutted room with flood-cut walls and a bathtub, 960x720, standby at `qa/images/illustrations/areas-hero-illustration-960x720.jpg`) but was NOT installed: the slot already holds a genuine real photo of exactly that scene (480x360, ANsiGdDGyT8 @ f008), verified by viewed pixels against the installed file. CORRECTION to the browser task's report: its claim that video ANsiGdDGyT8 "contains NO gutted-room/bathtub scene at all" is wrong — the scene IS in that video (the round-2 file came from it); the pilot's t=35 sampling simply missed it. Follow-up is therefore a re-capture of the bathtub moment from the SAME video by scrubbing — NOT a new-video hunt. If the owner still wants the illustration instead of the real photo, the swap is one file copy. Verifier exit 0 (unchanged). Full pilot report: `qa/FINDINGS-fullres-pilot.md`.

## Images (full-res batch 1) — hero installed (tooltip + cursor cropped out), 2026-11-30 <!-- images-fullres-batch1 -->

`areas-hero.jpg` replaced 480x360 with an 856x642 full-res frame (ANsiGdDGyT8
@ 0:37, 1080p, cloud-browser batch 1). The gutted-room/bathtub scene IS at
0:37 — found by scrubbing the full 1:15 video (0:34/0:35 is a worker close-up,
0:39 cuts to an aerial exterior). This overturns the pilot's rejection a
second time. Crop (379,68,1235,710) clears the "Settings" tooltip (top row
y=727), the progress bar (rows y=759-762) and the mouse cursor (x1240-1247,
y638-651). The first crop (515,68,1355,698) caught the cursor and was rejected
+ rebuilt; the v2 crop was re-verified by row scan and viewed at 100%. Alt
unchanged. The pilot's standby illustration remains uninstalled.
`width`/`height` on the img tag set from the real size. Verifier exit 0. Full
batch-1 report: `qa/FINDINGS-fullres-batch1.md`.

## Images (full-res batch 7) — 1 installed, 1 held, 2026-11-30 <!-- images-fullres-batch7 -->

`areas-areas.jpg` replaced 640x360 with a 1470x827 full-res frame (jr-2j699XF8
@ 53s, 1080p, cloud-browser batch 7). Woman standing on a flooded porch,
floodwater at right, damaged palms/house behind her in Lee County, Florida;
excellent, sharp, well-lit; same scene as the installed file, much sharper.
The small Reuters watermark is in the player black bar, outside the crop
(verified by viewing the full frame at 100%). Alt unchanged. Reuse net: 0
exact md5 vs the 99 PHP images (fresh disk reads), nearest aHash dist 21.
`width`/`height` on the img tag set from the real size. Verifier exit 0.

`areas-permits.jpg` HELD: the new cloud-browser frame (ANsiGdDGyT8 @ 30s,
1080p) shows the SERVPRO truck on a DRY street (not flooded) AND carries a
legible third-party phone number "480-503-2090" (SERVPRO of Phoenix) on the
truck door, proven by viewing the door region at 100% (see
`qa/images/stage-batch7/areas-permits-phone-zoom.png`). No 16:9 crop can
exclude it. The installed 640x360 file (the mid-dissolve ghosted frame,
round-2's weakest) stays; this slot needs a different video. Full batch-7
report: `qa/FINDINGS-fullres-batch7.md`.

## Images (illustration round) — 2026-11-30 ~10:55 PKT

`areas-permits.jpg` ILLUSTRATION INSTALLED: 640x360 (mid-dissolve ghosted
round-2 frame, the site's weakest) → 1280x720 flat-3D illustration, honestly
labelled (NOT a photo). A plain green restoration truck, no logos/text/phone,
on a flooded residential street — single-story homes, palms, brown
floodwater, overcast sky. No YouTube video of a restoration truck on a
flooded street exists after 4 search rounds, so the owner's illustration
order applies. Alt CORRECTED: "A SERVPRO truck on a flooded residential
street in Fort Myers" → "A green restoration truck on a flooded residential
street" (an unbranded illustration cannot show SERVPRO or Fort Myers).
EXIF ImageDescription only, no GPS/XMP, no AI metadata (fresh PIL save).
Probe FAILURES: none (overflow 0 at 1440/390/320; figure loads at 1280x720;
desktop + mobile screenshots viewed, truck whole). Full report:
`qa/FINDINGS-illustration-areas-permits.md`.
