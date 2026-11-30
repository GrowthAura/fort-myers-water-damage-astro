# People-fix — About slots (wave 1, deferred pair) — 2026-11-30 ~13:2x PKT

Design round committed (3828c36); about.astro freed. The 2 deferred slots
replaced + their alts applied NOW in about.astro (the ONLY .astro file
touched in wave 1). Width/height already matched the exact file dims
(1200x650, 1458x820), so no width/height change was needed.

## about-work.jpg (b, illustration, 1200x650)
- Old: two workers (hi-vis vest + cap, blue shirt + cap, from behind/side)
  in a basement room with an orange wet vacuum and a green dehumidifier
  and flood cut baseboards.
- New: ILLUSTRATION, same scene minus the workers — basement room,
  orange wet vacuum with yellow hose, green dehumidifier, flood cut
  baseboards with exposed studs + insulation, drywall sheets, toolbox.
  Generated 1920x1280 (`qa/images/illustrations/media-generation-media-generation-about-work-no-0-7a170535-2f3a-4782-8ea8-4f301af32216.webp`),
  centre-cropped (0,120,1920,1160) to 1200:650, LANCZOS resized, JPG q85.
  Viewed at 100%: no person, no text, no logos, no phone. Reuse net:
  0 exact md5, nearest aHash 14 (hero-about).
- Alt: "Two workers in a basement room with an orange wet vacuum and a
  green dehumidifier and flood cut baseboards" -> "A basement room with
  an orange wet vacuum and a green dehumidifier and flood cut baseboards"
  (applied in about.astro line 124).

## about-guides.jpg (c, real photo, 1458x820)
- Old: hands + forearm (hi-vis sleeve) holding a phone; the phone screen
  shows another hand holding a moisture meter. Source video GUecuymrTVM
  @143s (cloud-browser 2160p 4K). Hand-on-meter shot: cannot be
  re-cropped without losing the meter. The only real-frame path (yt-dlp
  android f18, 640x360) would be a 2.28x upscale into this large body
  slot — soft, below the best-ever bar — so per the wave decision rule
  (large body slots -> illustration) it is an ILLUSTRATION.
- New: ILLUSTRATION, meter alone — digital moisture meter with its
  display showing a reading, resting against a damp wall above a
  baseboard, blue air mover nearby. Generated 1920x1280
  (`qa/images/illustrations/media-generation-media-generation-about-guides-0-9352ffe6-fae9-4b83-ad6d-e9c480c73212.webp`),
  centre-cropped (0,100,1920,1179) to 1458:820, LANCZOS resized, JPG q85.
  Viewed at 100%: no person, no hand, no phone, no text, no logos.
  Reuse net: 0 exact md5, nearest aHash 12 (hero-sewage-cleanup).
- Alt: "A technician holding a phone showing a photo of a moisture meter
  reading" -> "A digital moisture meter showing a reading against a damp
  wall with a blue air mover nearby" (applied in about.astro line 198).

## Verification
- `npm run build`: 34 pages, Complete.
- `qa/verify-about.py`: FAILURES: none.
- about.astro diff: exactly 2 lines (the 2 alts), nothing else.
- Alt queue: the 2 About rows moved from the pending table to the
  "Applied in wave 1" section — wave 2 must NOT re-apply them.

Manifest: `qa/images/stage-people-fix-wave1/manifest-about.json`
