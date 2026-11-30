# FINDINGS — YouTube full-res pilot (cloud browser) + owner-ordered illustrations

**Date:** 2026-11-30 ~05:32–06:00 PKT. **Scope:** the 8 worst-resolution slots from round 2.
**Source:** cloud-browser task `browser-task:34723b39-cd56-5ef4-9e11-dfa488adedc8`
(Environment 1, 10 min, captions OFF on every video, signed out, no likes/subscribes).
**Method:** every returned screenshot was verified by viewed pixels before install —
do not trust the browser task's report blindly. Two of its claims were corrected
by this QA (see "Corrections to the browser report" below).
**Install scripts:** `qa/images/install-fullres-pilot.py` (photos),
`qa/images/install-illustrations.py` (illustrations).
**Ledger:** `qa/images/ledger-round2.md` (updated rows). **Status: local only, NOT pushed.**

## Verdict table

| slot | old px | new px | kind | source | verdict |
| --- | --- | --- | --- | --- | --- |
| cabinets-hero.jpg | 202x151 | 528x396 | photo | 3GpzCWyD4Yw @ 0:06, 1080p60 | INSTALLED |
| flood-cleanup-hero.jpg | 345x259 | 909x682 | photo | DZI6TnF-fK4 @ 0:31, 1080p | INSTALLED |
| about-hero.jpg | 336x252 | 696x522 | photo | 0INQhLXmkCs @ 0:25, 1080p | INSTALLED |
| cast-iron-pipe-hero.jpg | 360x270 | 528x396 | photo | 9x3THMb7bfI @ 0:35, 1080p | INSTALLED |
| ac-leak-hero.jpg | 480x360 | 909x682 | photo | UhdEyTKozII @ 0:21, 2160p 4K | INSTALLED |
| appliance-leak-hero.jpg | 432x324 | 960x720 | ILLUSTRATION | flat-3D, owner order 2026-11-30 | INSTALLED (photo held: poor) |
| bonita-springs-hero.jpg | 480x360 | 960x720 | ILLUSTRATION | flat-3D, owner order 2026-11-30 | INSTALLED (photo held: poor) |
| vacant-home-rooms.jpg | EMPTY (slot 24) | 1120x640 | ILLUSTRATION | flat-3D isometric, owner order 2026-11-30 | INSTALLED (slot filled) |
| areas-hero.jpg | 480x360 | 480x360 | photo (kept) | ANsiGdDGyT8 @ f008 | KEPT — illustration standby only |

**Totals: 5 full-res photos installed, 3 illustrations installed, 1 real photo kept
(illustration standby), 0 slots left poor or empty in this batch.**

## The 5 photos — QA detail

All five are crops of the video PLAYER FRAME ONLY from the browser's full-window
screenshots (`look.3.png`, 1919x1497), cut to 4:3 (the hero slot aspect), saved JPG q85,
no upscaling. Player chrome was excluded by measured rows, not by eye: the YouTube
progress-bar top row was measured at y=758–759 in the flood/ac-leak shots, so those
crops end at y=750; the about banner top was measured at y=688, so that crop ends
at y=682. Each crop was viewed at 100% before install: sharp, scene matches the
ledger alt, no captions, no overlays, no player chrome in the crop.

- **cabinets-hero** (528x396, 2.61x): white cabinet, swollen brown MDF core at the
  door's bottom edge. Vertical video (528x887 displayed); crop (437,300,965,696).
- **flood-cleanup-hero** (909x682, 2.63x): blue submersible pump into a hole in a
  wood floor. The 0:30 frame carries a burned-in title ("REMOVE WATER FROM CRAWL
  SPACE") — the capture at 0:31 avoids it; the installed crop has no burned-in text.
- **about-hero** (696x522, 2.07x): orange RIDGID air mover on a concrete slab.
  See the burned-in phone/logo verdict below.
- **cast-iron-pipe-hero** (528x396, 1.47x): trench, new white PVC elbow, old dark
  cast-iron stub at the left. Vertical video; crop (437,380,965,776).
- **ac-leak-hero** (909x682, 1.89x): rust-stained condensate drain pan under a
  ceiling air handler. HAND DISCLOSURE: the hand is fingertips-only at 0:21 (two
  fingertips touching the pan at the bottom-right corner). The 0:18 frame shows
  the full hand but carries a buffering spinner; the 0:20 frames are washed out —
  0:21 is the best clean full-res frame and the alt stays accurate. The channel's
  small red Subscribe watermark at the frame's right edge is excluded by the
  centred crop.

**Reuse net (fresh disk reads at install time):** md5 + 8x8 aHash of all 5 installed
files vs the 99 PHP images in `fort-myers-php/out/` — 0 exact md5 matches; nearest
aHash distances 19–26 (all > 10, no flags). These are YouTube frames, so no
Pexels-ID check applies.
**EXIF on all 5:** ImageDescription "fortmyerswaterdamagerestoration.us" only;
NO GPS on any (all inner pages — the homepage already holds the full 5/5 geo-tag
budget); NO XMP (asserted). Alt texts unchanged; img width/height set from each
file's real pixel size.

## About-hero burned-in phone/logo verdict

The source video (0INQhLXmkCs, "Water Damage Restoration | Flood Damage Pro",
39 seconds) has **"866-869-4167" + a "FLOOD DAMAGE PRO" logo + a "Specialized
Equipment" banner burned in throughout** — all three are fully legible in the raw
screenshot, and the number appears in every sampled moment of the video (state
shots 002506–002521 and look.3 shots 002526–002549). Installing any of those
frames whole would put another company's phone number on our site.
**Verdict: INSTALLABLE ONLY AS A CROP.** The installed crop (335,160,1031,682)
excludes all three (number y95–150, banner top y688, logo x>1240 all outside the
box) — verified absent at 100% zoom. The small "Flood Damage Pro" sticker on the
air mover body itself remains, as in the round-2 fallback — equipment branding on
the machine, not an overlay. If the owner wants zero trace of the source brand,
this slot needs a different video.

## The 2 poor photos — HELD, verified by viewed pixels

- **appliance-leak-hero** (hAdoGHGpYjY @ 1:55): 480p max, blurry with heavy
  compression artefacts, a burned-in 2008 date stamp at the bottom, and a
  washed-out smear down the right side. No sharper frame exists in that scene
  (all 10 shots of this video were reviewed). The browser's own screenshot at
  1:55 confirms all three defects. → replaced by an illustration (below).
- **bonita-springs-hero** (h-YUmmO8ZFs @ 0:10): 360p, blurry and washed out, AP
  watermarks burned in top-right (large) and bottom-right (small), both legible.
  The video is AP Archive footage from 2017; no sharper frame exists at 0:10.
  → replaced by an illustration (below).

Both fallbacks stay on disk only as history; the installed files are the
illustrations. No full-res photo install was attempted for either (installing an
upscaled 480p/360p screenshot would not be a genuine resolution improvement).

## The 3 illustrations — owner order 2026-11-30 ~05:37 PKT

His words: "jo nahi mili waha koi esi bana kr laga do like 3d type koi axhi shi
jesye wo colouring images nahi hoti", "pyaari si", "like image bhi nahi hoti lekin
us jagah wo ajta", "proper image type". So: pretty flat-3D / colouring-book style
graphics, proper image type for the slot — labelled honestly as ILLUSTRATIONS
here, in the ledger, and in each page's FINDINGS (not photos).

- **appliance-leak-hero** (960x720): laundry room — white washer, green tub of
  murky water, black hose, puddles on a concrete floor. Same scene as the alt.
- **bonita-springs-hero** (960x720): Florida-style white home, boarded windows,
  floodwater reaching the walls, palm trees, cloudy sky. Same scene as the alt.
- **vacant-home-rooms** (1120x640): isometric cutaway — inspector with a
  flashlight in the bare living room, open doorways to the kitchen and bathroom,
  bare floors, no furniture. Slot 24 FILLED (was EMPTY since round 2). The
  existsSync-gated figure now renders; no .astro edit was needed (tag already
  1120x640, alt unchanged).

Generation: 1920x1280 each, centre-cropped to the slot ratio, LANCZOS resized
(heroes 960x720, rooms 1120x640), JPG q85. Viewed at 100%: clean, no text
anywhere in any of the three. Metadata: the generated sources carried NO EXIF
at all (verified); installed files have ImageDescription only, no GPS, no XMP.
Alt texts unchanged (they describe the depicted scenes); img width/height set
from the real file sizes. md5 check: no installed file duplicates an existing
file in `public/images/`.

## Areas-hero — illustration standby, real photo KEPT

An illustration of this slot's scene was generated (flat-3D gutted room with
flood-cut walls and a bathtub, 960x720) at
`qa/images/illustrations/areas-hero-illustration-960x720.jpg` but was NOT
installed: the slot already holds a genuine real photo of exactly that scene
(480x360, ANsiGdDGyT8 @ f008), verified by viewed pixels against the installed
file. Replacing a verified real photo with an illustration would be a downgrade
against the owner's standing real-photo rule, and his order was conditional
("jo nahi mili" — where it wasn't found). It WAS found, in round 2.
If he still wants the illustration instead, the swap is one file copy.

## Corrections to the browser task's report (found by this QA)

1. **about-hero timestamp: 0:25, not 0:24.** The shot the task called its 0:24
   capture (002526) shows "0:25 / 0:39" in the player. No shot shows 0:24.
2. **areas-hero "no such scene in this video" is WRONG.** The gutted-room +
   bathtub scene IS in ANsiGdDGyT8 — proven by the installed round-2 file, which
   came from that video. The pilot's t=35 sampling missed it (its 9 shots show
   Tyvek workers, an aerial street, green air movers, a phone call, and the
   SERVPRO end card — no bathtub moment). Follow-up: re-capture the bathtub
   moment from the SAME video by scrubbing, NOT a new-video hunt.
3. **ac-leak-hero "0:20 washed out, no hand" is misleading.** The 0:18 frame
   (shot 002830.6) shows the full hand clearly — but it also carries a buffering
   spinner. The 0:20 frames are washed out. 0:21 (installed) is the best clean
   frame, hand fingertips-only.

## Verification (after install)

- `npm run build` exit 0 — 34 pages built.
- Page verifiers, all **FAILURES: none**: verify-cabinets.py, verify-flood-cleanup.py,
  verify-about.py, verify-cast-iron-pipe.py, verify-ac-leak.py,
  verify-appliance-leak.py, verify-bonita-springs.py, verify-areas.py,
  verify-vacant-home.py (9/9).
- Playwright probe on the preview (:8901, serving the new build), all 8 changed
  pages (cabinets, flood-cleanup, about, cast-iron-pipe, ac-leak, appliance-leak,
  bonita-springs, vacant-home): scrollWidth == viewport at 1440/390/320 on every
  page (overflow 0). First probe flagged 1–2 "broken" images per page — confirmed
  as lazy-loading only: after scrolling, all 3 images per page load
  (naturalWidth = the installed file's real width on every new file, including
  vacant-home-rooms 1120).
- Captions were OFF in every returned frame (confirmed in the screenshots: no
  caption text anywhere). No likes/subscribes, stayed signed out.

## Follow-ups (owner's call / next pass)

## Reproduction — illustration prompts (for regenerating any of the 4)

All four were generated with `media.generate_image` (flat-3D / colouring-book
style, landscape, "No text, no words, no letters, no numbers anywhere in the
image") from these prompts:
- appliance-leak-hero: "A pretty flat-3D style illustration, like a nice
  colouring-book style graphic for a website slot: a laundry room with a white
  washing machine, a green plastic tub full of murky water on a wet concrete
  floor, a black hose, and water puddles spreading across the floor."
- bonita-springs-hero: "A pretty flat-3D style illustration, like a nice
  colouring-book style graphic for a website slot: a Florida-style single-storey
  home with white walls and boarded windows, surrounded by floodwater reaching
  the walls, palm trees and a cloudy sky, water reflecting the house."
- areas-hero: "A pretty flat-3D style illustration, like a nice colouring-book
  style graphic for a website slot: a gutted room after a flood, the lower part
  of the walls cut away showing wooden studs, a white bathtub against the wall,
  bare concrete floor, torn drywall edges."
- vacant-home-rooms: "A pretty flat-3D style illustration, like a nice
  colouring-book style graphic for a website slot: a room-by-room inspection
  walkthrough of an empty vacant home, a person holding a flashlight checking an
  empty living room, open doorways leading to a kitchen and a bathroom, bare
  floors, no furniture."
Generated files: `qa/images/illustrations/media-generation-*.jpg` (1920x1280);
installed/standby crops are made by `qa/images/install-illustrations.py`.

- **areas-hero full-res:** re-capture the bathtub moment from ANsiGdDGyT8 by
  scrubbing (the scene is in the video; the pilot sampled the wrong moments).
  The standby illustration exists if he prefers it instead.
- **about-hero:** if zero source branding is required, this slot needs a
  different video (the current source brands every frame).
- **ac-leak-hero:** a full-hand full-res frame needs a re-capture at 0:18 with
  the video fully buffered (spinner-free), or a different moment.
- **appliance-leak / bonita-springs heroes:** the illustrations stand per the
  owner's order; if he later wants real photos there, both slots need a NEW
  video hunt (their current sources top out at 480p / 360p).
- **Remaining 91 slots:** the pilot proves the cloud-browser route works for
  full-res frames — same method (pause, highest quality, captions off, screenshot
  the player, crop to the frame, proper QA) applies to the rest.
