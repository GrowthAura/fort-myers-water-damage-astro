# FINDINGS — /water-heater-leak/ (page 14)

Page 14 of the Fort Myers Astro rebuild, built from `paste-water-heater-leak-2026-11-30.md`.
Local only. No push, no GitHub, no Cloudflare, no DNS change.

## Verdict: READY

`qa/verify-water-heater-leak.py` exits 0 (all gates PASS, first run). Desktop full-page
screenshot (1440×12448) sliced into 14 true 900px chunks and viewed with my own
eyes, all 14 clean. Mobile 390/320 tops + 390 menu viewed, all clean.

## Gates

| Gate | Result |
|---|---|
| Word-diff vs paste | SET inserted 0, SET removed 0, MULTISET removed 0; inserted are repeats of paste words only (eyebrow, breadcrumb current, hero badge/note, call buttons) |
| H1 | 1 — "Water Heater Leak Cleanup in Fort Myers, FL" (581×202 at 1440, 3 lines) |
| H2 | 9 (8 content + FAQ, no closing heading) |
| H3 | 18 (10 FAQ + 8 chrome) |
| Title | 57 chars — "Water Heater Leak Cleanup in Fort Myers, FL \| 24/7 Drying" |
| Meta | 152 chars |
| FAQ visible == schema | 10 == 10, text == schema 10/10, always open (no `<details>` anywhere) |
| JSON-LD | 1 block, 0 parse errors, == paste @graph verbatim |
| Tables | 3 (tank-sits 3×4, why-leaks 3×4, damaged 2×9) |
| Numbered lists | 2 (stop-it 7, drying 6) |
| Overflow | 0 at 1440 (scrollW 1440), 0 at 390 (scrollW 390), 0 at 320 (scrollW 320) |
| Contrast | H2 #14532D 8.36:1 paper / 9.11:1 white; H3 #93380E 6.85:1 / 7.47:1; all 11 measured pairs ≥4.5:1 |
| Tap targets | header 186×48, hero 277×56, closing 277×56, float 301×59 (all ≥44px) |
| Mobile menu | opens at 390 (class "open" confirmed + screenshot) |
| Broken / self links | 0; all internal hrefs in known route set |
| No byline | this paste arrived with NO date/byline line and NO page-tags header — nothing to strip; "sheza" and "page tags" occur nowhere in dist |
| No em/en dashes | 0 in dist |
| Footer address | "3560 Work Dr, Fort Myers, FL 33916, USA" exactly once (footer, per owner order) |
| Breadcrumb | visible, Home link + current item plain (not a link) |

## Schema — paste is the authority, verbatim

- Extracted PROGRAMMATICALLY from the paste file (json.loads of the pasted
  @graph, written to `src/data/water-heater-leak-schema.json`) — never hand-transcribed,
  per the page-11 lesson.
- WebPage HAS "name" but NO "description" — kept exactly as pasted, nothing added.
- Service has NO "description" and NO "mainEntityOfPage" — kept exactly as pasted.
  Service DOES keep "url" (as pasted) and references homepage #org as provider.
- FAQPage isPartOf #webpage, 10 Q&As. BreadcrumbList has "item" on both ListItems.
- areaServed: all 7 cities incl. Fort Myers Beach.
- No address node, no byline, no geo-tags on this page (sitewide rule: exactly 5
  geo-tagged images overall, all on homepage).

## Paste-fidelity notes (verified, not defects)

- NO trust strip: this paste carries NO trust line at all, so the page has no
  trust-strip section — nothing invented (same as flood-cleanup/slab-leak/
  cast-iron-pipe). The hero still carries the Call button + "Answered 24/7." note
  + "Answered 24/7 / Call 239-356-3708" badge (chrome words, all from the paste).
- NO "At a glance" table: none in the paste, none invented.
- Intro is TWO lede paragraphs: paragraph 1 is the hero lede, paragraph 2
  ("A plumber replaces or repairs the heater...") is the intro section, with
  the phone tel-linked.
- NO "Call-to-Action" heading — the heading line in the paste is a structure label, not
  visible copy; removed per the owner's 2026-11-30 order. The CTA is ONE paragraph with
  the phone inside
  ("Heater leaking or already flooded the floor? Call 239-356-3708, answered
  24/7. We'll extract the water, map how far it went, and dry the walls,
  flooring and slab before the new heater goes in.") plus the Call button. There
  is NO separate "Call 239-356-3708 · Answered 24/7..." closing line on this
  page — none added.
- The paste's schema label arrived clipped to "hema (JSON-LD)" — a paste
  artifact, not content. The JSON itself was complete; the saved file carries
  the normal heading. Nothing of that label appears on the page.

## WORD-DIFF NOTE — breadcrumb "Home" is chrome (first time this came up)

The paste body contains no standalone word "Home" (only "home's" in "the home's
main water shut-off"), so the breadcrumb's "Home" nav label would have been a
SET-inserted word. Every earlier page's paste happened to contain "home", so
this never came up before page 14. The breadcrumb is navigation chrome — the
same kind as the header brand and footer, which sit outside `<main>` and are
excluded from the word-diff by design — so the verifier strips the breadcrumb
`<p>` from the word-diff input ONLY (documented in
`qa/verify-water-heater-leak.py` and in the page source comment). The breadcrumb
itself is still verified visible with the current item plain, and its
current-item text is paste words. No paste word was added or removed.

## FLAG — zero internal body links (owner decision pending)

This paste carries NO `[link → ...]` annotations, so per the standing rule (links
only from annotations, never inferred) this page has ZERO internal body links.
The 8 "See X" / "see ..." mentions are PLAIN TEXT, verified by the verifier
(all 8 present as plain text, none linked):

1. "the first-hour water damage checklist" 2. "see ceiling leak water damage"
3. "see water damaged kitchen cabinets" 4. "see water damaged floors"
5. "See emergency water removal." 6. "See structural drying."
7. "water damage insurance in Florida" 8. "see appliance leak water damage"

This is the EIGHTH link-free page (condo-leak 9 + cast-iron-pipe 7 + vacant-home
11 + burst-pipe 11 + mobile-home 10 + slab-leak 8 + flood-cleanup 9 +
water-heater-leak 8 = 73 mentions). Same pending owner decision as the seven
earlier pages — a live options widget for the links question still stands with
the parent. Do NOT link them without the owner's word.

## Images — slots defined, UNFILLED (image coordinator's job)

- `water-heater-leak-hero.jpg` 880×660 (hero slot; currently the marked empty-state
  div, `data-chrome="true"`, excluded from the word-diff)
- `water-heater-leak-locations.jpg` 1120×640 ("Where the Tank Sits Changes What
  Gets Wet" section)
- `water-heater-leak-drying.jpg` 1120×640 ("How a Water Heater Leak Is Dried"
  section)

No image sourced or installed by this builder. No geo-tags on this page.

## Probe notes

- Own server :8908 (dist/), killed after the run. Probe:
  `qa/probe-water-heater-leak.py` (left untracked, same as flood-cleanup).
  Screenshots in `qa/shots/water-heater-leak/` (wh-1440-full.png + 14 slices +
  wh-1440-top.png, wh-390-top.png, wh-320-top.png, wh-390-menu.png).
- 390 "wide" flags are the 3-col tank-sits table (396px) inside its `.table-wrap`
  swipe container — same established pattern as flood-cleanup's three-ways table
  (406px), slab-leak's repair-options table (460px), burst-pipe's pipe-types
  table (479px) and mobile-home's decking table (491px). Page scrollWidth stays
  390/320. Not a defect. At 320 the three tables measure 349/396/270px inside
  their wrappers; page scrollWidth stays 320.
- H1 measured 581×202 at 1440 (3 lines, wide as ordered). At 390 it wraps to 4
  lines, at 320 to 5 lines, no overflow.
- 390/320px floating-pill overlap of body text while scrolling is the known
  fixed-element behaviour, same as every other page.

## Files

- `src/pages/water-heater-leak.astro`
- `src/data/water-heater-leak-schema.json` (extracted programmatically from the paste)
- `qa/verify-water-heater-leak.py` (exit 0)
- `qa/probe-water-heater-leak.py` (untracked, same as flood-cleanup)
- `qa/FINDINGS-water-heater-leak.md` (this file)

## PROGRESS.md

NOT updated: `qa/PROGRESS.md` is currently modified in the working tree by the
image integrator (in-flight, with `src/pages/index.astro`). Per the brief, the
page-14 entry is left for the parent to fold in after the integrator lands.

## Call button after intro - retrofit 2026-11-30 (owner's standing rule)
- Owner's order 2026-11-30 ~02:54 PKT ("har intro kye baad call button lazmi"): a real Call button MUST follow every intro. Retrofit: a `btn-call` button ("Call 239-356-3708", tel:+12393563708, exact hero markup, no hero-note) added inside the INTRO section, immediately after the lede paragraph 2 and before the first content H2. No paste words changed; the button text repeats paste words only, so the word-diff still passes (verifier exit 0, no verifier change needed).
- Verified: rebuild + qa/verify-water-heater-leak.py exit 0; retrofit probe (qa/probe-cta.py, corrected gate) PASS - intro button 277x56 at 1440 (tap target >=44px), scrollW 1440/390/320; the 390 "wide" flags are the pre-existing tank-sits table (396px) inside its `.table-wrap` swipe container, documented in this file already - page scrollWidth stays 390, not a defect. Screenshots viewed (desktop intro crop): button styled like the hero button, correct spacing, no overflow.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| water-heater-leak-drying.jpg | 640x331 | uSr-cdld2Sc @ f015 (t≈140) | A white home dehumidifier on a carpeted bedroom floor plugged into the wall | INSTALL as-is |
| water-heater-leak-hero.jpg | 480x360 | 7-cCcYviJqQ @ t=12 | A grey water heater with a rusty brown puddle spreading across a concrete floor around the tank base in a utility room | INSTALL as-is |
| water-heater-leak-locations.jpg | 640x360 | wxrlIFlKaIk @ t=18 | A water heater in a utility room with a laundry sink beside it and a furnace on the right | INSTALL as-is |

## Images (full-res batch 4) — hero installed, 2026-11-30 <!-- images-fullres-batch4 -->

`water-heater-leak-hero.jpg` replaced 480x360 with a 1027x770 full-res frame
(7-cCcYviJqQ @ 12s exact, 1080p, cloud-browser batch 4). Grey water heater
with a rusty brown puddle spreading across the concrete floor around the tank
base in a utility room; exact match, sharp, well-lit, no caveat. Alt
unchanged. `width`/`height` on the img tag set from the real size. Verifier
exit 0. Full batch-4 report: `qa/FINDINGS-fullres-batch4.md`.

## Images (full-res batch 6) — drying figure installed (watermark removed), 2026-11-30 <!-- images-fullres-batch6 -->

`water-heater-leak-drying.jpg` replaced 640x331 with a 1372x710 full-res
frame (uSr-cdld2Sc @ 142s, 1080p, cloud-browser batch 6). White home
dehumidifier on a carpeted bedroom floor, outlet + plug + cord visible at
right, "50" reading on the control panel; much sharper than the installed
file. The channel watermark box at the bottom-right is excluded by the
crop (0,0,1372,710); the installed file carried the same sliver.
Trade-off: the crop cuts the unit's base at the bottom edge; plug, cord
and outlet stay fully visible. Display-size side-by-side proves it
(`qa/images/stage-batch6/water-heater-leak-drying-side-by-side.jpg`). Alt
unchanged. `width`/`height` on the img tag set from the real size.
Verifier exit 0. Full batch-6 report: `qa/FINDINGS-fullres-batch6.md`.

## Images (full-res batch 10) — locations installed, 2026-11-30 <!-- images-fullres-batch10 -->

`water-heater-leak-locations.jpg` replaced 640x360 with a 1476x830
full-res frame (wxrlIFlKaIk @ 9s, 1080p, cloud-browser batch 10).
Laundry/utility sink left, water heater centre, furnace right; sharp,
well-lit. The exact 18s frame is a blurry close-up of the heater pan
with no sink/furnace visible, so the 9s wide utility-room frame in the
same room was used instead. Same moment/room as the installed file,
wider and sharper; the furnace is fully visible. The furnace's 'American
Standard' label and the heater's yellow spec label are in-scene equipment
labeling. Bottom-right corner viewed at 100%: no watermark. Alt
unchanged. `width`/`height` on the img tag set from the real size.
Verifier exit 0. Full batch-10 report: `qa/FINDINGS-fullres-batch10.md`.
