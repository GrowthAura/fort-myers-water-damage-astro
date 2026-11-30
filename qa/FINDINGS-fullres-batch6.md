# YouTube full-res batch 6 — 8 installed, 1 held — 2026-11-30 (local only)

Cloud-browser capture: browser-task:5b749d3c-fcb7-5e09-bbe2-4cdaf6c68629,
Environment 1, 03:46-03:56 UTC (9 min), captions off, genuinely signed out
(Sign in button, no avatar/Create in every screenshot). 9/9 frames captured;
all adjudicated by viewed pixels at 100% before install. Install script:
`qa/images/install-fullres-batch6.py` (Arizona venv python). Probe:
`qa/images/probe-fullres-batch6.py` (port 8936, killed by PID after).

## Verdict table

| Slot | Old → New px | Source | Verdict |
|---|---|---|---|
| condo-leak-drying | 640x331 → **1372x710** | uSr-cdld2Sc @ 127s, 1080p | INSTALLED |
| insurance-adjuster | 640x331 → **1372x710** | uSr-cdld2Sc @ 103s, 1080p | INSTALLED |
| water-heater-leak-drying | 640x331 → **1372x710** | uSr-cdld2Sc @ 142s, 1080p | INSTALLED |
| commercial-arrival | 638x360 → **1453x820** | CtNsrCV_R3k @ 28s exact, 2160p 4K | INSTALLED |
| commercial-buildings | 638x360 → **1453x820** | CtNsrCV_R3k @ 5s exact, 2160p 4K | INSTALLED |
| about-guides | 640x360 → **1458x820** | GUecuymrTVM @ 143s, 2160p 4K | INSTALLED |
| ac-leak-ceiling | 640x360 → **1458x820** | qAxJb0J1HH0 @ 9s, 1080p | INSTALLED |
| appliance-leak-shutoff | 640x360 → **1458x820** | B1qNLj2Ovbk @ 25s exact, 1080p | INSTALLED |
| appliance-leak-drying | 640x360 stays | zpZH6OFPBFA @ 272s, 1080p | HELD — new frame shows the fan from the back, cut at the bottom |

No alt corrections in this batch — every alt matches its new frame.

## Per-slot proof

### condo-leak-drying — INSTALLED 1372x710
Blue Dri-Eaz Evolution LGR dehumidifier in a bathroom, toilet at left,
bathtub behind; exact match, sharp. The channel watermark box (white
rectangle, purple circle-slash icon, black top edge; x~1326-1476,
y~715-830, located by viewing the bottom-right corner at 100% + PIL
near-white scan) is excluded by the crop (0,0,1372,710), which ends above
the box top: 0 near-white pixels in the staged crop's bottom-right
200x120, and the corner viewed at 100% shows only the door handle +
wallpaper. **The INSTALLED 640x331 file itself carries a watermark sliver
at its bottom-right corner** (proven by viewing its corner at 100%) — the
new crop REMOVES it. Trade-off: the crop cuts the dehumidifier's base at
the bottom edge; the unit, toilet and tub stay fully legible.
Display-size side-by-side
(`qa/images/stage-batch6/condo-leak-drying-side-by-side.jpg`, 1132x586)
proves the gain: Evolution logo, control panel and tile grout are much
crisper than the installed file. 'Evolution LGR' branding on the unit is
in-scene equipment branding.

### insurance-adjuster — INSTALLED 1372x710
Hand holding a TRAMEX Moisture Encounter Plus analog meter horizontal
against a wall. The gauge dial, needle and brand are crisp and legible in
the new crop (illegible in the installed file). Same watermark box as
condo, excluded by the same (0,0,1372,710) crop; the installed file
carries the same bottom-right sliver. Display-size side-by-side
(`qa/images/stage-batch6/insurance-adjuster-side-by-side.jpg`) proves it.
TRAMEX brand legible — equipment label, disclosed. Alt unchanged.

### water-heater-leak-drying — INSTALLED 1372x710
White home dehumidifier on a carpeted bedroom floor, outlet + plug + cord
visible at right, "50" reading on the control panel; much sharper than
the installed file. Same watermark box excluded by (0,0,1372,710); the
installed file carries the same sliver. Trade-off: the crop cuts the
unit's base at the bottom edge; plug, cord and outlet stay fully visible.
Display-size side-by-side
(`qa/images/stage-batch6/water-heater-leak-drying-side-by-side.jpg`)
proves it. Alt unchanged.

### commercial-arrival — INSTALLED 1453x820
Crew member pulling drywall in an office hallway, plastic containment at
right, grey/black air mover in the foreground bottom; sharp, well-lit
(GoPro wide-angle, slight hand motion); no banner/watermark visible in
the crop. Staged crop viewed at 100% before install. Alt unchanged
("cutting drywall" — the worker is working the cut drywall edge; the
scene is the same moment as the installed file).

### commercial-buildings — INSTALLED 1453x820
Office room with plastic containment taped over a doorway at left, dark
carpet floor, debris at the bottom-left corner; much sharper than the
installed file. **The FIRST capture (shot 035041) carried the YouTube
progress-bar line + play pill at the bottom-right** — the 035050 retake
is clean (grey-row scan finds no progress bar), and it is the shot
installed. The burned-in banners at ~2s and ~6-16s were avoided by using
exact 5s. Display-size side-by-side
(`qa/images/stage-batch6/commercial-buildings-side-by-side.jpg`) proves
it. Note: the installed crop is 1453x820, not 1458 — the first install
run asserted on the ratio (1458/820 = 1.778 vs the slot's 638/360 =
1.772) and stopped; the box was corrected to (0,0,1453,820) and the
install re-run with FULLRES_ALLOW_DIRTY=1 after verifying with `git
diff` that the four dirty page files held only this script's own img-tag
edits (see the escape hatch documented in
`qa/images/install-fullres-batch6.py`). The side-by-side staging file
still carries the 1458-wide crop; the verdict is unaffected. Alt
unchanged.

### about-guides — INSTALLED 1458x820
Technician in a yellow shirt holding a phone showing a photo of a
moisture meter reading, the meter beside the phone; phone screen sharp.
The burned-in 'Cat1 water...' overlay at 140-141s was avoided by using
143s. Background dark but phone screen sharp; no banner/watermark.
Staged crop viewed at 100% before install. Alt unchanged.

### ac-leak-ceiling — INSTALLED 1458x820
Long T-shaped water stain streak on a white ceiling; faint in reality
but clearly visible, and crisper than the installed file at display size
(side-by-side proves it). The 12s burned-in text 'Water stains on your
ceiling' was avoided. **The small SIC (Silver Cymbal) watermark the
browser reported in the full frame is NOT in the player crop: 0 red
pixels in the bottom-right corner by PIL scan** (the look.3.png composite
shows the red logo in the full-page view, but the look.1.png player crop
ends above it). Alt unchanged.

### appliance-leak-shutoff — INSTALLED 1458x820
Washer supply valve box with red and blue valves, black hoses, white
drain pan below; sharp, well-lit. 'Sd' labels on the valve bodies are
in-scene product labels, disclosed. No banner/watermark. Staged crop
viewed at 100% before install. Alt unchanged.

### appliance-leak-drying — HELD (installed 640x360 stays)
The new frame (zpZH6OFPBFA @ 272s, 1080p) shows the fan from the BACK at
a steep angle, cut off at the bottom edge — the grille is not visible at
all. The INSTALLED 640x360 file shows the fan from the FRONT (grille
fully visible, hand on the top handle) — the better photo. Display-size
side-by-side
(`qa/images/stage-batch6/appliance-leak-drying-side-by-side.jpg`,
1132x637) proves it. Sharper but worse-composed is not genuinely better.
No re-capture needed: the installed photo is the good front view (the
two frames are different moments — 270s vs 272s — of the same carry).

## Reuse net
`qa/images/reuse_check.py`, fresh disk reads vs the 99 PHP images: **0
exact md5 on all 8**. One close aHash flag (ac-leak-ceiling vs
help-sewage-cleanup.jpg, dist 10) adjudicated NOT a reuse by full-size
viewed pixels — the PHP photo is a hazmat-suited technician vacuuming
black sewage in a bathroom; a different photo entirely (the 8x8 aHash is
weak on near-monochrome images).

## Verification
- `npm run build` exit 0 (34 pages).
- Page verifiers exit 0, FAILURES: none — condo-leak, insurance,
  water-heater-leak, commercial, about, ac-leak, appliance-leak.
- Probe `qa/images/probe-fullres-batch6.py` FAILURES: none — overflow 0
  at 1440/390/320 on all 7 changed pages; all 8 figures load at installed
  natural sizes. 7/7 desktop full-page + 7/7 mobile-390 screenshots
  viewed (`qa/shots/fullres-batch6/`); all 8 figures render in place, no
  defects (figure-region crops viewed at 1132px display width).
- EXIF: ImageDescription 'fortmyerswaterdamagerestoration.us' on all 8;
  NO GPS on any (all inner pages); NO XMP (asserted by the install
  script).

## Remaining
Ledger-counted after batch 6: **49 slots not yet full-res** = 39 fallback
+ 10 held (of the held, contact-areas needs no replacement — correct
photo, excluded — and appliance-leak-drying needs no re-capture, its
installed photo is the good front view; the other 8 need new-video hunts,
plus flood-cleanup-drying and vacant-home-drying (5Vl67YD38fQ, 480p max,
still fallback rows) — 360p/480p-max sources cannot yield a genuine gain
by re-capture). Next batch = next-worst of the 39 from
`qa/images/ledger-round2.md`.
