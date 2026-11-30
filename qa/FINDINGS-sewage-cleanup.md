# FINDINGS — /sewage-cleanup/ (page 4) — 2026-11-30 ~01:47 PKT

## Verdict: READY (static + visual gates ALL PASS)
- Verifier `qa/verify-sewage-cleanup.py` exit 0, ALL PASS (first run, no fixes needed).
- Playwright: overflow 0 at 320/390/1440; tap targets >=44px; mobile menu opens.
- Screenshots viewed with own eyes: desktop top + full page (4 slices), 390 top.
- All 4 page verifiers re-run exit 0 after the CSS repair below.

## Page facts
- URL /sewage-cleanup/ — title "Sewage Backup Cleanup in Fort Myers, FL | 24/7 Emergency" (56),
  meta 135 chars, H1 "Sewage Backup Cleanup in Fort Myers, FL",
  canonical /sewage-cleanup/, breadcrumb Home > Sewage Backup Cleanup.
- H2 16 (14 content + FAQ + closing), H3 22 (14 FAQ + 8 chrome), tables 2
  (sewer-or-septic 3-col with bold row headers + empty corner cell; what-can-be-saved
  2-col, 10 rows), numbered lists 3 (do-this-first 6, cleanup steps 7, safe-again 7).
- FAQ 14 visible == 14 schema, visible text == schema text 14/14, no links in answers,
  no `<details>` anywhere (always open).
- Schema @graph VERBATIM values (WebPage, BreadcrumbList with item on both, Service
  with mainEntityOfPage, FAQPage 14) — references homepage #org/#website; NO address
  node here. Note: the saved paste file's JSON is pretty-printed; the pasted JSON was
  compact — same nodes/values, whitespace only.
- areaServed: all 7 cities INCLUDING Fort Myers Beach (unlike /drying/'s 6).
- Links: all 6 paste-annotated slugs linked in `<main>`
  (/cast-iron-pipe/, /water-removal/, /drying/, /condo-leak/, /flood-cleanup/,
  /insurance/); 0 self-links.
- Word-diff vs paste: SET inserted 0, SET removed 0, MULTISET removed 0;
  multiset inserted = repeats of paste words only (eyebrow, breadcrumb current page,
  trust-strip sub-lines, hero badge, buttons). 0 em/en dashes in dist (none in content).
- Contrast: same pairs as homepage, all >=4.5:1 (worst H2 8.36:1, H3 6.85:1).

## Paste-structure markers (NOT rendered, by rule)
- "4. Page copy, part 2" / "5. FAQ and final CTA", "## FAQ" / "## Final CTA" headings,
  "Buttons:" line, "Trust strip:" label, and the builder note "The FAQ text below is
  the exact text used in the FAQPage schema in section 6." are paste structure,
  not visible copy.

## Image slots (conditional render, files do not exist yet — honestly empty)
- `public/images/sewage-cleanup-hero.jpg` (hero, slot 495x371 desktop / 342x257 @390 / 272x204 @320)
- `public/images/sewage-cleanup-safety.jpg` ("Is sewage water dangerous?" section, 1132 wide desktop)
- `public/images/sewage-cleanup-containment.jpg` ("How sewage cleanup works" section, 1132 wide desktop)
- GEO-TAG: NONE on this page (sitewide rule: exactly 5 overall, all on homepage).
  Alt texts are provisional slot-intent descriptions — rewrite from pixels at integration.

## CSS DEFECT FOUND + FIXED THIS ROUND (sitewide, my own edit bug)
- **Premature `}` in the 640px media query (introduced by my <=400px header fix):**
  I closed `@media (max-width: 640px)` early, orphaning 14 mobile rules at top level,
  so they applied at ALL widths on ALL 4 pages: footer forced to 1 column, trust strip
  to 1 column, steps rendered mobile-style (numeral above text), section padding 64px,
  smaller buttons/tables. Static verifiers did NOT catch it (they don't check layout);
  the sewage full-page screenshot did. Fixed by moving the 400px block after the
  640px block's true closing brace; braces now balanced 186/186. Measured after fix:
  footer 4 cols (x=154/517/776/1034), trust 4 cols, steps padding-top 28px,
  section padding-top 88px, scrollW == viewport at 1440 and 320 on all 4 pages.
  Standing lesson: after ANY CSS edit, re-measure the desktop layout (footer columns,
  trust columns, step padding) — the verifiers are blind to it — and count braces.
- The <=400px header rule itself still works: 320 scrollW == 320 on all 4 pages
  (brand wraps to 2 lines, tagline hides).

## Standing rules recorded here (sitewide)
- GEO-TAG: EXACTLY 5 geo-tagged images OVERALL for the whole site, all 5 on the
  homepage (hero + 4 most prominent). ZERO geo-tags on inner pages. No exceptions
  unless the owner says otherwise. (Owner confirmed 2026-11-30 ~01:29 PKT.)
- FAQs ALWAYS OPEN, never collapsed/accordion (owner's standing rule).
- Paste link annotations are the ONLY authority for links; a page never links to
  itself from its own body; paste-structure markers are never rendered as copy.

## Files
- `src/pages/sewage-cleanup.astro`, `src/data/sewage-cleanup-schema.json`,
  `qa/verify-sewage-cleanup.py`
- Screenshots: `qa/shots/sewage-1440-top.png`, `sewage-1440-full.png` (+ 4 slices),
  `sewage-390-top.png`, `sewage-390-full.png`, `sewage-320-top.png`, `sewage-390-menu.png`

## Open
- Images: homepage 5 + water-removal 3 + drying 3 + sewage 3 frames still pending
  from the image subagent (spawned 2026-11-30 ~01:19 PKT). Integration = view pixels,
  resize to measured slots, geo-tag EXACTLY the 5 homepage files, real alt text,
  re-verify. Hero slots are honestly empty until then.
- The /drying/ 6-city areaServed flag (Fort Myers Beach missing) awaits the owner's call.
- Preview server on :8901 was killed by a VM replacement mid-round; restarted
  (pid 2068) and identity re-proven by titles before re-probing. /tmp files do not
  survive VM replacement — probe scripts live in /tmp and must be recreated.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| sewage-cleanup-containment.jpg | 640x360 | BA4J1O0wsA8 @ t=28 | A technician in a protective suit taping clear plastic sheeting over a doorway | INSTALL as-is |
| sewage-cleanup-hero.jpg | 480x360 | BA4J1O0wsA8 @ t=35 | Two technicians in white protective suits and respirators removing sewage water from a flooded basement | INSTALL as-is |
| sewage-cleanup-safety.jpg | 640x259 | MgHNyl5Emjo @ t=55 | A technician in a white protective suit and respirator behind yellow caution tape in a room with mold stained walls | INSTALL as-is |

## Images (full-res batch 2) — safety figure installed, 2026-11-30 <!-- images-fullres-batch2 -->

`sewage-cleanup-safety.jpg` replaced 640x259 with a 1200x486 full-res frame
(MgHNyl5Emjo @ 0:55, 1080p, cloud-browser batch 2). The browser rejected
this video (subtitle text across the lower third throughout 50-60s).
Measured rows: subtitle white-text rows y~575-700 (3 lines); crop
(0,0,1200,486) ends 89px above the subtitle top. Cursor x~1225 excluded by
the right edge (1200, 25px margin). Crop viewed at 100%: technician in
white suit + respirator (mask strap visible) behind yellow CAUTION tape,
mold-stained walls, window — no subtitle, no cursor. Alt unchanged.
`width`/`height` on the img tag set from the real size. Verifier exit 0.
Full batch-2 report: `qa/FINDINGS-fullres-batch2.md`.

## Images (full-res batch 4) — hero installed, 2026-11-30 <!-- images-fullres-batch4 -->

`sewage-cleanup-hero.jpg` replaced 480x360 with a 1027x770 full-res frame
(BA4J1O0wsA8 @ 38s, 720p MAX, cloud-browser batch 4). Two technicians in
white protective suits and respirators removing sewage water from a flooded
basement, work light at right. YouTube's 'AI content' label is on the PAGE,
not burned into the frame; no banner in frame. Display-size side-by-side
proves genuinely better — sharper, both techs fully visible, no work-light
glare. Alt unchanged. `width`/`height` on the img tag set from the real size.
Verifier exit 0. Full batch-4 report: `qa/FINDINGS-fullres-batch4.md`.

## Images (full-res batch 10) — containment held (no usable frame), 2026-11-30 <!-- images-fullres-batch10 -->

`sewage-cleanup-containment.jpg` HELD (640x360 stays). The browser
checked 10s, 28-38s and 45s of BA4J1O0wsA8 (a 60s video): two technicians
in suits vacuuming sewage, sewage on the floor, and people talking. NO
technician taping clear plastic sheeting over a doorway was found. The
round-2 ledger timestamp was WRONG (or the moment is not in this video)
- do NOT re-capture at t=28; this slot needs a DIFFERENT video.
Verifier exit 0. Full batch-10 report: `qa/FINDINGS-fullres-batch10.md`.

## Hunt round 3 — install adjudication (2026-11-30)

Candidate Rn91_Rujiyw @0:04 (alternate video; primary nw532-37Cvc had no taping
moment) — two men taping clear plastic sheeting over a doorway under an EXIT
sign. The video was downloaded and the frames viewed at 100%: both frames carry
burned-in "Damage Log Ep. 28" text at the top and a burned-in caption at the
bottom ("A WALL" at 0:04, "INSIDE A MACHINE" at 0:14); the men are NOT in
protective suits (street clothes); vertical 360x640 source, so a 16:9 crop is a
360x202 band (1.78x upscale) and the only text-free band loses the doorway
context. HELD — the installed 640x360 file (round 2, BA4J1O0wsA8 @28), viewed at
100% this round, IS a technician in a white protective suit + respirator +
yellow gloves taping clear plastic sheeting: close-up, sharp, well-lit, no
burned text, matches the alt exactly. Ledger correction: batch 10's "the moment
is NOT in this video" records the browser's sampling, but the installed file
extracted from the downloaded mp4 at t=28 shows the taping — the installed
photo is the good view; no different video and no re-capture needed. Alt
corrections: 0. Full round-3 report: `qa/FINDINGS-hunt-round3-install.md`.
