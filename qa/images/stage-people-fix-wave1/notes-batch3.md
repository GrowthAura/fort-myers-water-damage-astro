# People-fix wave 1, batch 3 — MIXED SET notes (2026-11-30)

Coordinator batch: 6 slots (4 illustrations + 2 real frames). Staged only;
nothing installed into `public/images/`, no .astro/CSS/Layout touched, ledger untouched.

## 1. estero-pays.jpg — STAGED, 1351x760, 96,048 bytes
- Source: flat-3D illustration generated 2026-11-30,
  `qa/images/illustrations/media-generation-estero-pays-illustration-wave1-0-f991e8ac-b078-430e-ace3-eda7b1181da5.webp` (1920x1280).
- Crop: centre-crop to 16:9, LANCZOS resize to 1351x760, JPG q85.
- QA (viewed at 100%, source and staged): opened wall, blue riser pipe, pink
  insulation, wooden studs. No person, no text/logos/phone/watermark. PASS.
- Reuse: `reuse_check.py` 0 exact md5, nearest aHash8 dist 19 (>10). md5 not a
  duplicate of any other installed `public/images` file. PASS.
- Old alt: "An opened wall with a blue riser pipe and a technician standing beside it"
- New alt (wave 2 queue): "An opened wall with a blue riser pipe and pink insulation between wooden studs"

## 2. estero-season.jpg — STAGED, 1351x760, 75,776 bytes
- Source: flat-3D illustration generated 2026-11-30,
  `qa/images/illustrations/media-generation-estero-season-illustration-wav-0-fd2bd736-9d04-4355-b3d3-41a1192a9088.webp` (1920x1280).
- Crop: centre-crop to 16:9, LANCZOS resize to 1351x760, JPG q85.
- QA (viewed at 100%, source and staged): stained ceiling, blue moisture meter
  pressed against the stain. No person, no text/logos/phone/watermark. PASS.
  (The meter floats against the ceiling with no hand holding it; that is the
  intended no-person composition.)
- Reuse: 0 exact md5, nearest aHash8 dist 23 (>10). md5 not a duplicate of any
  other installed file. PASS.
- Old alt: "A man pressing a moisture meter to a stained ceiling in a home"
- New alt: "A stained ceiling with a blue moisture meter pressed against the stain"

## 3. floors-drying.jpg — STAGED, 1351x760, 96,840 bytes
- Source: flat-3D illustration generated 2026-11-30,
  `qa/images/illustrations/media-generation-floors-drying-illustration-wav-0-bb3c52f5-1f1a-4943-b452-34cc5ac9ff1a.webp` (1920x1280).
- Crop: centre-crop to 16:9, LANCZOS resize to 1351x760, JPG q85.
- QA (viewed at 100%, source and staged): hardwood floor, yellow air mover,
  blue dehumidifier behind it. No person, no text/logos/phone/watermark. PASS.
- Reuse: 0 exact md5, nearest aHash8 dist 11 (>10). md5 not a duplicate of any
  other installed file. PASS.
- Old alt: "A man kneeling beside a yellow air mover on a hardwood floor with a blue dehumidifier behind him"
- New alt: "A yellow air mover on a hardwood floor with a blue dehumidifier behind it"

## 4. terms-use.jpg — STAGED, 1476x830, 75,376 bytes
- Source: flat-3D illustration generated 2026-11-30,
  `qa/images/illustrations/media-generation-terms-use-illustration-wave1-0-095e2fe9-b073-4425-872c-262cc1e8853a.webp` (1920x1280).
- Crop: centre-crop to 16:9, LANCZOS resize to 1476x830, JPG q85.
- QA (viewed at 100%, source and staged): doorway, blue hand pump at the
  threshold, water on the floor, open crawlspace beside the doorway. No person,
  no text/logos/phone/watermark. PASS. (The pump renders as a blue hand pump
  rather than an electric submersible; scene still matches the brief.)
- Reuse: 0 exact md5. Nearest aHash8 dist = 10 to `hero-sewage-cleanup.jpg`
  (Fort Myers PHP corpus) — ADJUDICATED NOT A REUSE: 16x16 aHash dist 75/256
  (same photo would be 0-2/256), and viewed side by side the corpus file is a
  REAL photo of a worker in a white suit vacuuming sewage in a bathroom, a
  completely different image from this flat-3D doorway illustration. The 8x8
  dist 10 is a coarse-hash coincidence (both bright, light-toned). md5 not a
  duplicate of any other installed file. PASS with adjudication.
- Old alt: "A man standing in a doorway holding a tool with a blue pump at his feet and water on the floor"
- New alt: "A doorway with a blue pump and water on the floor beside an open crawlspace"

## 5. flood-cleanup-reentry.jpg — STAGED, 495x278, 8,092 bytes
- Source: YouTube U6lEVpn-SzQ, ledger timestamp 10s. Downloaded with yt-dlp
  android client, format 18 (360x640 PORTRAIT, 426s duration). Frames extracted
  0-70s at 1fps; contact sheets `sheet-U6lEVpn-SzQ-1..4.jpg` viewed.
- Scrub: t=9-22s is the man in the blue suit + respirator (selfie, forbidden);
  t=34-35s shows his blue-booted feet (avoided); t=40-69s is dark flashlight
  footage. Picked t=5s: open doorway into the home interior, floor mat at the
  threshold, no person, no text/logos/watermark/player chrome. Viewed at 100%.
- Crop: portrait source cannot fill a landscape slot without a band crop:
  16:9 band y=280-482 (doorway + mat), LANCZOS to 495x278 (1.375x upscale),
  JPG q85. Two candidate bands viewed at 100%; y=280-482 chosen (mat visible,
  doorway readable); y=180-382 rejected (mostly dark wall).
- QUALITY CAVEAT (honest): the frame is dark and soft, and the 360px-wide
  source is upscaled to 495px. It is a legitimate no-people frame of the same
  home-entry scene, but it is the weakest image in this batch. The small slot
  (495x278) limits how visible that is.
- Reuse: 0 exact md5, nearest aHash8 dist 18 (>10). md5 not a duplicate of any
  other installed file. PASS.
- mp4 deleted after extraction; frames + sheets kept in the stage dir as evidence.
- Old alt: "A man in a blue protective suit and a full face respirator entering a home"
- New alt: "An open doorway into a home interior with a floor mat at the threshold"

## 6. fort-myers-beach-reentry.jpg — STAGED, 640x360, 54,678 bytes
- Source: YouTube COvfTSpnWrU, ledger timestamp ~60s. Downloaded with yt-dlp
  android client, format 18 (640x360, 265s). Frames extracted 0-120s at 1fps;
  contact sheets `sheet-COvfTSpnWrU-1..6.jpg` viewed.
- Scrub: most of 0-120s is the man (selfie / white suit working). t=59s and
  t=60-63s exterior debris shots each carry a person (hi-vis worker at the far
  right edge at 59s; small figures on the crane at 60-63s) — all rejected.
  t=84-85s stilt-house exteriors also show a figure on the stairs — rejected.
  Picked t=6s: storm debris piles (panels, fridge, stove) in a yard with
  damaged homes behind, no person, no text/logos/watermark/player chrome.
  Viewed at 100%. 640x360 source fills the 640x360 slot exactly; direct save
  JPG q85, no crop.
- Reuse: 0 exact md5, nearest aHash8 dist 15 (>10). md5 not a duplicate of any
  other installed file. PASS.
- mp4 deleted after extraction; frames + sheets kept in the stage dir as evidence.
- Old alt: "A man in a white shirt, a respirator and red ear protection with storm debris and a damaged home behind him"
- New alt: "Storm debris piled in a yard with damaged homes behind it"

## Still-open slots
None. All 6 slots staged.

## Files
- Staged: `qa/images/stage-people-fix-wave1/{estero-pays,estero-season,floors-drying,terms-use,flood-cleanup-reentry,fort-myers-beach-reentry}.jpg`
- Manifest: `qa/images/stage-people-fix-wave1/manifest-batch3.json`
- Evidence: `qa/images/stage-people-fix-wave1/sheet-U6lEVpn-SzQ-*.jpg`,
  `sheet-COvfTSpnWrU-*.jpg`, `frames-U6lEVpn-SzQ/`, `frames-COvfTSpnWrU/`
  (mp4s deleted per method; other coordinators' files in the same stage dir
  were not touched).
- Generation sources: `qa/images/illustrations/media-generation-*-wave1-0-*.webp`

## Coordinator re-do — flood-cleanup-reentry.jpg (2026-11-30 ~13:3x PKT)

The staged real frame (U6lEVpn-SzQ @5s, portrait band crop, 1.375x upscale)
was a legitimate no-people frame of the same home-entry scene, but the
coordinator judged it too dark and soft even at this small slot (495x278)
to meet the best-ever bar — the child's own notes flagged it as "the
weakest image in this batch". The video was already fully scrubbed
(t=9-22s man, t=34-35s feet, t=40-69s dark flashlight footage), so no
better real frame exists in it. Per the task rule (no good real frame ->
illustration), re-done as a flat-3D illustration: open doorway into a home
interior with a floor mat at the threshold, hallway with water damaged
walls beyond. Generation
`qa/images/illustrations/media-generation-media-generation-flood-cleanup-0-4a4e88c5-55b2-4415-8043-dc5cdff14e76.webp` (1920x1280), viewed at
100%: no person, no text, no logos, no phone. Cropped with a downward
bias (0,167,1920,1245) so the floor mat — the alt subject — stays whole,
LANCZOS resized to 495x278, JPG q85. Staged crop re-viewed at 100%.
Manifest `source` updated to the illustration; `new_alt` unchanged (it
describes the illustration exactly). Reuse net re-run on the new staged
file before install.
