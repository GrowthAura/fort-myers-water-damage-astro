# FINDINGS — /bonita-springs/ (page 27, SIXTH AREA PAGE) — 2026-11-30 ~03:40 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/bonita-springs.astro`, `src/data/bonita-springs-schema.json`,
`qa/verify-bonita-springs.py`, `qa/FINDINGS-bonita-springs.md`.
Build is 28 pages (dist/ also holds the sibling coordinators' /areas/, /estero/ and /fort-myers-beach/ pages, landed during this build).

## Source
`paste-bonita-springs-2026-11-30.md`, read fully (header notes first). Title "Water Damage Restoration
in Bonita Springs, FL | 24/7" (**53** chars), meta 113, H1 "Water Damage Restoration in Bonita Springs,
FL: River Flooding, Condos and Seasonal Homes", canonical /bonita-springs/, breadcrumb visible (3 levels — see
below).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly after it — same as
  pages 1–6, 20, 21, 22, 23, 24, 25 and 26; NO separate intro section, NO second intro-cta button) + 6 content H2s +
  FAQ H2 = **7 H2s** (NO closing H2 — see the "Call-to-Action" label note below); H3 **16** (8 FAQ +
  8 chrome); table **1** (what-the-water-touched 2×4); numbered list **1** (when-is-it-safe, 3 steps,
  renders 01–03); bullet lists **2** (services 9 bullets, first-hour 4 bullets).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/bonita-springs-schema.json`, no hand transcription, per the page-11 lesson). WebPage **HAS
  "name" but NO "description"** — no description added. Service **NO "description"** (has url), **NO
  mainEntityOfPage** — nothing added; serviceType kept exactly as pasted: "Water damage
  restoration". FAQPage keeps `isPartOf` #webpage. **areaServed is a SINGLE OBJECT, not an array of
  7 cities:** City "Bonita Springs" with containedInPlace AdministrativeArea "Lee County, Florida" —
  kept exactly as pasted; the verifier gates on that, not "7 cities". **BreadcrumbList has THREE
  items:** Home (/) > Service Areas (/areas/) > Water Damage Restoration in Bonita Springs, FL
  (/bonita-springs/) — schema verbatim. No address node, no byline, no geo-tags.
- Date line (no name) STRIPPED per the standing byline rule — verified absent from the saved file
  (grep 0 hits) and from the built page (verifier gate: no "nov 30, 2026" anywhere). There was NO
  page-tags header on this paste — nothing else to strip.
- KEYWORD PLAN (Primary / Secondary / Tertiary) at the top of the paste is SEO METADATA ONLY — NOT
  rendered, NOT in schema, words EXCLUDED from the word-diff (documented in the verifier, same as
  the keyword plan on pages 15, 21, 22, 23, 24, 25 and 26). The labels "Primary keyword" /
  "Secondary keyword" / "Tertiary keyword" occur nowhere in the built page (verifier gate), and
  none of the three keyword phrases occurs as a contiguous phrase either.
- FAQ heading is the single word **"FAQ"** as pasted (NOT "Frequently Asked Questions") — render as pasted.
- ZIP section is a **PARAGRAPH, not a table** (like Lehigh Acres, North Fort Myers, Fort Myers Beach
  and Estero) — "34134 and 34135, from the coast and Bonita Bay to neighborhoods along the Imperial
  River." — rendered as a paragraph, verified (tables == 1).
- **NEW on this page — "Why the river keeps rising after the rain stops" sub-label:** inside the
  first H2 section, after the 3 numbered steps, the paste has that standalone line followed by its
  paragraph. Rendered as a **BOLD LABEL** (`<p><strong>...</strong></p>`), NOT a heading tag —
  following the "At a glance" precedent on pages 9–11 and the "Coach home" label on page 26; the
  paste gives no heading marker. The parenthetical file note after the line in the paste
  ("(bold label, not a heading — see header note)") is NOT copy and is stripped in the verifier's
  expected words (documented in `qa/verify-bonita-springs.py`). Verifier gates the label's presence
  and its non-heading status.
- This paste HAS a "## H1:" section heading — the H1 words come from it, so no table-derived H1
  addition was needed in the verifier.

## Verifier — `qa/verify-bonita-springs.py` exit 0, ALL PASS
(75 PASS; sibling verifiers cape-coral + insurance + cost + commercial + first-hour-checklist +
lehigh-acres + north-fort-myers also re-run exit 0):
page words 926 vs paste 900; word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste
words only: breadcrumb "Home" ×1, "Service Areas" ×1, H1 words, buttons, "Call 239-356-3708" ×3);
0 em/en dashes; FAQ 8 visible == 8 schema, text == schema 8/8, no `<details>`, no links in FAQ
answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).

## Own catches (fixed in-round)
1. **`pkill -f` self-kill (my own repeat of the AGENTS.md trap):** after the probe's 320 step I ran
   `pkill -f 'http.server 8912'` to stop my probe server — the pattern matched my own exec shell's
   command line and SIGTERMed my own session before the screenshot-slicing ran. No harm: the probe
   results were already printed (1440/390/menu) and the 320 result was saved in probe320.json; the
   server died with the session (port free on re-check). Slicing + probe.json were redone in a fresh
   exec. RULE (again): never kill by pattern — kill by verified PID.
2. **Probe server died mid-run (first attempt):** the first probe run lost its `python3 -m http.server`
   (subshell-backgrounded) between the 390-menu and 320 steps (ERR_CONNECTION_REFUSED). 1440, tap
   targets, 390 and menu results were already captured; only the 320 step was re-run, against a
   `setsid nohup` server that survived. Nothing was re-measured twice and no result was fabricated:
   probe.json was assembled from the printed 1440/390/menu values plus probe320.json.
3. **"1 FAIL" in the sibling re-run summary was a grep artifact:** `grep -c FAIL` counts the
   "FAILURES: none" summary line. Verified by grepping the logs: the only FAIL line in each sibling
   log is "FAILURES: none"; all 7 siblings exit 0.

## Playwright probe — ALL PASS (own server :8912 serving dist/, port free after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the one table measures 270px
inside its `.table-wrap` swipe container — page scrollW stays 320, same pattern as
commercial/cabinets/first-hour-checklist/insurance/cape-coral/lehigh-acres, not a defect. Real tap
targets ≥44px (header Call 186×48, hero 277×56, closing 277×56, float-call 301×59). Mobile menu
opens at 390 (verified True + screenshot). H1 581×403 at 1440.

## Screenshots viewed with my own eyes
Desktop full in 9 true PIL slices, 8,179px tall; 390 top, 320 top, 390 menu: hero (3-level breadcrumb
— Home link white, "Service Areas" plain muted, current plain wrapping to 2 lines; eyebrow; H1 wraps
cleanly to 6 lines, accent on "in Bonita Springs, FL", phone tel-linked in lede, hero Call button +
"Answered 24/7." note, hero-photo empty state + badge), steps 01–03 with bold leads, bold sub-label
"Why the river keeps rising after the rain stops" + paragraph, what-the-water-touched table (all 4
rows), flood-policy paragraph, services bullets (all 9), ZIP paragraph (34134 and 34135), away-for-
the-summer paragraph, utilities paragraph, first-hour bullets (all 4), FAQ 8 all open ("FAQ" heading,
H3 in the distinct color), closing CTA (paragraph only, centered, + Call button — NO "Call-to-Action"
heading, per the owner's order), footer 4 cols (address once), "Areas We Serve" footer list now
includes Bonita Springs (shared Layout chrome), bottom copyright line. **Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour,
same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 12 mentions
   were left PLAIN TEXT per the standing rule — each grep-verified 1 hit in THIS paste file only
   (the Cape Coral builder's catch: do NOT carry over a phrase from another page's paste): the 10
   service names in "Water Damage Services in Bonita Springs" (Imperial River flooding cleanup
   /flood-cleanup/, Coastal condo water damage /condo-leak/, Seasonal home water damage
   /vacant-home/, AC leak cleanup /ac-leak/, Water heater leak cleanup /water-heater-leak/, Water
   damaged floor repair /floors/, Emergency water removal /water-removal/, structural drying
   /drying/, Sewage cleanup /sewage-cleanup/, Burst pipe cleanup /burst-pipe/), "the insurance
   page" (/insurance/), "the first-hour checklist" (/first-hour-checklist/). Verifier gate enforces
   it: the only internal href inside `<main>` is `/` (breadcrumb Home). Same pending owner decision
   as the twenty earlier link-free pages — the link-free pages are now **TWENTY-ONE, 212 mentions
   total** (200 through page 26 per the parent's MEMORY entries + 12 here).
2. **PENDING LINK — breadcrumb "Service Areas" is PLAIN TEXT, not a link.** The visible breadcrumb
   renders all three levels, but the /areas/ page is NOT built yet in this rebuild, so "Service
   Areas" stays plain until that page is built (a target with no page yet stays plain, per the
   standing rule). When /areas/ is built, connect it here. The schema breadcrumb stays verbatim (it
   is schema, not a visible link). (The shared footer chrome also links "All Service Areas" to
   /areas/ — same layout as every other page, not something this page introduced.)
3. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as commercial/cabinets/floors/appliance-leak/cost/insurance/cape-coral/
   lehigh-acres/north-fort-myers/fort-myers-beach/estero). Hero still carries the Call button +
   "Answered 24/7." note + badge.
4. **NO "At a glance" table** — none in the paste, none invented.
5. **"Call-to-Action" heading NOT rendered** — per the owner's order 2026-11-30 ~03:13 PKT ("esi intro
   ctr final ct esi cheezye jo hisa na ho nikal do simple"): paste-structure labels are NOT content.
   The closing CTA is JUST the paragraph inside the closing band with the Call button — NO
   "Call-to-Action" heading above it, and NO separate "Call 239-356-3708 · Answered 24/7..." closing
   line. The words "Call-to-Action" are excluded from the word-diff (documented in the verifier), and
   there is NO closing H2 on this page (H2 count is 7, not 8).
6. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /bonita-springs/: the intro is ONE paragraph and lives
   in the HERO as the lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6, 20, 21, 22, 23, 24, 25 and 26. NO separate intro section and
   NO second intro-cta button (verifier gates both: hero block has the btn-call after the lede;
   "intro-cta" occurs nowhere).

## Verifier note — breadcrumb words ARE paste words here
The paste body DOES contain standalone "home" (7x by the verifier's tokenizer), "service" (2x) and
"areas" (2x), so every breadcrumb word ("Home", "Service Areas", "Water Damage Restoration in
Bonita Springs, FL") is a paste word and NO breadcrumb exclusion is needed — like Cape Coral,
unlike Lehigh Acres (where "areas" was 0x and the middle crumb needed data-chrome). The middle
crumb is therefore a plain `<span>`, no data-chrome. Documented in `qa/verify-bonita-springs.py`
and in the page source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `bonita-springs-hero.jpg` (hero, 880×660),
  `bonita-springs-river.jpg` ("Imperial River Flooding..." section, 1120×640),
  `bonita-springs-services.jpg` ("Water Damage Services in Bonita Springs" section, 1120×640). Hero renders
  the marked empty state; section figures render only when the file exists. No image sourced or
  installed by this build. Alt texts written with NO em dashes (per the page-19 lesson — alts land in
  dist once images install). Geo-tag: none on this page.
- **Slot total is now 83** (homepage 5 + 26 inner × 3). This is the follow-up the parent needs to
  send to the image integrator (same no-empty/YouTube/zero-mistake rules, NO geo-tags on this page).

## Files
- `src/pages/bonita-springs.astro`, `src/data/bonita-springs-schema.json`, `qa/verify-bonita-springs.py`,
  `qa/FINDINGS-bonita-springs.md` — committed locally. Evidence: `qa/shots/bonita-springs/` (bs-1440-full.png +
  9 slices, bs-1440-top, bs-390-top, bs-320-top, bs-390-menu, probe.json + probe320.json). Probe scripts
  `qa/probe-bonita-springs.py` + `/tmp/bs-probe320.py` left uncommitted (helpers).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-27 entry (plus pages 8–26 + Call-button
  rule + labels rule) still needs folding in after the integrator lands. The paste file stays untracked
  (parent batches paste files later). No other coordinator's files touched (estero, fort-myers-beach,
  areas and the image integrator all in flight; my build saw 28 pages).

## Gates table — 28 pages now

| Page | Title | Meta | H1 | FAQ vis==schema | Word-diff SET | Tables | Lists | Body links | Verifier |
|---|---|---|---|---|---|---|---|---|---|
| / (home) | 58 | 150 | 1 | 8==8 | 0/0 | 3 | — | 26 | exit 0 |
| /water-removal/ | 57 | 150 | 1 | 11==11 | 0/0 | 3 | 5 steps | 18 | exit 0 |
| /drying/ | 57 | 139 | 1 | 10==10 | 0/0 | 3 | 2 | 11 | exit 0 |
| /sewage-cleanup/ | 56 | 135 | 1 | 14==14 | 0/0 | 3 | 3 | 6 | exit 0 |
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
| /appliance-leak/ | 60 | 146 | 1 | 10==10 | 0/0 | 2 | 2 | 0 | exit 0 |
| /floors/ | 56 | 149 | 1 | 10==10 | 0/0 | 2 | 2 | 0 | exit 0 |
| /cabinets/ | 59 | 154 | 1 | 10==10 | 0/0 | 2 | 1 | 0 | exit 0 |
| /commercial/ | 60 | 152 | 1 | 10==10 | 0/0 | 2 | 2 | 0 | exit 0 |
| /first-hour-checklist/ | 60 | 155 | 1 | 10==10 | 0/0 | 2 | 1 | 0 | exit 0 |
| /cost/ | 58 | 151 | 1 | 10==10 | 0/0 | 2 | 1 | 0 | exit 0 |
| /insurance/ | 58 | 147 | 1 | 10==10 | 0/0 | 2 | 2 | 0 | exit 0 |
| /cape-coral/ | 54 | 136 | 1 | 8==8 | 0/0 | 2 | 2 | 0 | exit 0 |
| /lehigh-acres/ | 56 | 135 | 1 | 8==8 | 0/0 | 1 | 2 | 0 | exit 0 |
| /north-fort-myers/ | 55 | 144 | 1 | 8==8 | 0/0 | 1 | 2 | 0 | exit 0 |
| /fort-myers-beach/ | 55 | 119 | 1 | 8==8 | — | — | — | — | (sibling coordinator) |
| /estero/ | 50 | 134 | 1 | 8==8 | — | — | — | — | (sibling coordinator) |
| /areas/ | 60 | 140 | 1 | 8==8 | — | — | — | — | (sibling coordinator) |
| **/bonita-springs/** | **53** | **113** | **1** | **8==8** | **0/0** | **1** | **2** | **0** | **exit 0** |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| bonita-springs-hero.jpg | 480x360 | h-YUmmO8ZFs @ f002 (t≈10) | A Bonita Springs home surrounded by floodwater with water reaching the walls and boarded windows | INSTALL as-is |
| bonita-springs-river.jpg | 499x360 | h-YUmmO8ZFs @ f007 (t≈60) | A woman in waders photographing a flooded street with blue dumpsters floating | INSTALL as-is |
| bonita-springs-services.jpg | 550x282 | 22nuvW5z1tQ @ f006 (t≈25) | A living room being dried with furniture in plastic sheeting, a worker with a blue air mover and a stained ceiling above | INSTALL, extra crop at install: bottom +2% to clear caption-bar strip; re-viewed clean (see INSTALL-VERDICTS.md) |

## Images (full-res pilot) — ILLUSTRATION installed 2026-11-30, local only <!-- images-fullres-pilot -->

This slot now holds an ILLUSTRATION, not a photo — per the owner's order (2026-11-30 ~05:37 PKT: "jo nahi mili waha koi esi bana kr laga do like 3d type"). The round-2 photo fallback (480x360, h-YUmmO8ZFs @ 0:10) was HELD, not installed as a full-res frame: the cloud-browser capture at 0:10 is 360p, blurry and washed out, with AP watermarks burned in top-right (large) and bottom-right (small), both legible — verified by viewed pixels; no sharper frame exists in that scene. The illustration (flat-3D / colouring-book style, generated 1920x1280, centre-cropped to 4:3 and resized to 960x720) shows the same scene: a Florida-style white home with boarded windows, floodwater reaching the walls, palm trees. Viewed at 100%: clean, no text anywhere. Metadata: the generated source carried no EXIF at all; the installed file has ImageDescription "fortmyerswaterdamagerestoration.us" only, no GPS, no XMP (asserted). Alt unchanged (it describes the depicted scene); img tag width/height set from the real file size (960x720). Verifier exit 0; overflow 0 at 1440/390/320; image loads (naturalWidth 960). Install script: `qa/images/install-illustrations.py`. Full pilot report: `qa/FINDINGS-fullres-pilot.md`.

## Images (full-res batch 2) — services figure installed (crop B), 2026-11-30 <!-- images-fullres-batch2 -->

`bonita-springs-services.jpg` replaced 550x282 with a 917x470 full-res frame
(22nuvW5z1tQ @ 0:30, 1080p, cloud-browser batch 2). The browser rejected
this video (blue banner + BROOKLYN logo throughout). Measured rows: banner
top row y=597, logo bottom y~110-114; clean band y=115..596. Two clean
crops were staged and both viewed at 100%: A (left side, no worker, a sliver
of the worker's arm at the right edge) and B (288,120,1205,590) — **B
installed**: the worker fully in frame, crouching over the blue air mover,
+ window + bucket + sheeted furniture. Cursor (1214,458)-(1221,469) excluded
by B's right edge (1205, 9px margin). The stained ceiling is above y=120,
out of frame, so the alt is CORRECTED to "A living room being dried with a
worker and a blue air mover, furniture in plastic sheeting" (ceiling clause
dropped). Place caveat stands: this is the same Brooklyn video as the
round-2 file; the banner is gone, the place is still Brooklyn, not Bonita
Springs. `width`/`height` on the img tag set from the real size. Verifier
exit 0. Full batch-2 report: `qa/FINDINGS-fullres-batch2.md`.

## Images (full-res batch 5) — river figure HELD, 2026-11-30 <!-- images-fullres-batch5 -->

`bonita-springs-river.jpg` HELD (installed 499x360 file stays). The
batch-5 cloud-browser frame (h-YUmmO8ZFs @ 64s) is the same moment from the
same 360p-max video — the browser screenshot is an upscale of a 640x360
frame, so a crop from it has LESS effective detail (~460x360) than the
installed file. Display-size side-by-side
(`qa/images/stage-batch5/bonita-river-side-by-side.jpg`, 1132x817) proves no
genuine gain; the new crop's framing is also slightly tighter on the woman.
The AP watermark top-right (left edge x=1161, measured) would have needed a
crop anyway. This slot needs a different (higher-res) video, not another
capture from h-YUmmO8ZFs. Full batch-5 report:
`qa/FINDINGS-fullres-batch5.md`.

## Images (illustration round 3) — river figure ILLUSTRATION installed, 2026-11-30 <!-- images-illustration-round3 -->

`bonita-springs-river.jpg` 499x360 (round-2 frame, h-YUmmO8ZFs 360p max)
replaced with a 1200x866 flat-3D ILLUSTRATION (NOT a photo), honestly
labelled as an illustration in the ledger and in
`qa/FINDINGS-illustration-bonita-springs-river.md`. Hunt-research round 3
found NO plausible YouTube video for this scene after 4 search rounds — it
exists only on Facebook/Instagram reels, which the capture pipeline
excludes — so per the owner's standing order (slots with NO good real frame
get a 3D illustration), one was generated (1920x1280), centre-cropped to the
exact 499/360 ratio and LANCZOS resized to 1200x866, JPG q85. Viewed at
100%: a woman in waders, seen from behind, holding a camera up and
photographing the scene, with two blue dumpsters floating in the brown
floodwater behind her; flooded residential street, single-story homes, palm
trees, overcast sky. No text, no logos, no phone, no legible plates; hands
natural on the camera, face not visible. The right palm tree is slightly cut
at the frame edge (acceptable framing, same class as areas-permits' cut palm);
faint hills on the distant horizon (the setting otherwise reads flat
Florida). Alt UNCHANGED — the illustration shows exactly what the alt
claims. EXIF ImageDescription only, NO GPS, NO XMP (fresh PIL save strips
all source metadata). Probe FAILURES: none (overflow 0 at 1440/390/320;
figure loads at natural 1200x866, displays 1130x815 @1440 and 342x247 @390,
exact ratio, no distortion). Verifier exit 0. NOTE: this is the river figure
only — the bonita-springs HERO (Brooklyn place caveat) is untouched.
