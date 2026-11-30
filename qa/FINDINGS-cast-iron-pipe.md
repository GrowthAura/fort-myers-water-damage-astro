# FINDINGS — /cast-iron-pipe/ (Page 8) — Fort Myers Astro rebuild

Date: 2026-11-30 ~02:10–02:25 PKT. Local only. No push/deploy.

## Source
`paste-cast-iron-pipe-2026-11-30.md` (FINAL paste, read fully, header flags first).

## SEO
- Title: "Cast Iron Pipe Water Damage in Fort Myers, FL | Cleanup" (55 chars)
- Meta: 149 chars, as given.
- H1: "Cast Iron Pipe Water Damage in Fort Myers, FL" (1 per page).
- Canonical: https://fortmyerswaterdamagerestoration.us/cast-iron-pipe/
- Breadcrumb: Home > Cast Iron Pipe Water Damage in Fort Myers, FL, rendered visibly; current page plain text, not a link.
- Final CTA: "Sewer Smell, Backups or Damp Tile in an Older Home? / Stop using water if it is backing up, photograph what you see and call. The sooner contaminated materials come out, the less spreads. / Call 239-356-3708, answered 24/7, including holidays and the days after a storm." (closing CTA band with Call button; the call line is merged into the closing paragraph, same pattern as ceiling-leak/condo-leak — words identical).

## Content
- 12 content H2s + closing H2 = 13 H2s; NO FAQ H2 (FLAG 2, see below); H3 20 (12 FAQ + 8 chrome).
- Intro: cast-iron paragraph + 6-bullet facts list (Phone / Homes most at risk / Water category / How it is confirmed / Who does what / Insurance in short) with NO heading, exactly as in the paste, in its own section before the first H2.
- Tables: 3 — camera stages 3-col x 5 rows; floors/walls 2-col x 6 rows; repair options 4-col x 4 rows. (First-column cells bold via CSS `td:first-child`, same as ceiling-leak/condo-leak.)
- Numbered lists: 3 — do-this-first 6, how-to-tell 3, cleanup job 7 (all ol.steps numbered cards, bold-lead pattern). NOTE: the task brief said "numbered lists 2 (do-first 6, cleanup 7)" — the paste actually has THREE numbered lists; the "How to Tell If Your Home Has Cast Iron Pipes" 3-step list was missed in the brief. The page is correct per the paste; the verifier was fixed to expect 3 (first run caught the mismatch, exit 1, then corrected and re-run exit 0).
- Schema: pasted @graph VERBATIM (WebPage, BreadcrumbList, Service, FAQPage). Service node keeps `url` + `description` and has NO `mainEntityOfPage` — exactly as pasted, nothing added. FAQPage keeps `isPartOf` #webpage — exactly as pasted. areaServed: exactly 7 cities, no duplicates (Fort Myers, Cape Coral, Lehigh Acres, North Fort Myers, Fort Myers Beach, Estero, Bonita Springs).
- "First H2 (local)" / "Primary keyword" / "Secondary keywords" are SEO metadata, NOT rendered. The "## FAQ (no H2 heading...)" and "## Final CTA" lines are paste-structure markers, NOT rendered. Verifier asserts all absent from the page.

## FLAG 1 — H1 discrepancy (decided by parent, recorded here)
- The SEO field table says H1 = "Cast Iron Pipe Water Damage in Fort Myers, FL" but the owner's content H1 line omits ", FL". Per the parent's decision, the field value (WITH ", FL") is used — it matches the schema breadcrumb name and every other page's pattern. The saved paste file already carries the H1 WITH ", FL" (line 30) and the slips cleaned ("In older Fort Myers," / "Fort Myers Home" single-spaced in content; the slips survive only inside the file's header comment describing them). Rendered H1 verified with ", FL". If the owner corrects it, change the H1.

## FLAG 2 — NO FAQ H2 in this paste (recorded, not fixed)
- Unlike the other pages, no FAQ heading line exists here — the 12 questions follow the condo-stacks section directly. NO H2 was invented: the 12 Q&As render as the FAQ block (H3 questions, always open) with no H2. Verifier asserts the #faq section contains no `<h2>`. If the owner supplies the heading wording, add it then.

## FLAG 3 — NO trust strip (recorded, not fixed)
- The paste carries no trust line, so no trust strip was invented (same as condo-leak). The hero already carries the Call button + "Answered 24/7." note. If the owner wants a trust strip here, its wording must come from him.

## Links — ZERO body links, by rule (FLAGGED, not fixed)
- This paste carries NO `[link → ...]` annotations. The 7 mentions are PLAIN TEXT and were left plain, per the standing rule (links only from annotations, never inferred from pasted text):
  1. "the first-hour water damage checklist" (would be /first-hour-checklist/)
  2. "The sewage backup cleanup page" (would be /sewage-cleanup/)
  3. "see slab leak water damage" (would be /slab-leak/)
  4. "See structural drying." (would be /drying/)
  5. "Read how insurance handles water damage in Florida." (would be /insurance/)
  6. "the wet floors page" (would be /floors/)
  7. "See condo water damage." (would be /condo-leak/)
- Verifier gate: the only internal href inside `<main>` is `/` (breadcrumb Home); all 7 mentions present as plain text, none linked. Owner's call whether any of these should become links — NOT added by the builder. (Same pending links decision as condo-leak's 9 mentions.)

## Rules honoured
- FAQs ALWAYS OPEN: 12 visible == 12 schema, visible text == schema text 12/12; no `<details>`; no links inside FAQ answers.
- GEO-TAG: NONE on this page (sitewide rule: only 5 total, all on homepage).
- No byline words anywhere. No address in schema (address lives on homepage #org only). Footer address exactly once.
- 0 em/en dashes in the paste content and 0 in the page.

## Images
- Slots defined, UNFILLED (separate image coordinator fills sitewide afterward, per the brief): `cast-iron-pipe-hero.jpg` (hero card, 880x660), `cast-iron-pipe-camera.jpg` (What the Camera Shows section, 1120x640), `cast-iron-pipe-cleanup.jpg` (How a Cast Iron Cleanup Job Runs section, 1120x640).
- Hero renders the marked empty state ("Hero photo slot: real job frame being sourced", data-chrome, excluded from word-diff); section figures render only when the file exists.
- No image was sourced or installed by this build.

## Verification
- `qa/verify-cast-iron-pipe.py` exit 0, ALL PASS (after the numbered-list count fix above): word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste words only: breadcrumb/H1/badge/buttons — "home" 1, "cast/iron/pipe/water/damage/in/fort/myers" 2 each, "fl" 1, "call"/"239-356-3708" 2 each, "answered"/"24/7" 1 each); H1=1, H2=13, H3=20; FAQ 12 visible == 12 schema, text == schema 12/12; schema == paste @graph verbatim; tables 3; numbered lists 3; contrast all pairs >= 4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 paper / 7.47:1 white).
- Playwright probe (own preview server :8902, killed after): scrollW == viewport at 1440/390/320, wide [] at 1440. At 390/320 the tables measure 397/473px but sit inside `.table-wrap` (overflow-x:auto) — page scrollW stays 390/320, tables swipe inside their wrapper, same pattern as ceiling-leak/condo-leak, not a defect.
- Real tap targets >= 44px: header Call, hero Call, closing Call, float-call (buttons — none appear in the probe's small list). The probe's "small" list is inline text links only (breadcrumb Home, nav/footer links inside dropdowns/mobile menu, footer phone) — exempt-size text links, same chrome as every other page, not defects.
- Mobile menu opens at 390 (verified True + screenshot).
- Screenshots viewed with my own eyes (desktop full in 6 PIL chunks, 390 top, 320 top, 390 menu): hero (H1 wraps cleanly, accent on "in Fort Myers, FL"), intro facts list, steps 01–06, why-fail-early, signs 10 bullets, how-to-tell 01–03, all 3 tables, plumber questions, cleanup steps 01–07, living-in-house, insurance, condo stacks, FAQ 12 all open with NO H2 above them (FLAG 2 visible as built), closing CTA, footer 4 cols (address once). **Defects: NONE.** (390/320px floating-pill overlap of body text at the viewport bottom is the known fixed-element behaviour, same as ac-leak/ceiling-leak/condo-leak.)
- Probe-script note: my first slice loop used a 900px clip height, so the first "slices" had gaps; re-sliced the full-page PNG with PIL into 6 true chunks and viewed all of them — no section went unseen.

## Files
- `src/pages/cast-iron-pipe.astro`, `src/data/cast-iron-pipe-schema.json`, `qa/verify-cast-iron-pipe.py`, `qa/FINDINGS-cast-iron-pipe.md`
- Evidence: `qa/shots/cast-iron-pipe/` (desktop-full.png + 6 PIL chunks, desktop-top.png, mobile-390-top.png, mobile-320-top.png, mobile-390-menu.png, probe.json)
- NOT updated: `qa/PROGRESS.md` — the image integrator holds it modified in the working tree (in-flight) and the page-9 builder is running in parallel; editing it now risks clobbering their in-flight changes. The parent should fold this page-8 entry into PROGRESS.md after the integrator lands. This findings file is the complete record meanwhile.

## Call button after intro - retrofit 2026-11-30 (owner's standing rule)
- Owner's order 2026-11-30 ~02:54 PKT ("har intro kye baad call button lazmi"): a real Call button MUST follow every intro. Retrofit: a `btn-call` button ("Call 239-356-3708", tel:+12393563708, exact hero markup, no hero-note) added inside the INTRO section, immediately after the 6-bullet facts list (the intro's last element) and before the first content H2. No paste words changed; the button text repeats paste words only, so the word-diff still passes (verifier exit 0, no verifier change needed).
- Verified: rebuild + qa/verify-cast-iron-pipe.py exit 0; retrofit probe (qa/probe-cta.py) PASS - intro button 277x56 at 1440 (tap target >=44px), scrollW 1440/390/320. Screenshots viewed (desktop intro crop): button styled like the hero button, correct spacing below the bullets, no overflow.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| cast-iron-pipe-camera.jpg | 640x295 | LFIcRlAOFw0 @ f003 (t≈20) | A sewer camera view looking down a dark scaled and corroded cast iron drain pipe | INSTALL as-is |
| cast-iron-pipe-cleanup.jpg | 480x260 | 5Vl67YD38fQ @ t=60 | A technician carrying flood cut drywall past exposed studs with a dehumidifier and a wet vacuum | INSTALL as-is |
| cast-iron-pipe-hero.jpg | 360x270 | 9x3THMb7bfI @ t=35 | A trench with a new white PVC elbow and an old dark cast iron pipe stub | INSTALL, alt corrected: no brick house visible in the tight trench crop (see INSTALL-VERDICTS.md) |

## Images (full-res pilot) — 2026-11-30, local only <!-- images-fullres-pilot -->

Full-resolution photo replaces the round-2 fallback. Source: cloud-browser screenshot of YouTube video 9x3THMb7bfI at exactly 0:35 (1080p), vertical video, player frame cropped to 4:3 (437,380,965,776). Old 360x270 → new 528x396 (1.47x linear). QA by viewed pixels at 100%: sharp, scene matches the alt (trench with a new white PVC elbow and an old dark cast-iron stub at the left), no captions, no overlays, no player chrome in the crop. Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads), nearest aHash dist 20. EXIF: ImageDescription only, no GPS, no XMP. Alt unchanged; img tag width/height set from the real file size. Verifier exit 0; overflow 0 at 1440/390/320; image loads (naturalWidth 528). Install script: `qa/images/install-fullres-pilot.py`. Full pilot report: `qa/FINDINGS-fullres-pilot.md`.

## Images (full-res batch 1) — cleanup figure HELD, 2026-11-30 <!-- images-fullres-batch1 -->

`cast-iron-pipe-cleanup.jpg` (480x260) was NOT replaced. The batch-1 capture
(5Vl67YD38fQ @ 0:59, 480p max) is not genuinely better by viewed pixels: the
technician is heavily motion-blurred bending over, and the shot carries the
player control bar + a "Settings" tooltip; the installed frame (same video,
t=60) shows him from behind, carrying drywall past the exposed studs, sharp.
Same 480p source, no honest resolution gain. The installed file stays; a
better frame needs a different video or a still moment. Verifier exit 0
(unchanged). Full batch-1 report: `qa/FINDINGS-fullres-batch1.md`.

## Images (full-res batch 5) — camera figure installed, 2026-11-30 <!-- images-fullres-batch5 -->

`cast-iron-pipe-camera.jpg` replaced 640x295 with a 1464x675 full-res frame
(LFIcRlAOFw0 @ 25s, 720p max, cloud-browser batch 5; requested 20s was the
trench/monitor setup). Sewer-camera view down a dark scaled/corroded
cast-iron pipe, pipe opening centred. The burned-in "4 ft" distance overlay
(x~1010-1190, y~690-760, located by viewing the bottom-right quadrant at
100%) is excluded by ending the crop at y=675 (crop (5,0,1469,675)).
Camera-light flare washes out the bottom-left corner (in the scene, same as
the installed file). `width`/`height` on the img tag set from the real size.
Verifier exit 0. Full batch-5 report: `qa/FINDINGS-fullres-batch5.md`.

## Images (illustration round 2) — 2026-11-30 ~11:10 PKT

`cast-iron-pipe-cleanup.jpg` ILLUSTRATION INSTALLED: 480x260 (480p round-2
frame, technician heavily motion-blurred) → 1200x650 flat-3D illustration,
honestly labelled (NOT a photo). A technician carrying flood cut drywall past
exposed studs with a dehumidifier and a wet vacuum. Two hunt rounds found no
good real frame (primary HWmLP4KnaJo vertical Short; alternate TxMC4MkLPRw
static studio shot with burned-in captions); round-2 research already flagged
this slot as an illustration candidate. Alt unchanged. The dehumidifier's
small display shows tiny illegible digits (in-scene equipment readout). EXIF
ImageDescription only, no GPS/XMP, no AI metadata (fresh PIL save). Probe
FAILURES: none (overflow 0 at 1440/390/320; figure loads at 1200x650;
desktop + mobile screenshots viewed, all subjects whole). Full report:
`qa/FINDINGS-illustration-round2.md`.
