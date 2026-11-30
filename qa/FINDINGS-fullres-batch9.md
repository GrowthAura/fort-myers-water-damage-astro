# YouTube full-res batch 9 — 6 installed, 3 held — 2026-11-30 (local only)

Cloud-browser capture: browser-task:eba9ab99-a21b-56ea-872d-3c8385f23f7a,
Environment 1, 04:51-05:00 UTC (9 min), captions off, genuinely signed out
(Sign in buttons, no avatar/Create in every screenshot). 9/9 frames captured;
all adjudicated by viewed pixels at 100% before install. Install script:
`qa/images/install-fullres-batch9.py` (Arizona venv python). Probe:
`qa/images/probe-fullres-batch9.py` (port 8939, killed by verified PID
after — note: the PID file held a stale PID 13380; the live server was
found via `ss` and killed by its verified PID 13382).

## Verdict table

| Slot | Old → New px | Source | Verdict |
|---|---|---|---|
| first-hour-checklist-checklist | 640x360 stays | jg45cIRuBHM @ 30s, 1080p | HELD — new frame is visibly motion-blurred, dehumidifier smeared |
| first-hour-checklist-shutoff | 640x360 stays | 7-cCcYviJqQ @ 70s, 1080p | HELD — hands cover the brass valve cap; installed file shows it |
| floors-drying | 640x360 → **1351x760** | HE9aVU_9D-A @ 84s, 1080p | INSTALLED |
| floors-types | 640x360 → **1351x760** | zpZH6OFPBFA @ 95s, 1080p | INSTALLED |
| fort-myers-beach-enclosures | 640x360 → **950x534** | COvfTSpnWrU @ 254s, 1080p | INSTALLED |
| how-it-works-readings | 640x360 → **1351x760** | XEG6wl3htec @ 65s, 720p max | INSTALLED |
| how-it-works-steps | 640x360 → **1351x760** | ANsiGdDGyT8 @ 47s, 1080p | INSTALLED |
| insurance-coverage | 640x360 stays | A5ADFInxg4s @ 121s, 2160p 4K | HELD — new frame hides the black pipe + brown water |
| mobile-home-drying | 640x360 → **1351x760** | lu1JR4I_9xg @ 121s, 1080p | INSTALLED |

0 alt corrections in this batch — every alt matches its new frame. All alts
dash-free. Width/height on every img tag set from the file's real pixel size.

## Per-slot proof

### first-hour-checklist-checklist — HELD, 640x360 stays
New frame (jg45cIRuBHM @ 30s exact, 1080p): blue dehumidifier foreground
bottom-left, purple desk chair right, tile office floor, desk/printer
centre — the scene matches, but the frame is visibly MOTION-BLURRED: the
blue dehumidifier (the subject) is smeared diagonally and the whole frame
is soft (shaky walkthrough). The INSTALLED 640x360 file is a different,
static moment of the same dehumidifier in the same office — sharp, the
Dri-Eaz label legible. Display-size side-by-side
(`qa/images/stage-batch9/first-hour-checklist-checklist-side-by-side.jpg`)
proves the installed file is better. The browser's "slight motion blur"
understates it; at display size the blur on the subject is obvious.
Installed file stays; no re-capture needed (the installed photo is the
good sharp view).

### first-hour-checklist-shutoff — HELD, 640x360 stays
New frame (7-cCcYviJqQ @ 70s, requested 65s, 1080p): two hands on the drain
valve at the bottom of the water-heater tank, blue PEX pipe right; sharp,
well-lit — but the two hands COVER the brass drain-valve cap, so the valve
itself is not visible, only the gas control unit ("STATUS LIGHT CODE").
The INSTALLED 640x360 file shows TWO hands working on the brass valve AND
the brass valve clearly visible (gold, centre) with the blue PEX pipe
right — the better photo for the alt ("Two hands working on the brass drain
valve"). The browser's note (at 1:05 the brass valve is more visible but
only one hand) confirms no moment in this video beats the installed file:
it has two hands AND the valve. Display-size side-by-side
(`qa/images/stage-batch9/first-hour-checklist-shutoff-side-by-side.jpg`)
proves it. Installed file stays; no re-capture needed.

### floors-drying — INSTALLED 1351x760
Man kneeling beside a yellow air mover on a hardwood floor, blue
dehumidifier behind him; sharp, well-lit. Same moment as the installed
file, visibly crisper at display size (air-mover grille, man's face, the
dehumidifier's vents). Display-size side-by-side
(`qa/images/stage-batch9/floors-drying-side-by-side.jpg`) proves it.
"Timberland" on his sleeve is in-scene clothing branding. A child's walker
toy and a doll on the floor are part of the real home scene. Alt unchanged.

### floors-types — INSTALLED 1351x760
Water pooling at vinyl-plank seams centre, shoe right; sharp. Same moment
as the installed file, sharper (puddle edges and wood grain crisper).
The ~1:31 frame's burned-in 'Free guide + project resources at
DIYBandit.com' banner and HOME EMERGENCY card were avoided by using 1:35 —
no banner in the crop. The DIY Bandit watermark bottom-right in the full
frame is NOT in the crop: bottom-right corner viewed at 100% (clean shoe
fabric only) and 0 near-white pixels in the BR 200x120. Alt unchanged.

### fort-myers-beach-enclosures — INSTALLED 950x534
Man sweeping the concrete slab of the ground-level enclosure under an
elevated home, broom and black bag beside him, wooden stilt post left,
white chairs/stilt posts behind; sharp, well-lit. The delivered screenshot
is the RIGHT PORTION of the player frame (950x760), excluding the YouTube
end-screen overlays on the left (DIY facecam circle + 'Installing a
Subpanel' card) — the install crop (0,100,950,634) contains NO overlay,
verified by viewing the staged crop at 100%. Trade-off: the 16:9 band cuts
the chairs' tops; the man (cap fully in), the broom, the bag and the stilt
post are fully in. Display-size side-by-side
(`qa/images/stage-batch9/fort-myers-beach-enclosures-side-by-side.jpg`)
proves the new frame reads clearly better than the installed 640x360
(closer, sharper, the man bigger in frame). Alt unchanged.

### how-it-works-readings — INSTALLED 1351x760
Hand holding a yellow/black General pin moisture meter against a wall at
the baseboard, screen reading 8.0% (at exact 1:00 the screen read 33.0%;
at 1:05 it reads 8.0 as expected); man's head blurred in the right
background. Same moment as the installed file, crisper (meter digits and
the GENERAL label). Display-size side-by-side
(`qa/images/stage-batch9/how-it-works-readings-side-by-side.jpg`) proves
it. The HouseCalls watermark bottom-right in the full frame is NOT in the
crop (bottom-right corner viewed at 100% — hand and shirt only).
"GENERAL" on the meter is in-scene equipment branding. Alt unchanged.

### how-it-works-steps — INSTALLED 1351x760
Teal injection-drying machine bottom-centre, yellow hoses to three clear
floor-drying mats, wet grey floor, man's legs left; sharp, well-lit. The
installed file is hazy/washed-out by comparison (the man's legs ghosted
at top-left); the display-size side-by-side
(`qa/images/stage-batch9/how-it-works-steps-side-by-side.jpg`) proves the
new frame reads clearly better. Alt unchanged.

### insurance-coverage — HELD, 640x360 stays
New frame (A5ADFInxg4s @ 121s, 2160p 4K): inside an opened ceiling — white
PVC pipe top/centre, black pipe bottom, red pipe bottom-left, standing
dark/brown water centre-bottom, rusty pipe right; dark ceiling cavity but
flashlight-lit and sharp at 4K. It is a sharp white-PVC joint close-up,
but it does NOT show the alt's other two claims: the black pipe is not
identifiable (the bottom is a dark void) and the standing water reads as
darkness, not brown water. The INSTALLED 640x360 file shows the black pipe
(top-left, with coupling) AND the standing brown water (large reflective
brown surface) clearly. Display-size side-by-side
(`qa/images/stage-batch9/insurance-coverage-side-by-side.jpg`) proves the
installed file matches the alt better. Sharper but worse-matching is not
genuinely better. Installed file stays; no re-capture needed.

### mobile-home-drying — INSTALLED 1351x760
Underbelly of a manufactured home: black/silver vapor barrier on the
ground, white drain pipe with elbow middle-right, concrete pier block
left, insulation above; flashlight glare centre and dark edges, but sharp
and recognisable. The rusty steel beam across the top is real underbelly
structure, not a defect. Display-size side-by-side
(`qa/images/stage-batch9/mobile-home-drying-side-by-side.jpg`) proves the
new frame reads better (pipe elbow and coupling crisper, vapor-barrier
texture clearer, more underbelly structure visible). The Drew's Roofing
watermark bottom-right in the full frame is NOT in the crop (bottom-right
corner viewed at 100% — vapor barrier only, 0 near-white pixels in the
BR 200x120). Alt unchanged.

## Verification

- `npm run build` exit 0 — 34 pages built.
- Page verifiers exit 0, FAILURES: none — first-hour-checklist, floors,
  fort-myers-beach, how-it-works, insurance, mobile-home.
- Reuse net (`qa/images/reuse_check.py`, fresh disk reads vs the 99 PHP
  images): 0 exact md5 on all 6 staged crops before install and on all 6
  installed files after; nearest aHash dist 14–24 (no close flags).
- Probe (`qa/images/probe-fullres-batch9.py`, port 8939): overflow 0 at
  1440/390/320 on all 6 pages; all 6 figures load at installed natural
  sizes (5x 1351x760, enclosures 950x534). Desktop full-page + mobile-390
  screenshots in `qa/shots/fullres-batch9/` — all 12 viewed, clean.
- EXIF: ImageDescription "fortmyerswaterdamagerestoration.us" on all 6;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Browser claims overturned by pixels this batch: the "slight motion blur"
  on first-hour-checklist-checklist was visibly worse than stated (the
  subject is smeared); the three reported channel watermarks (DIY Bandit,
  HouseCalls, Drew's Roofing) are NOT in any staged crop — verified by
  viewing the bottom-right corners at 100%.

## Remaining after batch 9

Ledger count: 100 rows, 73 full-res (67 after batch 8 + 6 this batch,
contact-hero counted as done per its FIXED row), 27 not yet full-res =
11 fallback + 16 held. The 16 held: 9 need a different video
(burst-pipe-hero, about-work, cast-iron-pipe-cleanup, condo-leak-hero,
slab-leak-hero, terms-hero, bonita-springs-river, privacy-policy-choices,
areas-permits) + 7 no-re-capture (contact-areas, appliance-leak-drying,
drying-equipment, drying-moisture, and the 3 new holds this batch:
first-hour-checklist-checklist, first-hour-checklist-shutoff,
insurance-coverage — in each case the installed photo is the good view).
The 11 fallback rows: flood-cleanup-drying, fort-myers-beach-reentry,
mobile-home-layers, north-fort-myers-floor, privacy-policy-sharing,
sewage-cleanup-containment, terms-use, vacant-home-drying,
water-heater-leak-locations, water-removal-equipment,
water-removal-surge. The next batch (10) = next-worst of those 11
fallback rows, sorted by pixel area, EXCLUDING the two 5Vl67YD38fQ slots
(flood-cleanup-drying, vacant-home-drying, 480p max, need different
videos).
