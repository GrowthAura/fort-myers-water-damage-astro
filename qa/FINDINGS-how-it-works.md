# FINDINGS — /how-it-works/ (page 29, guide page)

**Verdict: READY.** Verifier `qa/verify-how-it-works.py` exits 0 — **76 PASS, 0 FAIL**. Playwright probe on own port :8914: overflow 0 at 1440/390/320, tap targets ≥44px, mobile menu opens, screenshots viewed with my own eyes (10 desktop slices + 390 top + 390 menu + 320 top).

## Source
Paste: `paste-how-it-works-2026-11-30.md` (read fully, header notes first). Title 57, meta 138, H1 "Water Damage Restoration Process in Fort Myers, FL: From First Call to Dry Readings", FAQ 8==8.

## Gates (verifier exit 0)
- Word-diff SET inserted 0 / SET removed 0 / MULTISET removed 0; multiset inserted are repeats only (breadcrumb "Home" 1x, H1 words, Call buttons, phone 3x). Page words 1131, paste words 1106.
- H1=1 (581×403 at 1440), H2=7 (6 content + FAQ; NO closing H2), H3=16 (8 FAQ + 8 chrome).
- FAQ 8 visible == 8 schema, text == schema 8/8, no `<details>` accordion anywhere, no links inside FAQ answers.
- Schema == paste @graph verbatim (programmatic extraction to `src/data/how-it-works-schema.json`; never hand-transcribed). Nodes WebPage / BreadcrumbList / FAQPage — **NO Service node** (as pasted, none added). WebPage HAS name, NO description (as pasted). BreadcrumbList TWO items (Home > Water Damage Restoration Process in Fort Myers, FL). FAQPage isPartOf #webpage. 1 JSON-LD block, 0 parse errors.
- Tables 2 (9 steps 3×9 + dry-in-place 3×3). **Numbered lists 0 — the 9 steps are a TABLE, not a numbered list.** Bullet lists 3 in main (three-kinds 3 + who-fixes-what 3 + jobs 3).
- Contrast ≥4.5:1 on all 11 measured pairs (H2 #14532D 8.36:1 paper / 9.11:1 white; H3 #93380E 6.85:1 / 7.47:1).
- Links: all internal hrefs in the known route set; 0 self-links in main; **ZERO internal body links in main except breadcrumb Home "/"**; all 7 mentions present as plain text, none linked.
- 0 em/en dashes in dist page; no byline ("sheza" 0), no "page tags", no date line "nov 30, 2026".
- Footer address exactly once (3560 Work Dr, Fort Myers, FL 33916, USA). Address NOT in schema (lives on homepage #org only).
- Probe: 1440 scrollW 1440 wide [] ; 390 scrollW 390 wide [] ; menu opens true; 320 scrollW 320, tables 377/353px inside .table-wrap swipe containers (established pattern, not a defect). Tap targets: header 186×48, hero 277×56, closing 277×56, float 301×59 — all ≥44px.
- Probe server :8914 killed by PID after the run, confirmed down (000). Parent preview :8901 untouched.

## Structure decisions (as pasted / as ordered)
- ONE intro paragraph — lives in the HERO as the lede, hero-cta Call button ("Call 239-356-3708", tel:+12393563708) directly after it. This satisfies the owner's Call-button-after-intro rule (02:54 PKT); NO separate intro section, NO second intro-cta button. Verifier gates the btn-call directly after the lede (intro-cta count 0, hero-cta present).
- NO trust strip — the paste has no trust line ("Answered 24/7 · Moisture readings logged" does NOT appear); nothing invented. Flagged (same as the other trust-less pages).
- NO "At a glance" table — none in the paste; nothing invented.
- Closing CTA heading "Call-to-Action" NOT rendered (owner's standing labels rule 03:13 PKT). Closing CTA is JUST the paragraph inside the closing band + Call button, NO heading, NO separate "Call 239-356-3708 · Answered 24/7..." closing line (none in the paste).
- FAQ heading is the single word "FAQ" (NOT "Frequently Asked Questions") — as pasted.
- TWO SUB-LABELS inside the first H2 section — "The three kinds of water" and "Dry in Place or Take Out? The Water Source Decides" — rendered as **bold labels** (`<p><strong>…</strong></p>`), NOT heading tags, following the "At a glance" precedent and pages 26/27. The paste file marks them in markdown bold with a save-time annotation "(bold label, not a heading — see header note)"; the verifier strips `*` in tokens and strips the annotation by regex so its words never enter expected words (estero precedent).
- Breadcrumb TWO items only (Home link, current plain). NO "Service Areas" crumb — this is a guide page, not an area page.
- KEYWORD PLAN (Primary / Secondary / Tertiary) — SEO metadata only, NOT rendered, NOT in schema, words excluded from the word-diff (documented). All three phrases gated absent as contiguous phrases: none occurs in the body — the H1/H2 say "Process in Fort Myers" / "Drying Process in Fort Myers", so the "in" breaks the contiguous phrase in each case (unlike the areas page, whose tertiary phrase occurs in body copy).
- STRAY "I" LINE — paste artifact: the paste as received had a lone "I" on its own line between the keyword plan and the intro (a clipped "Intro" label, compare page 19). The saved paste file contains NO line == "I" — the artifact was already excluded at save time, so the exclusion is vacuous in the build. Verifier gates it (fails loudly if a re-save re-introduces it). If the owner says the "I" meant something else, it can be restored — the parent has flagged it to him.
- BREADCRUMB WORD-DIFF: NO exclusion needed — the paste body contains standalone "home" 1x in content tokens ("How do you know when a home is dry?") by the verifier's tokenizer, so every breadcrumb word is a paste word. (The brief's "6x" count included the header notes; the content-only count is 1 — either way ≥1, gate confirmed.)
- VERIFIER METHOD NOTE — NO numbered-list strip on this page (unlike the other verifiers): this page has NO numbered lists, and the step digits ("1. The call" … "9. Rebuild") are TABLE CELL content, not list markers. Stripping `^\d+\.` would delete real paste words from expected and fake a SET insertion. The digits stay in expected and in the table cells.

## Links — 7 mentions, all PLAIN TEXT (owner's call pending)
Counted FROM THIS paste file only (grep-verified; no phrase carried over from another page's paste — the Cape Coral catch):
1. the insurance page → /insurance/
2. the first-hour checklist → /first-hour-checklist/
3. the service areas page → /areas/
4. Emergency water removal → /water-removal/ (also occurs in the steps intro, step 4 and FAQ 4 as prose — plain text too, covered by the same 0-links gate)
5. Structural drying → /drying/
6. Sewage cleanup → /sewage-cleanup/
7. flood cleanup → /flood-cleanup/
Links scope becomes **23 pages / 232 mentions** once this page is counted (was 22 pages / 225 mentions through page 28).

## Images — 3 slots defined, UNFILLED (for the image coordinator)
- `how-it-works-hero.jpg` 880×660 — hero, alt "Water damage drying process in Fort Myers, FL" (hyphen-only, no em dashes).
- `how-it-works-steps.jpg` 1120×640 — first H2 section figure, alt "Nine-step water damage drying process in Fort Myers".
- `how-it-works-readings.jpg` 1120×640 — "What a Daily Reading Looks Like" section figure, alt "Daily moisture readings during structural drying in Fort Myers".
- NO geo-tags on this page (sitewide rule: exactly 5 total, all on homepage). Attribute trap: img width/height attributes must be updated to each file's REAL pixel size at install (flood-storm lesson). Alt texts written with hyphens only.

## Screenshots viewed (own eyes)
10 desktop slices (1440×8713 full page): hero + breadcrumb + H1 + lede + Call button + empty hero slot + badge; wave divider; steps table rows 1–9; three-kinds bullets + dry-in-place table; daily reading + humidity + who-fixes-what + jobs + after-a-hurricane sections; FAQ 8 all open (H3 in distinct rust #93380E); closing CTA paragraph + Call button (no heading); footer 4 cols + address once + copyright. 390 top: header + hamburger, breadcrumb wraps to 2 lines, H1 clean, lede, hero Call button. 390 menu: opens, all service links. 320 top: breadcrumb wraps to 3 lines, H1 clean, no overflow. Notes: the floating call pill overlaps the hero-cta button / H1 tail in the fixed viewport screenshots only (fixed-position pill, by design — both buttons are real and reachable on scroll); the FAQ section and the "After a Hurricane" section sit on the same paper background (alternating-section parity: 6 content sections + FAQ = 7 sections — same even-count adjacency as pages 16/17/18; H2s separate them, no change made).

## Files
- `src/pages/how-it-works.astro` (modeled on `src/pages/areas.astro`, uses `src/layouts/Layout.astro`)
- `src/data/how-it-works-schema.json` (programmatic extraction from the paste)
- `qa/verify-how-it-works.py` (exit 0, 76 PASS, 0 FAIL)
- `qa/FINDINGS-how-it-works.md` (this file)
- `qa/probe-how-it-works.py` (own-port probe helper, untracked — same as the other pages' probe scripts)
- `qa/shots/how-it-works/` (hw-1440-full.png + hw-slice-01..10.png + hw-390-top.png + hw-390-menu.png + hw-320-top.png + probe.json)

## Not touched
- PROGRESS.md NOT updated: it is modified in the working tree by the image integrator's in-flight edits — left alone to avoid clobbering (per brief). The page-29 entry still needs folding in after the integrator lands.
- No other page's files touched (pages 25/26/27/30/31 in flight under their own coordinators; index.astro modified by the integrator — untouched).
- Paste file `paste-how-it-works-2026-11-30.md` left untracked for the later batch-commit tidy-up.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| how-it-works-hero.jpg | 480x360 | GUecuymrTVM @ f018 (t≈170) | A technician crouching at a hallway wall taking a moisture reading with a dehumidifier at the right | INSTALL as-is |
| how-it-works-readings.jpg | 640x360 | XEG6wl3htec @ f007 (t≈60) | A hand holding a yellow and black pin moisture meter against a wall at the baseboard, the screen reading 8.0 | INSTALL as-is |
| how-it-works-steps.jpg | 640x360 | ANsiGdDGyT8 @ f010 (t≈45) | A teal injection drying machine with yellow hoses connected to floor drying mats on a wet floor | INSTALL as-is |

## Images (full-res batch 4) — hero installed, 2026-11-30 <!-- images-fullres-batch4 -->

`how-it-works-hero.jpg` replaced 480x360 with a 1035x776 full-res frame
(GUecuymrTVM @ 184s, 2160p 4K, cloud-browser batch 4). Requested 170s shows
only the dehumidifier/meter close-up without the technician; 184s is the same
sequence WITH him. ALT CORRECTED: no moisture meter is visible in frame —
the technician crouches at a hallway wall, hand flat on the wall, with a blue
dehumidifier at the right. Disclosure: RCR branding on the cap + dehumidifier
(same class as the TRAMEX/Dri-Eaz equipment labels). `width`/`height` on the
img tag set from the real size. Verifier exit 0. Full batch-4 report:
`qa/FINDINGS-fullres-batch4.md`.

## Images (full-res batch 9) — readings + steps installed, 2026-11-30 <!-- images-fullres-batch9 -->

`how-it-works-readings.jpg` replaced 640x360 with a 1351x760 full-res
frame (XEG6wl3htec @ 65s, 720p max, cloud-browser batch 9). Hand holding
a yellow/black General pin moisture meter against a wall at the baseboard,
screen reading 8.0% (at exact 1:00 it read 33.0%); man's head blurred in
the right background. The HouseCalls watermark bottom-right in the full
frame is NOT in the crop (corner viewed at 100%). "GENERAL" on the meter
is in-scene equipment branding. `how-it-works-steps.jpg` replaced 640x360
with a 1351x760 full-res frame (ANsiGdDGyT8 @ 47s, 1080p). Teal
injection-drying machine, yellow hoses to three clear floor-drying mats,
wet grey floor, man's legs left; the installed file is hazy/washed-out by
comparison. Both alts unchanged. `width`/`height` on the img tags set from
the real sizes. Display-size side-by-sides prove both
(`qa/images/stage-batch9/how-it-works-readings-side-by-side.jpg`,
`qa/images/stage-batch9/how-it-works-steps-side-by-side.jpg`). Verifier
exit 0. Full batch-9 report: `qa/FINDINGS-fullres-batch9.md`.
