# FINDINGS — /lehigh-acres/ (page 23, SECOND AREA PAGE) — DONE + VERIFIED, LOCAL ONLY

**Verdict: READY.** Local only — nothing pushed, no other site touched.

## Gates

| Gate | Result |
|---|---|
| Verifier `qa/verify-lehigh-acres.py` | exit 0, FAILURES: none |
| Word-diff vs paste | SET 0/0, multiset removed 0 (page 1206 words vs paste 1182; inserted = repeats of paste words only: breadcrumb "Home" ×1, eyebrow, badge, buttons, "Call 239-356-3708" ×3) |
| H1 / title / meta | 1 / 56 chars / 135 chars, canonical `/lehigh-acres/` |
| FAQ | 8 visible == 8 schema, text == schema 8/8, all open, no `<details>`, no links in answers |
| Schema | == paste @graph verbatim (programmatic extraction, `src/data/lehigh-acres-schema.json`); WebPage name, NO description; Service NO description, serviceType kept exactly "Water damage restoration"; **areaServed is a single Place "Lehigh Acres" (NOT City, NOT 7 cities)** with containedInPlace AdministrativeArea "Lee County, Florida"; BreadcrumbList 3 items; no address node, no byline |
| Structure | H2 **7** (6 content + FAQ — NO closing H2), H3 16 (8 FAQ + 8 chrome); table 1 (what-leaked 3×5); numbered list 1 (three questions, 3 steps, renders 01–03); bullet lists 2 in `<main>` (services 11 + first-hour 5) |
| Overflow | scrollW == viewport at 1440/390/320, wide [] (table 344px inside `.table-wrap` at 320 — established pattern, not a defect) |
| Contrast | all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1) |
| Tap targets | all ≥44px — header 186×48, hero 277×56, closing 277×56, float 301×59 |
| Links | **ZERO internal body links** in `<main>` (only breadcrumb `/`); all 14 mentions plain text, none linked |
| Mobile menu | opens at 390 (verified + screenshot) |
| Screenshots | 10 desktop slices (8,744px) + 390 top + 320 top + 390 menu — all viewed with my own eyes, clean |
| Siblings re-run | commercial, floors, cabinets, water-heater-leak, slab-leak, first-hour-checklist, cost, insurance, cape-coral all exit 0 |

## Decisions applied (all from the paste / owner orders)

- **"Call-to-Action" heading is NOT rendered** — closing CTA is just the paragraph + Call button in the closing band, no heading above it (verified: `<h2>Call-to-Action</h2>` absent; H2 count is 7, not 8). The words are excluded from the word-diff with a documented exclusion (same kind as the "Intro" label on page 19).
- **KEYWORD PLAN not rendered** — Primary / Secondary / Tertiary are SEO metadata only (same as pages 15, 21, 22); the labels occur nowhere in the built page (verifier gate), and the SEO table + keyword plan are excluded from the word-diff by taking content from "## H1:".
- **FAQ heading is the single word "FAQ"** as pasted (NOT "Frequently Asked Questions").
- **Call-button-after-intro built in from the start**: intro is ONE paragraph in the HERO as the lede, hero-cta button directly after it (same as pages 1–6, 20, 21, 22); NO separate intro section, NO second intro-cta button (both gated).
- **Breadcrumb is 3 levels** (Home > Service Areas > Lehigh Acres). "Service Areas" stays PLAIN TEXT — the /areas/ page is not built yet (pending link, see below). Schema breadcrumb stays verbatim.
- **ZIP section is a PARAGRAPH, not a table** (unlike Cape Coral) — rendered as a paragraph, verified.
- **Step numbering correct**: steps render 01–03 (the shared `decimal-leading-zero` fix from page 19 holds).
- **"Septic backup cleanup in Lehigh Acres" stays plain text** — it names a service with NO page on this site; no link and no page invented for it.

## New handling — breadcrumb middle crumb + word-diff (read this)

Unlike Cape Coral, the Lehigh paste body does NOT contain the word "areas" (0x by the verifier's tokenizer; Cape Coral has it 1x in "living areas"). The breadcrumb middle item "Service Areas" is navigation chrome, not paste body content, so the page carries it as `<span data-chrome="true">Service Areas</span>` and the verifier's `MainText` parser is STACK-BASED (not the div/figure/section-only logic of the earlier verifiers) so a data-chrome SPAN is excluded from the word-diff without swallowing the rest of `<main>`. Gate: "breadcrumb middle crumb 'areas' excluded from page words". "Home" needs no exclusion: the paste body contains standalone "home" 4x, so it is a paste word.

## Own catches (fixed in-round)

1. **Invented intro line, caught before build**: my first draft added a paragraph to the Services section ("Every service below is named as it shows up in a Lehigh block home.") — that sentence is NOT in the paste. Removed before the first build; the section goes straight from H2 to bullets, as pasted.
2. **Verifier-side `<ul>` count**: the first run failed the bullet-list gate because raw HTML has 9 `<ul>` — 7 are Layout header/footer nav chrome. Fixed the gate to count `<ul>` inside `<main>` only (2: services 11 + first-hour 5). Page content was correct throughout.
3. **Dist race (known pattern, not a defect)**: the first `dist/` read after my build was wiped by a parallel rebuild (Cape Coral / page-24 builders in flight). Rebuilt 45s later, exit 0.

## Flags recorded (owner's call, not blockers)

- **Zero body links** — 14 mentions plain text (12 service names + "the insurance page" + "the first-hour checklist"). Link-free pages are now **SEVENTEEN, 166 mentions total** (per the parent's MEMORY entry).
- **No trust strip** (no trust line in paste, none invented); **no "At a glance" table** (none in paste).
- **PENDING LINK: breadcrumb "Service Areas" → /areas/** — plain text until the /areas/ page is built; connect it when that page lands (same as Cape Coral).

## Files (committed locally, 4 files)

- `src/pages/lehigh-acres.astro`
- `src/data/lehigh-acres-schema.json`
- `qa/verify-lehigh-acres.py`
- `qa/FINDINGS-lehigh-acres.md`

Evidence: `qa/shots/lehigh-acres/` (la-1440-full.png + 10 slices, la-1440-top, la-390-top, la-320-top, la-390-menu, probe.json).

## Not done / left for the parent

- **`qa/PROGRESS.md` NOT updated** — it is modified in the working tree by the image integrator (in-flight); editing risked clobbering their changes. The page-23 entry (plus pages 8–22 + Call-button rule + labels rule) still needs folding in after the integrator lands.
- Paste file + `qa/probe-lehigh-acres.py` left untracked (parent batches paste files later; probe is a helper).
- **Image slots defined, UNFILLED** — hero `lehigh-acres-hero.jpg` 880×660, well 1120×640, services 1120×640. **Slot total is now 71** (homepage 5 + 22 inner × 3). This is the follow-up the parent needs to send to the image integrator (same no-empty/YouTube/zero-mistake rules, NO geo-tags on this page). Alt texts were written with NO em dashes, per the page-19 lesson.
- I did not touch any other coordinator's files (cape-coral, north-fort-myers, image integrator all in flight).

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| lehigh-acres-hero.jpg | 384x288 | 9fTzXVIQDBY @ f008 (t≈70) | A blue well pressure tank and a water heater against a block wall with a presenter gesturing | INSTALL as-is |
| lehigh-acres-services.jpg | 640x306 | 0INQhLXmkCs @ f007 (t≈30) | Two orange air movers and a blue dehumidifier on a concrete slab floor with flood cut baseboards | INSTALL as-is |
| lehigh-acres-well.jpg | 640x288 | 9fTzXVIQDBY @ f013 (t≈120) | A pressure gauge, brass valves and blue PEX pipe with a hand turning a valve | INSTALL as-is |

## Images (full-res batch 1) — hero installed (watermark cropped out), 2026-11-30 <!-- images-fullres-batch1 -->

`lehigh-acres-hero.jpg` replaced 384x288 with an 880x660 full-res frame
(9fTzXVIQDBY @ 1:09, 1080p Premium, cloud-browser batch 1). Crop
(16,68,896,728); the "THE FAMILY Handyman" watermark (leftmost x=924) is
cleared by the right edge. The water heater is out of frame, so the alt drops
that clause: "A blue well pressure tank against a block wall with a presenter
gesturing". Disclosed: the small "Laurel McCullough Well Drilling, Inc." sign
on the control box and the "WELL-X-TROL" tank label are real equipment labels
in the scene (same class as the DRI-EAZ caveat). `width`/`height` on the img
tag set from the real size. Crop viewed at 100%: no watermark. Verifier exit 0.
Full batch-1 report: `qa/FINDINGS-fullres-batch1.md`.

## Images (full-res batch 5) — well + services figures installed, 2026-11-30 <!-- images-fullres-batch5 -->

Two figures installed from cloud-browser batch 5. `lehigh-acres-well.jpg`
replaced 640x288 with a 1474x663 full-res frame (9fTzXVIQDBY @ 125s, 1080p;
requested 120s was an electrical switch). Pressure gauge, brass valves, blue
PEX pipe, hand turning a valve. "THE FAMILY Handyman" watermark (grey-text
top row y=704) excluded by ending the crop at y=663 (crop (0,0,1474,663)).
`lehigh-acres-services.jpg` replaced 640x306 with a 1471x703 full-res frame
(0INQhLXmkCs @ 33s, 1080p). Two orange Ridgid air movers + blue LGR 2000
dehumidifier. The phone-number banner and "FLOOD DAMAGE PRO" logo are both
excluded by the crop (0,125,1471,828) — the first staged crop
(0,100,1474,805) CAUGHT the logo at its top-right corner, proving the
white-text detector's y=79 was wrong; restaged to start y=125 and re-verified
at 100%. The LGR 2000 label sits at the top edge, slightly cut — same as the
installed file. `width`/`height` on both img tags set from the real sizes.
Verifier exit 0. Full batch-5 report: `qa/FINDINGS-fullres-batch5.md`.
