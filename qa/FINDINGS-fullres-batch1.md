# Images (full-res batch 1) — 7 installed, 2 held, 2026-11-30

Cloud-browser batch-1 task `browser-task:79861644-29a2-521a-8b04-8d4a9f70dab1`
(Env 1, 12 min, captions off, signed out) captured 9 frames. This round is the
PROPER QA pass the owner ordered: every frame was adjudicated by viewed pixels
against its ledger alt, cropped to the player frame only, and installed only
where genuinely better. Install script: `qa/images/install-fullres-batch1.py`.

## Source-note (important for the next batch)

Batch 1 produced **no `look.3.png` files** (unlike the pilot). Its captures are
the `look.0.jpg` full-browser shots — one per browser step, ~141 in total under
`~/workspace/.hatch-browser/snapshots/browser-task:79861644-.../`, each with a
`manifest.json` carrying the YouTube URL + timestamp. The capture for each slot
is the **last look of that video's segment** in the manifest timeline (the
browser's final verified view before moving to the next video). Timeline
(UTC): U6lEVpn-SzQ 00:52:59–00:53:20, CtNsrCV_R3k 00:53:30–00:54:02,
22nuvW5z1tQ 00:54:08–00:54:33, 9fTzXVIQDBY 00:54:41–00:55:17,
Ti0BuZ354is 00:55:25–00:55:47, 5Vl67YD38fQ t=20 00:55:53–00:56:16,
DZI6TnF-fK4 00:56:22–00:58:03, 5Vl67YD38fQ t=60 00:58:10–00:58:40,
ANsiGdDGyT8 00:58:47–01:04:57 (scrubbing). The three `look.1.png` files
(01:01:18, 01:01:21, 01:03:21) are player-element shots from the areas scrub;
the 01:03:21 one (1000x600) shows the same 0:37 frame as the last look and was
not used — the 1919x998 last look is higher resolution.

## Verdict table

| # | Slot | Source | Old px | New px | Verdict |
|---|------|--------|--------|--------|---------|
| 1 | flood-cleanup-reentry.jpg | U6lEVpn-SzQ @ 0:10, 1080p | 360x202 | 495x278 (16:9) | INSTALLED |
| 2 | commercial-hero.jpg | CtNsrCV_R3k @ 0:11, 2160p 4K | 354x266 | 747x560 | INSTALLED (banner cropped out) |
| 3 | estero-hero.jpg | 22nuvW5z1tQ @ 0:04, 1080p | 360x270 | 787x590 | INSTALLED (banner cropped out) |
| 4 | lehigh-acres-hero.jpg | 9fTzXVIQDBY @ 1:09, 1080p Premium | 384x288 | 880x660 | INSTALLED (watermark cropped out) |
| 5 | water-removal-hero.jpg | Ti0BuZ354is @ 0:30, 1080p | 393x295 | 907x680 | INSTALLED (logo + controls cropped out) |
| 6 | about-work.jpg | 5Vl67YD38fQ @ 0:21, 480p max | 480x260 | — (kept) | HELD — not genuinely better |
| 7 | vacant-home-hero.jpg | DZI6TnF-fK4 @ 0:44, 1080p | 421x300 | 856x642 | INSTALLED (banner cropped out) |
| 8 | cast-iron-pipe-cleanup.jpg | 5Vl67YD38fQ @ 0:59, 480p max | 480x260 | — (kept) | HELD — not genuinely better |
| 9 | areas-hero.jpg | ANsiGdDGyT8 @ 0:37, 1080p | 480x360 | 856x642 | INSTALLED (tooltip + cursor cropped out) |

All 7 installs: JPG q85, no upscaling (native crop size), EXIF ImageDescription
`fortmyerswaterdamagerestoration.us` only, NO GPS, NO XMP (asserted by the
install script). Alts corrected ONLY where the crop excludes an element the old
alt named (commercial, lehigh-acres, vacant-home); unchanged elsewhere.
`width`/`height` on all 7 img tags set from the files' real pixel sizes.

## Per-slot proof (viewed pixels, measured rows)

### 1. flood-cleanup-reentry — INSTALLED 495x278
Vertical video (player x436–931, y68–945). Man in a blue suit + full-face
respirator, close-up — matches the ledger alt exactly. 16:9 crop
(436,250,931,528): respirator + eyes preserved, head top clipped (same as the
round-2 crop, disclosed there too); the bright window glare top-right is the
real scene, not an overlay. Player controls (progress bar y≈890) are below the
crop. The "-5" seek overlay sits outside the player rect. 1.38x wider than the
installed 360x202. Note: the figure slot displays at 1132px wide on desktop,
so this file is still upscaled ~2.29x in display (same class as the round-2
figures) — the next full-res pass cannot beat 495px wide from this vertical
source; a different video would be needed for a wider re-entry frame.

### 2. commercial-hero — INSTALLED 747x560 (banner cropped out)
The burned-in banner "Water damage also affected eight offices" is a full-width
white box, top row measured y=638. It is present at 0:06, 0:11 AND 0:16 —
verified on two extra looks from the segment (00:53:30 still loading; 00:53:44
at 0:16 shows the banner + building icons + an open Quality menu, and the
person is gone there). **No banner-free frame exists in this scene near 0:10**,
as the browser reported. Crop (16,68,763,628) ends 10px above the banner top
and keeps the taped doorway + plastic sheeting + the presenter's gesturing hand;
the person at the right (x≈960–1070) is out of frame. Alt corrected to "An
office with plastic containment taped over a doorway" (the "and a person at
the right" clause dropped — the crop no longer shows one). The "+5" seek
overlay and the cursor are in the right region, also excluded. Crop viewed at
100%: no banner pixels, no overlay.

### 3. estero-hero — INSTALLED 787x590 (banner cropped out)
The blue banner "Water coming through your ceiling" spans the full width, top
row measured y=668 (mean B−R jumps −5 → 76). It is present at 0:01
("Ceiling Leaking Right Now?"), 0:04 and 0:09 — verified on two extra looks
from the segment. **No banner-free frame exists in this opening ceiling shot.**
Crop (170,68,957,658) ends 8–10px above the banner top and keeps the torn
ceiling hole, water stains, peeling paint and the hanging bucket — the alt
matches exactly, unchanged. Left edge x=170 clears the "-10" seek overlay
(rightmost x=150, measured); right edge x=957 clears the "WATER DAMAGE
RESTORATION BROOKLYN" channel logo (x>1210). Crop viewed at 100%: no banner,
no logo, no overlay.

### 4. lehigh-acres-hero — INSTALLED 880x660 (watermark cropped out)
Blue well pressure tank (WELL-X-TROL label) + presenter in a blue shirt with
his hand on the tank + block wall — matches the scene, clean and sharp. The
"THE FAMILY Handyman" watermark (leftmost measured x=924) is cleared by the
crop's right edge (x=896). The water heater is out of frame, so the alt drops
that clause: "A blue well pressure tank against a block wall with a presenter
gesturing". Disclosed: the small "Laurel McCullough Well Drilling, Inc." sign
on the control box and the "WELL-X-TROL" tank label are real equipment labels
in the scene (same class as the DRI-EAZ branding caveat on burst-pipe-drying,
not a blocker). Crop viewed at 100%: no watermark.

### 5. water-removal-hero — INSTALLED 907x680 (logo + controls cropped out)
Flooded commercial space, red wall, debris, standing water with reflection,
worker with the extraction hose — matches the alt exactly, unchanged. Crop
(16,68,923,748): the SERVPRO logo (leftmost measured x=1116) is cleared by
the right edge; the progress bar (rows y=759–762) is cleared by the bottom
edge. Disclosed: the worker's head is out of frame in the SOURCE at 0:30 (low
camera angle — the frame cuts him at the shoulders); that is the video's own
framing, not a crop artifact. No crop of this moment can include his head.
Crop viewed at 100%: no logo, no progress bar, no controls.

### 6. about-work — HELD (480x260 kept)
The new capture (5Vl67YD38fQ @ 0:21, 480p max — the highest this video
serves) is NOT genuinely better than the installed 480x260 by viewed pixels:
same 480p source, the crouching worker's arm is motion-blurred mid-swing and
the standing worker's face is a smeared blob, while the installed frame (same
video, t≈20) shows both workers still and clean. The browser screenshot is a
1.37x upscale of the 480p source (video displayed 1175px wide vs 854 native),
so there is no honest resolution gain either — installing it would swap a
cleaner moment for a blurrier one at the same true resolution. The installed
file stays. A better frame needs a different video, or a still moment from
this one (the 0:20–0:21 window is all motion).

### 7. vacant-home-hero — INSTALLED 856x642 (banner cropped out)
The burned-in banner "REMOVE WET OR DAMP BELONGINGS" is a full-width white
lower-third, text top row measured y=724 (pure-white pixel count jumps
~25 → 227). Present at 0:41, 0:44 and 0:46 — **no banner-free frame in this
scene**, as the browser reported. Crop (499,68,1355,710) ends 12–14px above
the text top and keeps the man gesturing + the futon + debris on the floor +
bookshelves/windows; the dresser (left, x≈60–460) is out of frame, so the alt
drops it: "A man standing in a muddy living room with a futon and debris on
the floor after a flood". Disclosed: the man's feet are slightly clipped at
the bottom edge. Crop viewed at 100%: no banner pixels.

### 8. cast-iron-pipe-cleanup — HELD (480x260 kept)
The new capture (5Vl67YD38fQ @ 0:59, 480p max) is NOT genuinely better: the
technician is heavily motion-blurred bending over (his whole upper body is a
smear), and the shot carries the player control bar + a "Settings" tooltip.
The installed 480x260 (same video, t=60) shows the technician from behind,
carrying drywall past the exposed studs, sharp. Same 480p source, no honest
resolution gain (screenshot is an upscale of the 480p source). The installed
file stays. A better frame needs a different video or a still moment.

### 9. areas-hero — INSTALLED 856x642 (tooltip + cursor cropped out)
The gutted-room/bathtub scene IS at 0:37 — found by scrubbing the full 1:15
video in 5-second steps, then finer (0:34/0:35 is a worker close-up, 0:39 cuts
to an aerial exterior). This overturns the pilot's rejection a second time
(the pilot's t=35 sampling missed it; the install coordinator's QA already
overturned it once from the round-2 file). Frame: gutted room, flood-cut
walls, exposed studs, white bathtub centre-right, air mover in the doorway —
matches the alt exactly, unchanged. Crop (379,68,1235,710) clears three
measured hazards: the "Settings" tooltip (top row y=727), the progress bar
(rows y=759–762), and the mouse cursor (black arrow, x1240–1247, y638–651 —
right edge sits 5px left of it). The FIRST areas crop (515,68,1355,698) caught
the cursor and was rejected + rebuilt — the v2 crop was re-verified by row
scan (0 grey tooltip pixels in the bottom 30 rows) and viewed at 100%.
The pilot's standby illustration (`qa/images/illustrations/areas-hero-illustration-960x720.jpg`)
remains uninstalled.

## Reuse net (fresh disk reads, before install)

- vs the 99 PHP images (`qa/images/reuse_check.py`, corpus re-read from disk):
  **0 exact md5 matches** on all 7 crops. One close aHash flag —
  flood-cleanup-reentry vs `map-cape-coral.jpg`, dist=10 — adjudicated a FALSE
  POSITIVE by full-size viewed pixels: the corpus file is a Google map of Cape
  Coral, obviously not the same photo (bright-with-dark-regions coincidence).
  All other nearest distances 12–25.
- vs the 107 installed Astro images (8x8 aHash, own old files excluded):
  closest is estero-hero vs `ceiling-leak-hero.jpg`, dist=10 — adjudicated a
  FALSE POSITIVE by full-size viewed pixels: the ceiling-leak hero shows a
  different ceiling with a clean square cut-out hole, no bucket, no stains;
  the estero crop shows a torn irregular hole with stains, peeling paint and
  a bucket. Different photo, different scene (similar composition: dark hole
  top-centre, light wall below). All other nearest distances 12–22.
- Pexels-ID net: not applicable — these are YouTube frames, not Pexels; the
  video IDs are recorded per slot in the ledger.

## Verification (after install)

- `npm run build` exit 0, 34 pages.
- Page verifiers exit 0, FAILURES: none — flood-cleanup, commercial, estero,
  lehigh-acres, water-removal, about, vacant-home, cast-iron-pipe, areas (all
  9 affected pages, re-run; the two held pages verify unchanged).
- Overflow probe (Playwright, throwaway server :8931, killed after): scrollWidth
  == viewport at 1440/390/320 on all 7 changed pages, 0 overflow. All 7 new
  images load with the correct natural sizes (495x278, 747x560, 787x590,
  880x660, 907x680, 856x642, 856x642). Hero slots display at 495x371 — all six
  new hero files are wider than their display size (no upscale on heroes).
  The flood-cleanup-reentry figure displays at 1132px wide, so that file is
  still upscaled ~2.29x in display (see slot 1 note).
- Screenshots viewed with my own eyes: 7/7 desktop full-page + 2/7 mobile
  tops (areas, water-removal — the two with the quirkiest frames). All 7 new
  images render in place, sharp, no banner/logo/tooltip/cursor visible. The
  mobile hero images sit below the fold (text-first stacking); the probe
  verified they load at 390/320 with correct natural sizes.
- `git diff` on the 7 page files is exactly 7 img-tag lines (alt + width +
  height only — no paste words touched). The fix+QA coordinator's parallel
  files (favicon, Layout, global.css, contact, cabinets, cast-iron-pipe pages
  + cabinets/cast-iron-pipe hero images) were left alone; the install script
  refused to touch any dirty page file outside its own 7.

## Follow-ups (not blockers)

- 82 slots remain at fallback resolution after this batch (99 round-2 files
  minus 5 pilot + 7 batch-1 installs, plus the 2 held slots still waiting).
  The next batch continues the same pattern: worst-resolution slots first.
- about-work + cast-iron-pipe-cleanup need a different video (or a still
  moment) — the 5Vl67YD38fQ 480p source cannot beat the installed frames.
- The commercial/estero/vacant-home banner scenes are now installed via
  above-banner crops; if the owner ever wants the full frames (banner and
  all), that would need a different video, not a re-crop — the banners are
  burned into every frame of those scenes.
- The pilot's areas-hero standby illustration is still uninstalled and
  remains a standby only.
