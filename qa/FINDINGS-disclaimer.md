# FINDINGS — /disclaimer/ (page 34, legal page)

**Status: DONE + VERIFIED, READY. Local only, nothing pushed/deployed.**

Paste: `paste-disclaimer-2026-11-30.md` (saved verbatim, 525 words incl. the two
excluded schema-marker lines; 511 tokenizer words after the documented
exclusions). No byline, no page-tags header, no field table, no keyword plan,
no FAQ. Unlike Privacy Policy and Terms of Use, this paste carries NO "Last
updated" line — none added.

## Legal-page differences (this page differs from all 31 built pages)

- **NO JSON-LD AT ALL.** The paste ends with "Schema (JSON-LD)" + "No schema
  on this page (noindex page, by design)" — paste-structure markers, NOT
  rendered, excluded from the word-diff (documented in the verifier). There is
  NO `src/data/disclaimer-schema.json`. Verifier gates: 0 JSON-LD script
  blocks on the page.
- **`<meta name="robots" content="noindex, follow">`** — Layout gained a
  minimal optional `robots` prop (`src/layouts/Layout.astro`); the meta tag
  renders ONLY when the prop is passed. No other page passes it, so no other
  page's output changes (contact/about/areas/how-it-works verifiers re-run
  exit 0 after the change).
- **NO sitemap entry:** `astro.config.mjs` has NO sitemap integration, so
  there is currently no sitemap to exclude this page from — recorded here, no
  sitemap created.
- **Title + meta are DERIVED chrome, not paste words** (the paste has no field
  table): title "Disclaimer | Fort Myers Water Damage Restoration Pros"
  (53 chars); meta from the first paragraph trimmed to one sentence
  (140 chars). Neither is in the word-diff. Documented in the page source
  comment and the verifier.
- **H1 = the title line ("Disclaimer"), exactly 1.**
- **"Answered 24/7" is paste content:** rendered visibly in the hero badge
  and the hero-note, counted in the word-diff.
- **NO closing CTA band:** the paste has NO closing CTA paragraph (it ends
  with the "Questions" section + the "Related pages" line) — no closing band
  added, no extra Call button beyond hero-cta. The Questions section closes
  the page as pasted. Only ONE `btn-call` in `<main>` (hero-cta).
- **NO trust strip, NO "Call-to-Action" heading** (none in paste, none
  invented).
- **No lists, no tables, no FAQ** — verified programmatically from the paste,
  not assumed.

## Gates (verifier exit 0, FAILURES: none — 80 PASS)

| Gate | Result |
|---|---|
| Title / Meta / H1 | 53 (derived) / 140 (derived) / 1 ("Disclaimer") |
| Word-diff vs paste | SET 0/0, MULTISET removed 0 (page 520 words vs paste 511; inserted = repeats only: home x1, disclaimer x2, call x2, 239-356-3708 x2, answered x1, 24/7 x1) |
| Robots / schema | `noindex, follow` present; 0 JSON-LD blocks; no schema file referenced |
| Structure | H2 10 (content sections, NO FAQ H2, NO closing H2), H3 8 (chrome only: 3 mobile menu + 5 footer), tables 0, numbered lists 0, bullet lists 0 in `<main>`, no FAQ section, no `<details>` |
| Overflow / tap targets / menu | scrollW == viewport at 1440/390/320, wide []; header Call 186x48, hero 277x56, float 301x59 (all >=44px); mobile menu opens at 390 |
| Contrast | All pairs >=4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1) |
| Body links | ZERO in `<main>` except breadcrumb Home "/"; 0 self-links; 0 broken/unknown hrefs; ZERO external hrefs in `<main>` |
| Dashes / byline | 0 em/en dashes (incl. alts + comments); no byline, no "page tags", no "nov 30, 2026", no "Last updated" anywhere |
| Siblings re-run | contact, about, areas, how-it-works — all exit 0 |

## Own catch — REAL 320px defect found and fixed in-round

The first 320px screenshot showed the lede's domain
("fortmyerswaterdamagerestoration.us", one 33-character unbreakable word)
running off the right edge, clipped. The scrollW gate was BLIND to it:
the lede measured 369px wide inside a 320px viewport while scrollW stayed
320, because `.hero { overflow: hidden }` clips the overflow. Measured by
line rects, not scrollW: the domain line's right edge was 393px.

Root cause: `.hero-inner` is a grid (`1.08fr 0.92fr`) and grid items default
to `min-width: auto`, so the text track's min-content size was set by the
unbreakable word and the track expanded past the viewport.

Fix (shared stylesheet, protects every page incl. the pending privacy/terms
ledes, which carry the same domain):
1. `p { overflow-wrap: break-word; }` in `src/styles/global.css` — breaks
   long words only when they exceed their container; no effect on normal text.
2. `.hero-inner > * { min-width: 0; }` — lets the text track shrink to its
   grid size so the break can happen.

After the fix: lede right edge 296px at 320px viewport (24px padding +
272px content), 366px at 390px, 735px at 1440px; domain breaks cleanly
across two lines, verified visually in the re-shot 320 top. All 5 verifiers
(disclaimer + 4 siblings) still exit 0 — the shared fix changed no other
page's output.

## Screenshots viewed with my own eyes

Desktop full (1440) + 390 top + 320 top + 390 menu. Hero (2-item
breadcrumb, H1 "Disclaimer", lede, hero Call button + badge, hero-photo
empty state), all 10 H2 sections, Questions section closing with the
"Related pages" line, footer 4 cols (address once), copyright line.
**Defects: NONE after the 320px fix above.** (390/320 floating-pill overlap
while scrolling is the known fixed-element behaviour, same as every other
page.)

## Flags for the owner's call (deliberately left, NOT fixed)

1. **ZERO body links. 5 mentions, plain text**, counted ONLY from THIS paste
   file (grep-verified pre-build): the 3 page names in the "Related pages"
   line (Privacy Policy, Terms of Use, About) + "the Cost Guide" + "see our
   Contact page". External names (FEMA, Florida Department of Financial
   Services, Florida Office of Insurance Regulation, government websites)
   stay plain text too — the paste carries no URLs, so no hrefs anywhere in
   `<main>` except breadcrumb Home and the lede phone link. **Links scope
   now 26 pages, 259 mentions** (254 across 25 pages + 5 here).
2. **NO trust strip, NO closing CTA band, NO FAQ, NO "Last updated"** — all
   as pasted, nothing invented.
3. **Breadcrumb: TWO items only** (Home > Disclaimer). No word-diff exclusion
   needed: standalone "home" occurs 1x in the paste ("what your home or
   business needs") and "disclaimer" is the H1 word — verified
   programmatically.

## Image slots (UNFILLED, for the image coordinator)

- `disclaimer-hero.jpg` 880x660 (hero photo)
- `disclaimer-safety.jpg` 1120x640 (Health and safety section)
- `disclaimer-questions.jpg` 1120x640 (Questions section)

Alts hyphen-only, zero em/en dashes. NO geo-tags on this page.

## Not touched

`qa/PROGRESS.md` (image integrator has it in-flight — left alone),
`src/pages/index.astro` (integrator-modified). Paste file stays untracked
(parent batches paste files later). Probe script `qa/probe-disclaimer.py`
left uncommitted (helper, like other pages); shots in
`qa/shots/disclaimer/` (dis-1440-full, dis-1440-top, dis-390-top,
dis-320-top, dis-390-menu, probe.json).

## Evidence

[qa/shots/disclaimer/](sandbox://workspace/fort-myers-astro/qa/shots/disclaimer/)

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| disclaimer-hero.jpg | 480x360 | COvfTSpnWrU @ f013 (t≈120) | A gutted room with exposed studs and piles of insulation after a flood | INSTALL as-is |
| disclaimer-questions.jpg | 640x360 | ANsiGdDGyT8 @ f013 (t≈60) | A man on the phone at a desk and a woman on the phone with a tablet | INSTALL as-is |
| disclaimer-safety.jpg | 640x360 | BA4J1O0wsA8 @ f006 (t≈25) | A technician in a white protective suit, a respirator and yellow gloves working on a wall in a basement | INSTALL as-is |

## Images (full-res batch 3) — hero installed, 2026-11-30 <!-- images-fullres-batch3 -->

`disclaimer-hero.jpg` replaced 480x360 with a 940x705 full-res frame
(COvfTSpnWrU @ 125s, 1080p, cloud-browser batch 3). Gutted room with piles
of pink insulation and debris, exposed ceiling joists, a worker clearing
debris; sharp, well-lit. Crop (160,0,1100,705): the mouse cursor (x~1255)
is excluded by the right edge. ALT CORRECTED: the exposed framing is
ceiling joists, not wall studs ("exposed studs" -> "exposed ceiling
joists"). `width`/`height` on the img tag set from the real size. Crop
viewed at 100%. Verifier exit 0. Full batch-3 report:
`qa/FINDINGS-fullres-batch3.md`.

## Images (full-res batch 8) — 2 installed, 2026-11-30 <!-- images-fullres-batch8 -->

`disclaimer-questions.jpg` replaced 640x360 with a 1351x760 full-res frame
(ANsiGdDGyT8 @ 63s, 1080p, cloud-browser batch 8). Split screen: man on the
phone at a desk and a woman on the phone with a tablet, water overlay
top/bottom; source soft/old, but the display-size side-by-side
(`qa/images/stage-batch8/disclaimer-questions-side-by-side.jpg`) proves the
new frame reads clearly better than the installed file. Alt unchanged.

`disclaimer-safety.jpg` replaced 640x360 with a 1351x760 full-res frame
(BA4J1O0wsA8 @ 31s, 720p max, cloud-browser batch 8). Technician in a white
protective suit, respirator and yellow gloves taping plastic sheeting to a
wall in a basement; dark basement but the subject is well-lit and sharp.
Alt unchanged.

Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads) on both, no
close aHash flags. `width`/`height` on both img tags set from the real size.
Verifier exit 0. Full batch-8 report: `qa/FINDINGS-fullres-batch8.md`.
