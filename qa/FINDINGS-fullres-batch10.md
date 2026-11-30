# YouTube full-res batch 10 — 3 installed, 6 held — 2026-11-30 (local only)

Cloud-browser capture: browser-task:d3aecc21-1a2e-50f5-af11-3b66b5e610e8,
Environment 1, 05:11-05:21 UTC (10 min), captions off, genuinely signed out
(Sign in buttons, no avatar/Create in every screenshot). 5/9 frames captured,
4 skipped per the "only good frames" rule; all adjudicated by viewed pixels
at 100% before install. Install script:
`qa/images/install-fullres-batch10.py` (Arizona venv python). Probe:
`qa/images/probe-fullres-batch10.py` (port 8940, killed by verified PID
3770 after — the PID file matched the live server this time, no stale-PID
repeat of batches 7-9).

This was the LAST re-capturable fallback batch: after batch 9, 11 fallback
slots remained, of which 2 (flood-cleanup-drying, vacant-home-drying) are
the 5Vl67YD38fQ 480p-max slots that cannot yield a genuine gain from a
re-capture. The other 9 were this batch's targets.

## Verdict table

| Slot | Old → New px | Source | Verdict |
|---|---|---|---|
| mobile-home-layers | 640x360 → **1476x830** | GfT_viEHN7M @ 100s exact, 1080p60 | INSTALLED |
| north-fort-myers-floor | 640x360 stays | iCNdHRoCags @ 91s, 1080p | HELD — giant out-of-focus arm dominates the new frame; installed wide shot is better |
| water-heater-leak-locations | 640x360 → **1476x830** | wxrlIFlKaIk @ 9s, 1080p | INSTALLED |
| fort-myers-beach-reentry | 640x360 stays | COvfTSpnWrU @ 47s, 1080p | HELD — new frame is a different scene (indoor drywall removal, white suit); installed file matches its alt and carries the storm context |
| terms-use | 640x360 → **1476x830** | DZI6TnF-fK4 @ 22s, 1080p | INSTALLED |
| privacy-policy-sharing | 640x360 stays | GUecuymrTVM @ 60s | HELD — no frame near 60s shows two technicians at an electrical panel; ledger timestamp WRONG |
| sewage-cleanup-containment | 640x360 stays | BA4J1O0wsA8 @ 28s | HELD — no technician taping plastic sheeting over a doorway in this video; ledger timestamp WRONG |
| water-removal-equipment | 640x360 stays | OP30okjpCko @ 150s | HELD — scene matches but NO GOOD FRAME (dark, shaky, motion-blurred throughout) |
| water-removal-surge | 640x360 stays | jr-2j699XF8 @ 65s | HELD — no two people wading in brown floodwater in this Reuters clip; ledger timestamp WRONG |

0 alt corrections in this batch — every alt matches its new frame. All alts
dash-free. Width/height on every img tag set from the file's real pixel size.

## Per-slot proof

### mobile-home-layers — INSTALLED 1476x830

Source shot 051242 (GfT_viEHN7M @ 100s exact, 1080p60). Floor joists and
pink insulation with decking removed under a manufactured home floor;
sharp, well-lit. The burned-in 'Most of the blocking is finished' banner
at ~1:44 was avoided by using 1:40; the staged crop was viewed at 100%
and contains no banner. Slight fisheye/warm tone, as in the source. The
installed 640x360 file was a DIFFERENT moment (a foot in a shoe and a
plaid shirt intrude on the joists); the new frame is the cleaner view of
the same subject. Bottom-right corner viewed at 100%: no watermark.
Crop (0,0,1476,830) of the 1476x832 player frame — exact 16:9 (the 2px
trimmed off the bottom were verified clean: 0 red samples in the bottom
12 rows, i.e. no progress bar). No upscaling; JPG q85; EXIF
ImageDescription set; no GPS, no XMP.

### north-fort-myers-floor — HELD, 640x360 stays

Source shot 051454 (iCNdHRoCags @ 91s, 1080p). The new frame is the same
moment as the installed file (hand fitting a new joist, drill visible,
soaked yellow insulation, rotten decking) but a giant out-of-focus bare
arm dominates ~40% of the frame and hides the floor. The installed
640x360 wide shot shows the opened floor, the soaked yellow insulation,
the rotten decking and the joist-fitting far more clearly. Display-size
side-by-side
(`qa/images/stage-batch10/north-fort-myers-floor-side-by-side.jpg`)
proves the installed file is better. Installed file stays; no re-capture
needed (the installed photo is the good wide view). Same class as batch
9's insurance-coverage hold: sharper but worse-composed is not genuinely
better.

### water-heater-leak-locations — INSTALLED 1476x830

Source shot 051713 (wxrlIFlKaIk @ 9s, 1080p). Laundry/utility sink left,
water heater centre, furnace right; sharp, well-lit. The exact 18s frame
is a blurry close-up of the heater pan with no sink/furnace visible, so
the 9s wide utility-room frame in the same room was used instead. Same
moment/room as the installed file, wider and sharper; the furnace is
fully visible. The furnace's 'American Standard' label and the heater's
yellow spec label are in-scene equipment labeling. Bottom-right corner
viewed at 100%: no watermark. Crop (0,0,1476,830); no upscaling; JPG
q85; EXIF ImageDescription set; no GPS, no XMP.

### fort-myers-beach-reentry — HELD, 640x360 stays

Source shot 052022 (COvfTSpnWrU @ 47s, 1080p). The new frame is a
DIFFERENT scene: a man in a white protective SUIT removing drywall in a
gutted interior, small in the frame and partly occluded by the door
jambs. It does NOT show the alt's white shirt or outdoor storm debris
(the exact 60s frame is a debris truck with no such man). The installed
640x360 file matches its alt exactly — a man in a white shirt, a
respirator and red ear protection with storm debris and a damaged home
behind him — and carries the reentry/storm context the slot is about.
Display-size side-by-side
(`qa/images/stage-batch10/fort-myers-beach-reentry-side-by-side.jpg`)
proves the installed file is the better photo for this slot. Installed
file stays; no re-capture needed. (Note: installing the 47s frame would
have needed an alt rewrite AND would have lost the outdoor storm context
— the same "sharper but wrong-scene" class as batch 9's
insurance-coverage hold.)

### terms-use — INSTALLED 1476x830

Source shot 052102 (DZI6TnF-fK4 @ 22s, 1080p). Man standing in a doorway
holding a pole/tool, blue pump at his feet in the crawlspace opening;
same moment as the installed file, much sharper. The burned-in 'REMOVE
WATER FROM CRAWLSPACE' banner at ~27s was avoided at 22s (verified by
viewing the staged crop at 100%). The top of the frame is slightly
overexposed — a plain white wall, the same overexposure in the installed
file — and does not hurt the photo at display size. Bottom-right corner
viewed at 100%: no watermark. Crop (0,0,1476,830); no upscaling; JPG
q85; EXIF ImageDescription set; no GPS, no XMP.

### privacy-policy-sharing — HELD, 640x360 stays

No screenshot. The browser checked ~52s, 60-62s, 120s and 300s of
GUecuymrTVM: at 60s the frame is damaged drywall / two men
moisture-mapping an apartment, at 120s a man in a hallway, at 300s
drying equipment. NO frame near 60s shows two technicians at an
electrical panel. The round-2 ledger timestamp was WRONG — do NOT
re-capture at t=60; this slot needs a DIFFERENT video. Ledger row updated
with the held note.

### sewage-cleanup-containment — HELD, 640x360 stays

No screenshot. The browser checked 10s, 28-38s and 45s of BA4J1O0wsA8 (a
60s video): two technicians in suits vacuuming sewage, sewage on the
floor, and people talking. NO technician taping clear plastic sheeting
over a doorway was found. The round-2 ledger timestamp was WRONG (or the
moment is not in this video) — do NOT re-capture at t=28; this slot needs
a DIFFERENT video. Ledger row updated with the held note.

### water-removal-equipment — HELD, 640x360 stays

No screenshot. The browser found the scene at 150-161s of OP30okjpCko (a
portable carpet extractor on a flooded red carpet in a hallway) but NO
GOOD FRAME: every frame in the segment is dark, shaky and motion-blurred
(old low-light phone video). No sharp, well-lit frame exists near 150s —
do NOT re-capture at t=150; this slot needs a DIFFERENT video. Ledger row
updated with the held note.

### water-removal-surge — HELD, 640x360 stays

No screenshot. The browser checked 10s, 30s and 65-79s of jr-2j699XF8 (a
98s Reuters clip): Sanibel aerial, Lee County Sheriff aerial, and storm
debris/damaged homes with people on dry ground. NO two people wading
knee-deep in brown floodwater on a flooded street. The round-2 ledger
timestamp was WRONG — do NOT re-capture at t=65; this slot needs a
DIFFERENT video. Ledger row updated with the held note.

## Verification

- `npm run build` exit 0, 34 pages.
- Page verifiers exit 0, FAILURES: none — mobile-home, north-fort-myers,
  water-heater-leak, fort-myers-beach, terms.
- Probe (`qa/images/probe-fullres-batch10.py`, port 8940): FAILURES: none
  — overflow 0 at 1440/390/320 on all 5 changed pages; all 3 figures load
  at 1476x830.
- Screenshots viewed: 5/5 desktop full-page + 5/5 mobile-390 (desktop
  viewed as downscales; figures verified at 100% in staged crops).
  Mobile-390 tops are clean; the terms mobile shot shows the
  "fortmyerswaterdamagerestoration.us" domain text wrapping in the hero,
  which is the pre-existing legal-page text — the probe verified
  scrollWidth == viewport at 390 and 320, so nothing is clipped.
- Reuse net (`qa/images/reuse_check.py`, fresh disk reads vs the 99 PHP
  images): 0 exact md5 on all 3 staged crops AND on the installed files
  after; nearest aHash 11-22 (no close flags at all).
- EXIF ImageDescription on all 3; NO GPS, NO XMP; byte-copy, no
  upscaling, JPG q85.
- Browser claims checked by pixels: the "no watermark" reports were
  verified — all 3 staged crops' bottom-right corners viewed at 100% are
  clean. The water-heater frame's furnace spec label is in-scene equipment
  labeling, not a channel watermark.

## Remaining after batch 10

100 ledger rows: **76 full-res** (73 after batch 9 + 3 this batch),
**22 held**, **2 fallback**. The full-res pass by re-capture is now DONE —
every re-capturable fallback slot has been attempted:

- **2 fallback left** (both need different videos): flood-cleanup-drying,
  vacant-home-drying (both 5Vl67YD38fQ, 480p max).
- **22 held**: 13 need different videos — burst-pipe-hero, about-work,
  cast-iron-pipe-cleanup, condo-leak-hero, slab-leak-hero, terms-hero,
  bonita-springs-river, privacy-policy-choices, areas-permits,
  privacy-policy-sharing, sewage-cleanup-containment,
  water-removal-equipment, water-removal-surge — plus the 2 fallback
  5Vl67 slots above (15 needing different videos in total); 8 need no
  re-capture (the installed photo is the good view) —
  appliance-leak-drying, drying-equipment, drying-moisture,
  first-hour-checklist-checklist, first-hour-checklist-shutoff,
  insurance-coverage, north-fort-myers-floor, fort-myers-beach-reentry;
  contact-areas stays excluded (the installed photo is correct).
- Next step for the 15 different-video slots: new-video hunts (or
  illustrations per the owner's order for slots with no good real frame).
  No more re-capture batches from the round-2 ledger.
