# FINDINGS — Illustration round 5: water-removal-equipment (2026-11-30)

## Slot
- water-removal-equipment (640x360, 16:9, on the /water-removal/ page)
- Alt: "A portable carpet extractor working on a flooded red carpet in a hallway"

## Why an illustration
Hunt round 4's browser capture (browser-task:fa93badb, 2026-11-30 11:39-11:43 PKT,
Env 1, signed out throughout, captions OFF) found NO usable real frame:
- Primary Dv4dXqIhqnI "Water Mitigation Near West St Paul, MN" (0:30, 1080p HD):
  checked the whole video — it contains NO live footage of any extractor working
  on flooded carpet, only graphic slides (title, Dri-Eaz dehumidifier product
  graphic), a blank transition at ~0:15, a dark circular inset at ~0:17 with
  burned-in text "Severe basement flooding, structural moisture", and an ending
  slide with burned-in "Helpline: (651) 304-6190" at ~0:25-0:27.
- Alternate oPgED8gk2X4 "The Carpet Looks Dry. The Pad Underneath Is Still
  Soaked." (3:57, 2160p 4K): DOES contain sharp, well-lit extractor footage —
  best candidate ~1:55 (115s), a close-up of an extractor working on carpet/pad,
  with similar shots at ~1:10 and ~2:03 — but EVERY sampled frame carries the
  same legible third-party phone "(425) 279-7097" and "HelpMeNow.com" banner at
  bottom-right, plus burned-in chapter text at ~0:58 and ~2:55 and full-screen
  HelpMeNow ad graphics at ~1:30-1:45. As warned, not genuinely clean — no frame
  qualifies.
- The installed round-2 file (OP30okjpCko @150) DOES show the scene exactly
  (extractor on a flooded red carpet in a hallway) but is dark and somewhat soft
  (old low-light phone video). Hunt round 3's candidate for this slot
  (p1Q8YrlQB1A @1:04, HydroX Extreme Extractor on brown carpet in a basement)
  was never pixel-verified (browser screenshot i144 never saved to disk; video
  bot-blocked for download on all 6 yt-dlp clients tried).
- Per the owner's standing order (2026-11-30 ~05:37 PKT: for slots with NO good
  real frame, CREATE a good 3D-style illustrated image — "pyaari si" — and
  install it), a 3D illustration was generated and installed instead.
- This is an ILLUSTRATION, not a photo — labelled honestly as such in the
  ledger and in FINDINGS; the alt text describes the depicted scene.

## What was installed
- Generated 1920x1280 (NO EXIF groups at all): a technician seen from behind
  (cap, olive work jacket, tool belt) guiding a portable carpet extractor with
  a wide metal cleaning head across a flooded red carpet in a residential
  hallway; standing water glistening around the machine; doors both sides,
  warm indoor lighting.
- Centre-cropped to the exact 16:9 ratio, LANCZOS resized to 1280x720, JPG q85
  (148,002 bytes). Install script: `qa/images/install-illustration-round5.py`
  (Arizona venv python); staged crop in `qa/images/stage-illustration-round5/`;
  generated source stays untracked in `qa/images/illustrations/`
  (`media-generation-water-removal-equipment-illust-0-95229c88-27ac-4314-bfcf-5dacac019a4b.webp`).
  One script hiccup, fixed in-round: the generation's filename stem is
  truncated to "illust" (not "illustr") — the script's GEN constant was
  corrected to the actual on-disk filename before staging.
- Viewed at 100% (staged crop, then element shots in place): hallway with deep
  red carpet and standing water; extractor machine (dark wheeled unit, wide
  cleaning head pressed to the carpet, hose, handle) clearly working; technician
  from behind, face not visible, hand on the handle natural; no text, no logos,
  no phone, no legible markings (the machine's dials/buttons are tiny and
  illegible). No distorted faces/hands. The technician's feet and the machine's
  wheels are fully in frame.

## Alt correction: 0
Alt UNCHANGED — "A portable carpet extractor working on a flooded red carpet
in a hallway" — the illustration shows exactly what the alt claims.
`width`/`height` set from the real pixel size (1280x720).

## Metadata
Fresh PIL save strips ALL source metadata (incl. any AI metadata); only EXIF
ImageDescription `fortmyerswaterdamagerestoration.us` written back. NO GPS, NO
XMP (asserted by reading the file back). No geo-tags (inner page).

## Verification
- `npm run build` exit 0 (34 pages).
- `python3 qa/verify-water-removal.py` — FAILURES: none.
- Probe `qa/images/probe-illustration-round5.py` (dist/ on :8945) — FAILURES:
  none. Overflow 0 at 1440/390/320. Figure loads at natural 1280x720, displays
  1130x636 @1440 (exact 16:9, no distortion) and 342x193 @390. Probe server
  killed by verified PID 16563 (PID file matched `ss` — no stale-PID repeat).
- Screenshots viewed: desktop full-page + mobile-390 (the mobile shot is
  390x25768, so it was viewed as a 50% downscale, same as round 4's oversized
  mobile shots; the figure was verified at 100% in the staged crop) — the
  illustration sits cleanly under "What equipment is used for water extraction
  in Fort Myers homes?" on both, subjects whole and legible at mobile size.
- No reuse net run: an illustration has no photo to reuse. Tracked tree clean
  after commit.

## Remaining (ledger-verified from disk)
100 rows: 87 done (73 full-res photos + 14 illustrations: 3 pilot +
areas-permits + 5 round 2 + 1 round 3 + 3 round 4 + 1 round 5) + 13 held.
Fallback count is 0 (grep: 0 remaining `INSTALL as-is` / `INSTALL, extra crop`
rows). The 13 held = 1 excluded (contact-areas) + 11 no-recapture (installed
photo is the good view) + 1 still needing a different video/illustration:
condo-leak-hero (its real photo stays unless the owner orders an illustration).
