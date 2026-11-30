# FINDINGS — /appliance-leak/ (page 15)

Page 15 of the Fort Myers Astro rebuild, built from `paste-appliance-leak-2026-11-30.md`.
Local only. No push, no GitHub, no Cloudflare, no DNS change.

## Verdict: READY

`qa/verify-appliance-leak.py` exits 0 (all gates PASS, first run). Desktop full-page
screenshot (1440×12797) sliced into 15 true 900px chunks and viewed with my own
eyes, all 15 clean. Mobile 390/320 tops + 390 menu viewed, all clean.

## Gates

| Gate | Result |
|---|---|
| Word-diff vs paste | SET inserted 0, SET removed 0, MULTISET removed 0; inserted are repeats of paste words only (eyebrow, breadcrumb current, hero badge/note, call buttons) |
| H1 | 1 — "Appliance Leak Water Damage in Fort Myers, FL" (581×202 at 1440, 3 lines) |
| H2 | 9 (8 content + FAQ, no closing heading) |
| H3 | 18 (10 FAQ + 8 chrome) |
| Title | 60 chars — "Appliance Leak Water Damage in Fort Myers, FL \| 24/7 Dry-Out" |
| Meta | 146 chars |
| FAQ visible == schema | 10 == 10, text == schema 10/10, always open (no `<details>` anywhere) |
| JSON-LD | 1 block, 0 parse errors, == paste @graph verbatim |
| Tables | 3 (shut-off 3×5, most-damage 3×5, saved 2×7) |
| Numbered lists | 2 (valve steps 5, drying 7) |
| Overflow | 0 at 1440 (scrollW 1440), 0 at 390 (scrollW 390), 0 at 320 (scrollW 320) |
| Contrast | H2 #14532D 8.36:1 paper / 9.11:1 white; H3 #93380E 6.85:1 / 7.47:1; all 11 measured pairs ≥4.5:1 |
| Tap targets | header 186×48, hero 277×56, closing 277×56, float 301×59 (all ≥44px) |
| Mobile menu | opens at 390 (class "open" confirmed + screenshot) |
| Broken / self links | 0; all internal hrefs in known route set |
| No byline | date line (no name) + page-tags header stripped per standing rule; "sheza" and "page tags" occur nowhere in dist |
| No em/en dashes | 0 in dist |
| Keyword Plan | NOT rendered anywhere (metadata only — see below) |
| Footer address | "3560 Work Dr, Fort Myers, FL 33916, USA" exactly once (footer, per owner order) |
| Breadcrumb | visible, Home link + current item plain (not a link) |

## Schema — paste is the authority, verbatim

- Extracted PROGRAMMATICALLY from the paste file (json.loads of the pasted
  @graph, written to `src/data/appliance-leak-schema.json`) — never hand-transcribed,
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
  trust-strip section — nothing invented (same as water-heater-leak/flood-cleanup/
  slab-leak). The hero still carries the Call button + "Answered 24/7." note
  + "Answered 24/7 / Call 239-356-3708" badge (chrome words, all from the paste).
- NO "At a glance" table: none in the paste, none invented.
- Intro is TWO lede paragraphs: paragraph 1 is the hero lede, paragraph 2
  ("Appliance leak cleanup in Fort Myers means finding the real path...") is the
  intro section, with the phone tel-linked.
- NO "Call-to-Action" heading — the heading line in the paste is a structure label, not
  visible copy; removed per the owner's 2026-11-30 order. The CTA is ONE paragraph with
  the phone inside
  ("Appliance leaked and the floor, cabinet or wall is still wet? Call
  239-356-3708, answered 24/7. We'll find where the water went, dry it to
  readings, and tell you what can stay.") plus the Call button. There is NO
  separate "Call 239-356-3708 · Answered 24/7..." closing line on this
  page — none added.

## KEYWORD PLAN (1-1-1) — SEO metadata, NOT visible content (first time this appears)

The paste ends with a Keyword Plan table (Primary: appliance leak water damage
Fort Myers; Secondary: appliance leak cleanup Fort Myers; Tertiary: washing
machine leak Fort Myers). It is NOT page copy: it is NOT rendered as a visible
section, NOT put in schema, and its words are EXCLUDED from the word-diff
(documented in `qa/verify-appliance-leak.py` and in the page source comment) —
the same kind of documented metadata exclusion as the breadcrumb chrome note on
page 14. Its only use is confirming the primary keyword already appears in the
H1/title, which it does ("Appliance Leak Water Damage in Fort Myers, FL").

## WORD-DIFF NOTE — no breadcrumb exclusion needed here (unlike page 14)

This paste's body DOES contain the standalone word "home" (3x, e.g. "while
nobody is home"), so the breadcrumb's "Home" nav label is a paste word and the
verifier runs the word-diff with NO breadcrumb exclusion. Documented in
`qa/verify-appliance-leak.py` and in the page source comment.

## FLAG — zero internal body links (owner decision pending)

This paste carries NO `[link → ...]` annotations, so per the standing rule (links
only from annotations, never inferred) this page has ZERO internal body links.
The 10 "See X" / "see ..." mentions are PLAIN TEXT, verified by the verifier
(all 10 present as plain text, none linked):

1. "the first-hour water damage checklist" 2. "See ceiling leak water damage."
3. "See condo water damage." 4. "see AC leak water damage"
5. "See emergency water removal." 6. "See structural drying."
7. "water damaged floors" 8. "water damaged kitchen cabinets"
9. "see vacant home water damage" 10. "water damage insurance in Florida"

This is the NINTH link-free page (condo-leak 9 + cast-iron-pipe 7 + vacant-home
11 + burst-pipe 11 + mobile-home 10 + slab-leak 8 + flood-cleanup 9 +
water-heater-leak 8 + appliance-leak 10 = 83 mentions). Same pending owner
decision as the eight earlier pages — a live options widget for the links
question still stands with the parent. Do NOT link them without the owner's word.

## Images — slots defined, UNFILLED (image coordinator's job)

- `appliance-leak-hero.jpg` 880×660 (hero slot; currently the marked empty-state
  div, `data-chrome="true"`, excluded from the word-diff)
- `appliance-leak-shutoff.jpg` 1120×640 ("Washing Machine Leak in Fort Myers?
  Stop the Water Here" section)
- `appliance-leak-drying.jpg` 1120×640 ("How Appliance Leak Damage Is Dried"
  section)

No image sourced or installed by this builder. No geo-tags on this page.

## Probe notes

- Own server :8909 (dist/), killed after the run. Probe:
  `qa/probe-appliance-leak.py` (left untracked, same as water-heater-leak).
  Screenshots in `qa/shots/appliance-leak/` (al-1440-full.png + 15 slices +
  al-1440-top.png, al-390-top.png, al-320-top.png, al-390-menu.png).
- 320 "wide" flags are the tables (365/379/270px) inside their `.table-wrap`
  swipe containers — same established pattern as water-heater-leak's tank-sits
  table (396px), flood-cleanup's three-ways table (406px), slab-leak's
  repair-options table (460px), burst-pipe's pipe-types table (479px) and
  mobile-home's decking table (491px). Page scrollWidth stays 320. Not a defect.
- H1 measured 581×202 at 1440 (3 lines, wide as ordered). At 390 it wraps to 4
  lines, at 320 to 5 lines, no overflow.
- 390/320px floating-pill overlap of body text while scrolling is the known
  fixed-element behaviour, same as every other page.

## Files

- `src/pages/appliance-leak.astro`
- `src/data/appliance-leak-schema.json` (extracted programmatically from the paste)
- `qa/verify-appliance-leak.py` (exit 0)
- `qa/probe-appliance-leak.py` (untracked, same as water-heater-leak)
- `qa/FINDINGS-appliance-leak.md` (this file)

## PROGRESS.md

NOT updated: `qa/PROGRESS.md` is currently modified in the working tree by the
image integrator (in-flight, with `src/pages/index.astro`). Per the brief, the
page-15 entry is left for the parent to fold in after the integrator lands.

## Call button after intro - retrofit 2026-11-30 (owner's standing rule)
- Owner's order 2026-11-30 ~02:54 PKT ("har intro kye baad call button lazmi"): a real Call button MUST follow every intro. Retrofit: a `btn-call` button ("Call 239-356-3708", tel:+12393563708, exact hero markup, no hero-note) added inside the INTRO section, immediately after the lede paragraph 2 and before the first content H2. No paste words changed; the button text repeats paste words only, so the word-diff still passes (verifier exit 0, no verifier change needed).
- Verified: rebuild + qa/verify-appliance-leak.py exit 0; retrofit probe (qa/probe-cta.py) PASS - intro button 277x56 at 1440 (tap target >=44px), overflow 0 at 1440/390/320; screenshots viewed (desktop intro crop + 390 top): button styled like the hero button, correct spacing, no overflow.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| appliance-leak-drying.jpg | 640x360 | zpZH6OFPBFA @ f028 (t≈270) | A hand carrying a white box fan onto a carpeted floor next to a wood vinyl plank floor | INSTALL as-is |
| appliance-leak-hero.jpg | 432x324 | hAdoGHGpYjY @ t=115 (corrected from t=8, a blurry mess) | A green tub full of murky water on a wet concrete floor with a black hose and a white washer at the edge | INSTALL as-is |
| appliance-leak-shutoff.jpg | 640x360 | B1qNLj2Ovbk @ t=25 | A washer supply valve box with red and blue valves, black hoses and a white drain pan below | INSTALL as-is |

## Images (full-res pilot) — ILLUSTRATION installed 2026-11-30, local only <!-- images-fullres-pilot -->

This slot now holds an ILLUSTRATION, not a photo — per the owner's order (2026-11-30 ~05:37 PKT: "jo nahi mili waha koi esi bana kr laga do like 3d type"). The round-2 photo fallback (432x324, hAdoGHGpYjY @ 1:55) was HELD, not installed as a full-res frame: the cloud-browser capture at 1:55 is 480p max, blurry, carries a burned-in 2008 date stamp, and has a washed-out smear down the right side — verified by viewed pixels; no sharper frame exists in that scene. The illustration (flat-3D / colouring-book style, generated 1920x1280, centre-cropped to 4:3 and resized to 960x720) shows the same scene: white washing machine, green tub of murky water, black hose, puddles on a concrete floor. Viewed at 100%: clean, no text anywhere. Metadata: the generated source carried no EXIF at all; the installed file has ImageDescription "fortmyerswaterdamagerestoration.us" only, no GPS, no XMP (asserted). Alt unchanged (it describes the depicted scene); img tag width/height set from the real file size (960x720). Verifier exit 0; overflow 0 at 1440/390/320; image loads (naturalWidth 960). Install script: `qa/images/install-illustrations.py`. Full pilot report: `qa/FINDINGS-fullres-pilot.md`.

## Images (full-res batch 6) — shutoff figure installed, drying figure HELD, 2026-11-30 <!-- images-fullres-batch6 -->

`appliance-leak-shutoff.jpg` replaced 640x360 with a 1458x820 full-res
frame (B1qNLj2Ovbk @ 25s exact, 1080p, cloud-browser batch 6). Washer
supply valve box with red and blue valves, black hoses, white drain pan
below; sharp, well-lit. 'Sd' labels on the valve bodies are in-scene
product labels, disclosed. No banner/watermark. Staged crop viewed at
100% before install. Alt unchanged.
`appliance-leak-drying.jpg` HELD: the new frame (zpZH6OFPBFA @ 272s,
1080p) shows the fan from the BACK at a steep angle, cut off at the bottom
edge — the grille is not visible at all. The INSTALLED 640x360 file shows
the fan from the FRONT (grille fully visible, hand on the top handle) —
the better photo. Display-size side-by-side
(`qa/images/stage-batch6/appliance-leak-drying-side-by-side.jpg`,
1132x637) proves it. Sharper but worse-composed is not genuinely better.
Installed file stays; no re-capture needed (the installed photo is the
good front view). `width`/`height` on the shutoff img tag set from the
real size. Verifier exit 0. Full batch-6 report:
`qa/FINDINGS-fullres-batch6.md`.
