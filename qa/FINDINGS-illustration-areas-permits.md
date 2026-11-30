# FINDINGS — areas-permits ILLUSTRATION (owner-ordered, 2026-11-30)

**Date:** 2026-11-30 ~10:50–10:55 PKT. **Slot:** `areas-permits.jpg` on `/areas/`
(the hub page, permits section). **Status: local only, NOT pushed.**

## Why an illustration

The installed round-2 file was the mid-dissolve ghosted frame — round-2's
weakest frame on the site (a SERVPRO truck doubled by a dissolve). Full-res
batch 7 held it: the new cloud-browser frame (ANsiGdDGyT8 @ 30s, 1080p) shows
the SERVPRO truck on a DRY street (not flooded) AND carries a legible
third-party phone number "480-503-2090" (SERVPRO of Phoenix) on the truck
door, proven by viewing the door region at 100%
(`qa/images/stage-batch7/areas-permits-phone-zoom.png`); no 16:9 crop can
exclude it. Hunt round 1's research (4 search rounds) then found NO plausible
YouTube video of a restoration truck on a flooded street at all (SERVPRO.com
service pages only; one Instagram/Facebook reel of a green SERVPRO van stuck
in floodwater also shows "1-800-SERVPRO" branding — a phone number, so it
fails the no-legible-phone rule; AP flood clips show ordinary vehicles and
are AP-restricted).

The owner's standing order (2026-11-30 ~05:37 PKT) covers exactly this case:
for slots with NO good real frame, CREATE a good 3D-style illustrated image
("pyaari si", proper image type) and install it. This is the 4th illustration
on the site (after the pilot's appliance-leak-hero, bonita-springs-hero and
vacant-home-rooms) — and, like those, it is HONESTLY LABELLED as an
illustration here, in the ledger and in the page FINDINGS. It is NOT a photo.

## The illustration

- Generated 2240x1120 (media pipeline), 3D-style: a plain green restoration
  truck with NO logos, NO text and NO markings, parked on a flooded
  residential street in flat Florida — single-story homes, palm trees, brown
  floodwater covering the road, overcast sky. No people, no text, no
  watermark, no legible license plates.
- Source generation file (untracked working material, same as the pilot's):
  `qa/images/illustrations/media-generation-areas-permits-illustration-0-c4ccc222-6f2d-42b0-ad79-4cb6fbf7d61f.webp`
- Centre-cropped 16:9 (124,0,2115,1120) from the 2240x1120 generation,
  LANCZOS resized to **1280x720**, saved JPG q85 (181,675 bytes).
- Viewed at 100% (`public/images/areas-permits.jpg`): truck whole (front
  bumper to rear, roof rack with ladder + black rolls fully in frame), no
  text, no logos, no phone, no people, no watermark. The right palm tree is
  slightly cut at the frame edge — acceptable framing.
- Metadata: fresh PIL save strips ALL source metadata (incl. any AI
  metadata); only EXIF ImageDescription
  `fortmyerswaterdamagerestoration.us` written back. NO GPS, NO XMP
  (asserted by reading the file back).

## Alt correction (explicit)

- OLD alt: "A SERVPRO truck on a flooded residential street in Fort Myers"
- NEW alt: "A green restoration truck on a flooded residential street"
- The old alt claims a brand (SERVPRO) and a place (Fort Myers) that an
  unbranded illustration cannot show, so the alt now describes only what the
  pixels show. (Note: this departs from the pilot's alt-unchanged practice —
  the pilot illustrations' alts described generic scenes with no brand
  claim; this slot's alt carried a brand + place claim, so it had to change.)
- `width`/`height` on the img tag set from the installed file's real pixel
  size (1280x720). The areas verifier does not gate alt text (confirmed by
  grep — no `alt` checks in `qa/verify-areas.py`), so the word-diff is
  unaffected; the verifier still passes (see below).

## Verification

- `npm run build` exit 0 (34 pages).
- `python3 qa/verify-areas.py` — FAILURES: none.
- Probe `qa/images/probe-illustration-areas-permits.py` (dist/ on :8941,
  Playwright bundled Chromium) — FAILURES: none. Overflow 0 at 1440/390/320.
  Figure loads at natural 1280x720, displays 1130x636 @1440 (exact 16:9,
  no distortion) and 342x193 @390.
- Screenshots viewed: `qa/shots/illustration-areas-permits/areas-desktop.png`
  (1440 full-page) and `areas-mobile-390.png` (390 full-page) — figure crops
  `areas-desktop-figure.png` / `areas-mobile-figure.png` viewed: the
  illustration sits cleanly between the permits paragraph and the table on
  both, truck whole and legible at mobile size, no cropping of the truck,
  no overflow.
- No reuse net run: an illustration has no photo to reuse; the replaced
  ghosted frame stays in git history only.
- Probe server killed by verified PID 9219 (PID file matched the live
  server this time — no stale-PID repeat of batches 7–9).

## Records

- Ledger row `areas-permits.jpg`: 1280x720, source ILLUSTRATION, alt as
  above, verdict ILLUSTRATION INSTALLED 2026-11-30.
- `qa/FINDINGS-areas.md`: "Images (illustration round)" section appended.
- Probe script: `qa/images/probe-illustration-areas-permits.py`.
