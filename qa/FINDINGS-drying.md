# FINDINGS — /drying/ (page 3) — 2026-11-30 ~01:40 PKT

## Verdict: READY (static + visual gates ALL PASS)
- Verifier `qa/verify-drying.py` exit 0, ALL PASS (first run, no fixes needed).
- Verifiers for homepage + water-removal re-run exit 0 after the CSS changes below.
- Playwright: overflow 0 at 320/360/390/1440; tap targets >=44px; mobile menu opens.
- Screenshots viewed with own eyes: desktop top + full page, 390 top, 320 top.

## Page facts
- URL /drying/ — title "Water Mitigation & Structural Drying in Fort Myers | 24/7" (57),
  meta 139 chars, H1 "Water Mitigation and Structural Drying in Fort Myers, FL",
  canonical /drying/, breadcrumb Home > Water Mitigation and Structural Drying.
- H2 13 (11 content + FAQ + closing), H3 18 (10 FAQ + 8 chrome), tables 3
  (equipment 6 rows, dry-standard 5 rows, classes 4 rows), numbered lists 2
  (6-step process + 6-item rebuild checklist, both rendered as numbered cards).
- FAQ 10 visible == 10 schema, visible text == schema text 10/10, no links in answers,
  no `<details>` anywhere (always open).
- Schema @graph VERBATIM (WebPage, BreadcrumbList with item on both, Service,
  FAQPage 10) — references homepage #org/#website; NO address node here.
- Links: all 11 paste-annotated slugs linked in `<main>`
  (/water-removal/, /slab-leak/, /vacant-home/, /sewage-cleanup/, /floors/, /cabinets/,
  /ceiling-leak/, /ac-leak/, /condo-leak/, /mobile-home/, /insurance/); 0 self-links.
- Word-diff vs paste: SET inserted 0, SET removed 0, MULTISET removed 0;
  multiset inserted = repeats of paste words only (eyebrow, breadcrumb current page,
  trust-strip sub-lines, hero badge, buttons). 0 em/en dashes in dist.
- Contrast: same pairs as homepage, all >=4.5:1 (worst H2 8.36:1, H3 6.85:1).

## FLAG (verbatim, owner's call — do NOT fix silently)
- **This page's schema areaServed lists only 6 cities — Fort Myers Beach is NOT in it.**
  Homepage + water-removal have 7. Kept exactly as pasted; verifier asserts 6 + no FMB.

## Paste-structure markers (NOT rendered, by rule)
- "4. Page copy, part 2" / "5. FAQ and final CTA" / "6. JSON-LD and link map",
  "## FAQ" / "## Final CTA" headings, "Buttons:" line, and the builder note
  "The FAQ text below is the exact text used in the FAQPage schema in section 6."
  are paste structure, not visible copy. Em dashes found in the paste file live ONLY
  in its header comments / schema heading, never in page content.

## Image slots (conditional render, files do not exist yet — honestly empty)
- `public/images/drying-hero.jpg` (hero, slot 495x371 desktop / 342x257 @390 / 272x204 @320)
- `public/images/drying-equipment.jpg` (equipment section, slot 1132 wide desktop)
- `public/images/drying-moisture.jpg` ("What dry means" section, slot 1132 wide desktop)
- GEO-TAG: NONE on this page (sitewide rule: exactly 5 overall, all on homepage).
  Alt texts are provisional slot-intent descriptions — rewrite from pixels at integration.

## CSS fixes made during this round (shared stylesheet, all 3 pages re-verified)
1. **Header brand/nav overlap (real defect, caught by eye at 1440):** after the nowrap
   fix the brand text painted over "Services" — cause was `.brand { min-width: 0 }`
   letting the brand shrink below its nowrap content. Fixed: brand back to
   `flex-shrink: 0`, brand-name 17px, nav links 16px / padding 8px, header gap 20px,
   call pill 16px, and the desktop-nav breakpoint raised 1024px -> 1199px so the
   header never crowds between 1024-1199px. Header now 81px at 1440 and 1100.
2. **320px overflow on ALL pages (real defect, caught by probe on drying):**
   scrollW 353 at 320 — the menu-toggle's right edge; the unshrinkable brand +
   48px toggle + padding exceeded 320px. Fixed with a <=400px rule: brand may shrink,
   name wraps to two lines, tagline hides. Now scrollW == viewport at 320/360/390
   on all 3 pages. (The 320 numbers for home/water-removal in the earlier probe
   predated the flex-shrink:0 change and were stale.)
3. tel: links never break mid-number (`a[href^="tel:"] { white-space: nowrap }`);
   map-wrap dark background so a failed map load shows dark, not white.

## Standing rules recorded here (sitewide)
- GEO-TAG: EXACTLY 5 geo-tagged images OVERALL for the whole site, all 5 on the
  homepage (hero + 4 most prominent). ZERO geo-tags on inner pages. No exceptions
  unless the owner says otherwise. (Owner confirmed 2026-11-30 ~01:29 PKT.)
- FAQs ALWAYS OPEN, never collapsed/accordion (owner's standing rule).
- Paste link annotations are the ONLY authority for links; a page never links to
  itself from its own body; paste-structure markers are never rendered as copy.

## Files
- `src/pages/drying.astro`, `src/data/drying-schema.json`, `qa/verify-drying.py`
- Screenshots: `qa/shots/drying-1440-top.png`, `drying-1440-full.png`,
  `drying-390-top.png`, `drying-390-full.png`, `drying-320-top.png`, `drying-390-menu.png`

## Open
- Images: homepage 5 + water-removal 3 + drying 3 frames still pending from the
  image subagent (spawned 2026-11-30 ~01:19 PKT). Integration = view pixels, resize
  to measured slots, geo-tag EXACTLY the 5 homepage files, real alt text, re-verify.
- The drying paste's 6-city areaServed flag above awaits the owner's call.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| drying-equipment.jpg | 640x360 | 9kcCq0y3evw @ t=40 | A dehumidifier and a yellow hose beside a flood cut wall in a room being dried | INSTALL as-is |
| drying-hero.jpg | 480x360 | 8R7hLGBumgU @ t=35 | A blue air mover and a blue dehumidifier drying a room with flood cut walls | INSTALL as-is |
| drying-moisture.jpg | 640x360 | HE9aVU_9D-A @ f020 (t≈190) | A hand holding a moisture meter against a wall at the baseboard | INSTALL as-is |

## Images (full-res batch 3) — hero installed, 2026-11-30 <!-- images-fullres-batch3 -->

`drying-hero.jpg` replaced 480x360 with a 940x705 full-res frame
(8R7hLGBumgU @ 38s, 720p max, cloud-browser batch 3). Two blue air movers
and a black dehumidifier drying a room with flood-cut walls, yellow hose,
black floor drying mats. Crop (100,0,1040,705): the mouse cursor (x~1290)
is excluded by the right edge. ALT CORRECTED: two movers, and the
dehumidifier at bottom-left is BLACK, not blue ("A blue air mover and a
blue dehumidifier" -> "Two blue air movers and a black dehumidifier drying
a room with flood cut walls"). Disclosure: the dehumidifier carries a small
Dri-Eaz equipment label — same class as the batch-2 TRAMEX label.
`width`/`height` on the img tag set from the real size. Crop viewed at
100%. Verifier exit 0. Full batch-3 report: `qa/FINDINGS-fullres-batch3.md`.

## Images (full-res batch 8) — 2 held, 2026-11-30 <!-- images-fullres-batch8 -->

`drying-equipment.jpg` HELD: the new cloud-browser frame (9kcCq0y3evw @ 47s,
1080p) cuts the dehumidifier off at the bottom edge (only the top half +
handle visible) and the grey machine dominates the right. The INSTALLED
640x360 file shows the FULL dehumidifier on wheels, the whole white cabinet
and the yellow hose — the better photo. Display-size side-by-side
(`qa/images/stage-batch8/drying-equipment-side-by-side.jpg`) proves it.
Sharper but worse-composed is not genuinely better. Installed file stays;
no re-capture needed (the installed photo is the good full view).

`drying-moisture.jpg` HELD: the new cloud-browser frame (HE9aVU_9D-A @ 192s,
1080p) is a blurry close-up of a wall corner with the moisture meter mostly
out of frame at bottom-right — you cannot tell it is a meter. The INSTALLED
640x360 file shows the meter clearly with its "REL" display, the hand
holding it against the wall at the baseboard, and the pipe + hole — far
better. Display-size side-by-side
(`qa/images/stage-batch8/drying-moisture-side-by-side.jpg`) proves it. The
browser's "No caveat" was wrong. Installed file stays; no re-capture needed
(the installed photo is the good meter shot).

Full batch-8 report: `qa/FINDINGS-fullres-batch8.md`.
