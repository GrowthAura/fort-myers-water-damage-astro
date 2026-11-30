# FINDINGS — /north-fort-myers/ (page 24) — 2026-11-30 ~03:35 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/north-fort-myers.astro`, `src/data/north-fort-myers-schema.json`,
`qa/verify-north-fort-myers.py`, `qa/FINDINGS-north-fort-myers.md`.
Build is 24 pages.

## Source
`paste-north-fort-myers-2026-11-30.md`, read fully (header notes first). Title "Water Damage Restoration
in North Fort Myers, FL | 24/7" (**55** chars), meta 144, H1 "Water Damage Restoration in North Fort
Myers, FL: Manufactured Homes and River Flooding", canonical /north-fort-myers/, breadcrumb visible
(3 levels: Home link, Service Areas plain, current plain).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly after it — same as
  pages 1–6, 20, 21, 22 and 23; NO separate intro section, NO second intro-cta button) + 8 content H2s +
  FAQ H2 = **9 H2s** (NO closing H2 — see the "Call-to-Action" label note below); H3 **16** (8 FAQ +
  8 chrome); tables **1** (land-lease 3×3); numbered lists **1** (what gets wet under the floor, 4 steps,
  counted from the paste); bullet lists **2** (services 11 + first-hour 4).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/north-fort-myers-schema.json`, no hand transcription, per the page-11 lesson). WebPage
  **HAS "name" but NO "description"** — no description added. Service **NO "description"** (has url),
  **NO mainEntityOfPage** — nothing added; serviceType kept exactly as pasted: "Water damage
  restoration". FAQPage keeps `isPartOf` #webpage. **areaServed is a SINGLE OBJECT of type "Place"**
  (like Lehigh Acres, NOT "City" like Cape Coral): Place "North Fort Myers" + containedInPlace
  AdministrativeArea "Lee County, Florida" — kept exactly as pasted; the verifier gates on that, not
  on "7 cities". BreadcrumbList has THREE items (Home > Service Areas > North Fort Myers). No address
  node, no byline, no geo-tags.
- Date line (no name this time) stripped: verified — the string occurs nowhere in the saved file, the
  built page, or the schema (verifier gates). There was NO page-tags header on this paste.
- KEYWORD PLAN (Primary / Secondary / Tertiary) at the top of the paste is SEO METADATA ONLY — NOT
  rendered, NOT in schema, words EXCLUDED from the word-diff (documented in the verifier, same as the
  keyword plan on pages 15, 21, 22 and 23). The labels "Primary keyword" / "Secondary keyword" /
  "Tertiary keyword" occur nowhere in the built page (verifier gate), and none of the three keyword
  phrases occurs contiguously (verifier gate).
- FAQ heading is the single word **"FAQ"** as pasted (NOT "Frequently Asked Questions") — render as pasted.
- "ZIP Codes and Neighborhoods" is a PARAGRAPH, not a table (like Lehigh Acres) — rendered as a
  paragraph, NOT turned into a table.
- This paste HAS a "## H1:" section heading (unlike page 19) — the H1 words come from it, so no
  table-derived H1 addition was needed in the verifier.

## Verifier — `qa/verify-north-fort-myers.py` exit 0, ALL PASS
(78 PASS; re-run exit 0 after build; sibling verifiers cape-coral + insurance + cost +
first-hour-checklist + commercial + floors also re-run exit 0): page words 1309 vs paste 1292;
word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste words only: eyebrow, badge, buttons,
"Call 239-356-3708" ×3); 0 em/en dashes; FAQ 8 visible == 8 schema, text == schema 8/8, no
`<details>`, no links in FAQ answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white;
H3 6.85:1 / 7.47:1). No own catches — first run passed clean.

## Verifier note — breadcrumb paragraph excluded from the word-diff input (this page only)
The paste body DOES contain standalone "home" (21x by the verifier's tokenizer), so no "Home"
exclusion is needed (unlike pages 14 and 20). BUT the breadcrumb paragraph itself is excluded from
the word-diff input ONLY (documented in `qa/verify-north-fort-myers.py` and in the page source
comment): the word "Service" in "Service Areas" is NOT a paste word on this page (0x — unlike Cape
Coral, this paste has no "Every service has its own page" intro line), so the breadcrumb nav label
would otherwise read as an inserted word. The breadcrumb is navigation chrome; it is still verified
visible with its own gates (Home link, Service Areas plain, current plain, no href="/areas/").

## Playwright probe — ALL PASS (own server :8911 serving dist/, killed after)
scrollW == viewport at 1440/390/320, wide [] at 1440; at 390 the table measures 391px inside its
`.table-wrap` swipe container — page scrollW stays 390/320, same pattern as
commercial/cabinets/first-hour-checklist/insurance, not a defect. Real tap targets ≥44px (header Call
186×48, hero 277×56, closing 277×56, float-call 301×59). Mobile menu opens at 390 (verified True +
screenshot). Steps render 01–04 (decimal-leading-zero numbering correct — the shared fix from page 19).

## Screenshots viewed with my own eyes
Desktop full in 11 true PIL slices, 9,476px tall; 390 top, 320 top, 390 menu: hero (H1 wraps cleanly
to 7 lines, accent on "in North Fort Myers, FL", phone tel-linked in lede, hero Call button +
"Answered 24/7." note, empty hero slot honestly marked, badge), steps 01–04, land-lease table (all
3 rows), services bullets (all 11), ZIP paragraph (NOT a table), river flooding paragraph, county
water paragraph, summer/permits paragraph, first-hour bullets (all 4), FAQ 8 all open ("FAQ" heading,
H3 in the distinct color), closing CTA (paragraph only, centered, + Call button — NO "Call-to-Action"
heading, per the owner's order), footer 4 cols (address once), bottom copyright line. **Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour,
same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 13 mentions
   were left PLAIN TEXT per the standing rule: the 11 service names in "Water Damage Services in North
   Fort Myers" (mobile home, water heater leak, emergency water removal, structural drying, burst pipe,
   AC leak, ceiling leak, septic backup, flood damage, cast iron drain, seasonal home), "The insurance
   page" (/insurance/), "the first-hour checklist" (/first-hour-checklist/). Verifier gate enforces it:
   the only internal href inside `<main>` is `/` (breadcrumb Home). "Septic backup cleanup in North
   Fort Myers" names a service that has NO page on this site — it stays plain text like every other
   mention; no link or page invented for it. Same pending owner decision as the seventeen earlier
   link-free pages — the link-free pages are now **EIGHTEEN, 179 mentions total**.
2. **"Service Areas" breadcrumb item is PLAIN TEXT, not a link.** The /areas/ page is NOT built yet in
   this rebuild — a target with no page yet stays plain. Recorded as a pending link to connect when
   /areas/ is built (same as Cape Coral and Lehigh Acres). The schema breadcrumb stays verbatim.
3. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as commercial/cabinets/floors/appliance-leak/cost/insurance/cape-coral/lehigh-acres).
   Hero still carries the Call button + "Answered 24/7." note + badge.
4. **NO "At a glance" table** — none in the paste, none invented.
5. **"Call-to-Action" heading NOT rendered** — per the owner's order 2026-11-30 ~03:13 PKT ("esi intro
   ctr final ct esi cheezye jo hisa na ho nikal do simple"): paste-structure labels are NOT content.
   The closing CTA is JUST the paragraph inside the closing band with the Call button — NO
   "Call-to-Action" heading above it, and NO separate "Call 239-356-3708 · Answered 24/7..." closing
   line. The words "Call-to-Action" are excluded from the word-diff (documented in the verifier), and
   there is NO closing H2 on this page (H2 count is 9, not 10).
6. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /north-fort-myers/: the intro is ONE paragraph and
   lives in the HERO as the lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6, 20, 21, 22 and 23. NO separate intro
   section and NO second intro-cta button (verifier gates both: hero block has the btn-call after the
   lede; "intro-cta" occurs nowhere).

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `north-fort-myers-hero.jpg` (hero,
  880×660), `north-fort-myers-floor.jpg` ("What Gets Wet Under a North Fort Myers Manufactured Home
  Floor?" section, 1120×640), `north-fort-myers-river.jpg` ("River and Creek Flooding on the
  Caloosahatchee Side" section, 1120×640). Hero renders the marked empty state; section figures render
  only when the file exists. No image sourced or installed by this build. Alt texts written with NO em
  dashes (per the page-19 lesson — alts land in dist once images install). Geo-tag: none on this page.

## Files
- `src/pages/north-fort-myers.astro`, `src/data/north-fort-myers-schema.json`, `qa/verify-north-fort-myers.py`,
  `qa/FINDINGS-north-fort-myers.md` — committed locally. Evidence: `qa/shots/north-fort-myers/`
  (nfm-1440-full.png + 11 slices, nfm-1440-top, nfm-390-top, nfm-320-top, nfm-390-menu, probe.json).
  Probe script `qa/probe-north-fort-myers.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-24 entry (plus pages 8–23 + Call-button
  rule + labels rule) still needs folding in after the integrator lands. The paste file stays untracked
  (parent batches paste files later). No other coordinator's files touched.

## Gates table — 24 pages now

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
| /cape-coral/ | 54 | 136 | 1 | 8==8 | 0/0 | 2 | 2 | 0 | exit 0 |
| /lehigh-acres/ | 56 | 135 | 1 | 8==8 | 0/0 | 1 | 2 | 0 | (building) |
| **/north-fort-myers/** | **55** | **144** | **1** | **8==8** | **0/0** | **1** | **2** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| north-fort-myers-floor.jpg | 640x360 | iCNdHRoCags @ f010 (t≈90) | An opened manufactured home floor with soaked yellow insulation, rotten decking and a new joist being fitted | INSTALL as-is |
| north-fort-myers-hero.jpg | 480x360 | iCNdHRoCags @ f002 (t≈10) | A man kneeling beside an opened rotten floor section in a manufactured home | INSTALL as-is |
| north-fort-myers-river.jpg | 480x273 | x2cECG1pOBg @ f004 (t≈15) | A man wading knee deep in floodwater on a street between mobile homes in North Fort Myers | INSTALL as-is |

## Images (full-res batch 2) — river figure installed, 2026-11-30 <!-- images-fullres-batch2 -->

`north-fort-myers-river.jpg` replaced 480x273 with a 1180x671 frame
(x2cECG1pOBg @ 0:20, 360p max, cloud-browser batch 2). Same scene as the
installed frame (man wading knee-deep between mobile homes). FOX 4 bug:
strong-red pixels x942-1156, y700-849; crop (0,0,1180,671) ends 18px above
the bug's top row (y=689). Side-by-side at display size confirmed the new
crop is genuinely better in the 1132px-wide figure slot — the installed
480x273 upscales 2.36x there, the new file displays near-native. Honest
caveat: the source is 360p, so the gain is display-size matching, NOT true
resolution. Alt unchanged. `width`/`height` on the img tag set from the real
size. Crop viewed at 100%. Verifier exit 0. Full batch-2 report:
`qa/FINDINGS-fullres-batch2.md`.

## Images (full-res batch 4) — hero installed, 2026-11-30 <!-- images-fullres-batch4 -->

`north-fort-myers-hero.jpg` replaced 480x360 with a 1035x776 full-res frame
(iCNdHRoCags @ 9s, 1080p, cloud-browser batch 4). Man kneeling beside an
opened rotten floor section in a manufactured home; window backlight at right.
The browser claimed a Straight Arrow channel watermark bottom-right — none
exists in the pixels at 100%. Alt unchanged. `width`/`height` on the img tag
set from the real size. Verifier exit 0. Full batch-4 report:
`qa/FINDINGS-fullres-batch4.md`.

## Images (full-res batch 10) — floor held, 2026-11-30 <!-- images-fullres-batch10 -->

`north-fort-myers-floor.jpg` HELD (640x360 stays). The new cloud-browser
frame @ 91s (iCNdHRoCags, 1080p) is the same moment as the installed file
but a giant out-of-focus bare arm dominates ~40% of the frame and hides
the floor. The installed wide shot shows the opened floor, soaked yellow
insulation, rotten decking and the new joist being fitted far more
clearly. Display-size side-by-side proves it
(`qa/images/stage-batch10/north-fort-myers-floor-side-by-side.jpg`).
Installed file stays; no re-capture needed (the installed photo is the
good wide view). Verifier exit 0. Full batch-10 report:
`qa/FINDINGS-fullres-batch10.md`.
