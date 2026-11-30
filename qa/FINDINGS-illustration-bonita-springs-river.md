# Illustration round 3 — bonita-springs-river (2026-11-30)

## Verdict

`bonita-springs-river.jpg`: 499x360 round-2 frame (h-YUmmO8ZFs, 360p max)
replaced with a **1200x866 flat-3D ILLUSTRATION**. Honestly labelled as an
illustration, NOT a photo — in the ledger row, in `qa/FINDINGS-bonita-springs.md`
("Images (illustration round 3)"), and here. Installed locally only; NOT pushed.

## Why an illustration

Hunt-research round 3 (2026-11-30) found NO plausible YouTube video for this
scene after 4 search rounds. The scene exists only on Facebook/Instagram reels
(a woman in camouflage waders wading a flooded Florida street; floating
blue/green dumpsters in storm surge), which the capture pipeline excludes. The
original h-YUmmO8ZFs video remains the only known YouTube source of this exact
scene, and full-res batch 5 already proved an upscale of it has LESS effective
detail (~460x360) than the installed 499x360 file. Per the owner's standing
order (2026-11-30 ~05:37 PKT — for slots with NO good real frame, CREATE a
good 3D-style illustrated image, "pyaari si", and install it), an illustration
was generated instead. The bonita-springs HERO (Brooklyn place caveat) is a
separate slot and was NOT touched.

## What was generated and installed

- Generation: `qa/images/illustrations/media-generation-bonita-springs-river-illustrat-0-0b688a8b-9f30-4951-b9fc-2f7e7762ec04.webp`
  (1920x1280, NO EXIF groups at all), prompt: a woman in waders standing in a
  flooded residential street in flat Florida, seen from behind at a natural
  distance, holding a camera up and photographing the scene, with two blue
  dumpsters floating in the brown floodwater behind her; single-story homes,
  palm trees, overcast sky; no text, no logos, no phone numbers, no legible
  license plates.
- Install: centre-cropped to the exact 499/360 ratio, LANCZOS resized to
  1200x866 (above the ~1130px display slot), JPG q85 (202,416 bytes).
  Script: `qa/images/install-illustration-round3.py` (Arizona venv python);
  staged crop viewed before install at
  `qa/images/stage-illustration-round3/bonita-springs-river.jpg`.
- Metadata: fresh PIL save strips ALL source metadata (incl. any AI metadata);
  only EXIF ImageDescription `fortmyerswaterdamagerestoration.us` written back.
  NO GPS, NO XMP (asserted by reading the file back). No reuse net run: an
  illustration has no photo to reuse.

## Pixel check (viewed at 100%)

- Woman in waders (green overalls), seen from behind with a cap and ponytail,
  holding a camera up to her face — hands natural on the camera, face not
  visible, no distortion.
- Two blue dumpsters floating in brown floodwater behind her to the right.
- Flooded residential street, single-story homes, palm trees, overcast sky.
- No text, no logos, no phone, no legible plates, no watermark.
- Minor, disclosed: the right palm tree is slightly cut at the frame edge
  (acceptable framing, same class as areas-permits' cut palm); faint hills on
  the distant horizon (the setting otherwise reads flat Florida); tiny
  illegible yellow squares on the dumpsters (in-scene markings, not text).

## Alt

UNCHANGED: "A woman in waders photographing a flooded street with blue
dumpsters floating" — the illustration shows exactly what the alt claims.
`width`/`height` on the img tag set from the real pixel size (1200x866).

## Verification

- `npm run build` exit 0 (34 pages).
- `python3 qa/verify-bonita-springs.py` — FAILURES: none.
- Probe `qa/images/probe-illustration-round3.py` (dist/ on :8943) —
  FAILURES: none. Overflow 0 at 1440/390/320. Figure loads at natural
  1200x866, displays 1130x815 @1440 (exact 499/360 ratio, no distortion) and
  342x247 @390. Probe server killed by verified PID (the PID file held a
  stale PID 12743 while the live server was 12745 — killed by the
  `ss`-verified PID, same class as batches 7–9).
- Screenshots viewed: desktop full-page + mobile-390
  (`qa/shots/illustration-round3/bonita-springs-desktop.png`,
  `bonita-springs-mobile-390.png`) and per-figure element shots at 1440 and
  390 (`river-desktop.png`, `river-mobile.png`) — the illustration sits
  cleanly between the "Why the river keeps rising" paragraph and the table on
  both, subjects whole and legible at mobile size.
- The generated source webp stays untracked in `qa/images/illustrations/`
  (same as the pilot's and round-2's illustration sources).

## Remaining

Ledger-verified after this install: 100 rows, 83 done (73 full-res photos +
10 illustrations: 3 pilot + areas-permits + 5 round 2 + 1 round 3), 17 held.
The 17 held = 1 excluded (contact-areas) + 10 no-recapture (installed photo
is the good view) + 6 still needing different videos/illustrations:
burst-pipe-hero, privacy-policy-choices, sewage-cleanup-containment,
water-removal-equipment, water-removal-surge, condo-leak-hero (its real photo
stays unless the owner orders an illustration). Hunt-research round 3
candidates for those 5 (not bonita-springs-river, which is now done) are
with the parent for the capture task.
