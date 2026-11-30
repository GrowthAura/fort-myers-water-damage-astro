# Fort Myers Astro — YouTube full-res batch 2 (2026-11-30)

## Verdict table

| # | Slot | Source (cloud browser, captions OFF) | Old px | New px | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | insurance-hero.jpg | uSr-cdld2Sc @ 0:90, 1080p | 441x331 | 933x700 | INSTALLED |
| 2 | burst-pipe-hero.jpg | OP30okjpCko @ 0:85, 1080p | 480x360 | — | HELD (not genuinely better at display size) |
| 3 | contact-areas.jpg | x2cECG1pOBg @ 0:25, 360p max | 480x273 | — | HELD (new frame is the wrong scene) |
| 4 | north-fort-myers-river.jpg | x2cECG1pOBg @ 0:20, 360p max | 480x273 | 1180x671 | INSTALLED |
| 5 | terms-contact.jpg | 0INQhLXmkCs @ 0:05, 1080p | 640x224 | 1170x410 | INSTALLED |
| 6 | bonita-springs-services.jpg | 22nuvW5z1tQ @ 0:30, 1080p | 550x282 | 917x470 | INSTALLED (crop B; alt corrected) |
| 7 | cost-sizes.jpg | 6r1Rs6TcLAQ @ 0:30, 1080p | 576x280 | 1100x535 | INSTALLED |
| 8 | sewage-cleanup-safety.jpg | MgHNyl5Emjo @ 0:55, 1080p | 640x259 | 1200x486 | INSTALLED |
| 9 | slab-leak-signs.jpg | 6r1Rs6TcLAQ @ 0:05, 1080p | 588x283 | 1100x529 | INSTALLED (alt corrected) |

**7 installed, 2 held, 0 illustrations.** After batch 2, 75 slots remain at
fallback resolution (82 after batch 1, minus these 7 installs; the 2 held slots
keep their fallback files).

## Sources and QA method

Browser task: browser-task:1a1c3a19-693d-551a-8795-7e0fb82b8744 (cloud browser
Env 1, 12 min, captions off, signed out). Unlike batch 1, batch 2 returned
10 `look.1.png` player crops (NOT full-browser shots) — one per video, plus a
second near-identical shot of the insurance meter (020241 used; 020245 was the
same scene with a slightly different framing and a cursor at x1219-1226,
y368-381).

Every frame was QA'd by viewed pixels at 100% before install: the browser
report was NOT trusted blindly. The browser's own verdicts were overturned in
both directions — slots 5-9 it rejected as "no clean frame" all yielded a
clean measured crop, and slot 3 it reported as captured turned out to be the
wrong scene. Crops were cut to the slot's aspect (heroes 4:3, figures at the
installed file's ratio, tolerance 0.005), with burned-in text/logos/watermarks/
subtitles/cursors excluded by MEASURED pixel rows (row scans with PIL, not
eyeballed). Staging crops live in `qa/images/stage-batch2/`; install script:
`qa/images/install-fullres-batch2.py` (same method as pilot/batch 1: byte-copy,
NO upscaling, JPG q85, alt + width/height from the file's REAL pixel size,
EXIF ImageDescription "fortmyerswaterdamagerestoration.us" only, NO GPS, NO
XMP, NO geo-tags on inner pages; refuses to edit a dirty page file).

## Per-slot notes (all crops viewed at 100%)

### 1. insurance-hero — INSTALLED 933x700 (uSr-cdld2Sc @ 0:90, 1080p)
Hand holding a black analog Tramex moisture meter against a wall, needle gauge
clearly visible; sharp, well-lit, clean. No watermark, no cursor, no banner.
Crop (100,0,1033,700): meter dark pixels x567-953; the dark block x>1219 +
cursor x1219-1226 (shot B) excluded by the right edge. The white strip at the
top is a window/trim in the scene. Disclosure: "TRAMEX Moisture Encounter
Plus" is legible on the meter — a real equipment label, same class as the
DRI-EAZ branding caveat on burst-pipe-drying. Alt unchanged. The same file is
also the figure in the "What to Hand the Adjuster" section (by design — the
page uses the hero file there too); it renders sharp in both places.

### 2. burst-pipe-hero — HELD (OP30okjpCko @ 0:85, 1080p)
The browser's best nearby frame (80s was extremely blurry/shaky). Side-by-side
at display size (495px wide, `qa/images/stage-batch2/compare-burst.png`): the
new @85s frame is the same dark/hazy/shaky scene family as the installed
@80s frame — a person bent over under a bathroom sink cabinet, water spraying
— with a looser framing (toilet visible at left, door frame intruding at
right). The installed 480x360 is the tighter composition, and the hero displays
at 495x371, so the installed file is already ~native (1.03x) — there is NO
display-size gain, unlike the river figure. NOT genuinely better by viewed
pixels at display size. The installed 480x360 stays. A genuinely better hero
needs a different video (this source is blurry/shaky/dark throughout 80-85s).
No illustration: the slot already holds a real photo of the right scene.

### 3. contact-areas — HELD (x2cECG1pOBg @ 0:25, 360p max)
The new frame is the WRONG scene: a flooded street between mobile homes, no
deck and no lounge chair — it cannot match the alt ("A flooded deck and lounge
chair at a home in North Fort Myers"). The installed 480x273 IS the correct
scene (flooded deck + lounge chair, white frame, floral cushion, wooden table)
and is already watermark-free — the round-2 crop excluded the FOX 4 bug
(verified by viewing the installed file at 100%). NO illustration installed:
the slot already holds a correct real photo. The owner's illustration order
("jo nahi mili") covers slots with NO good real frame, and the pilot precedent
applies (areas-hero standby illustration was NOT installed because a real photo
exists). FLAG for the parent: if a sharper deck/chair frame is ever wanted, it
needs a different moment/video — or the parent's explicit call to illustrate
over a correct real photo. The installed file stays.

### 4. north-fort-myers-river — INSTALLED 1180x671 (x2cECG1pOBg @ 0:20, 360p max)
Same scene as the installed frame (man wading knee-deep between mobile homes).
FOX 4 bug: strong-red pixels x942-1156, y700-849; crop (0,0,1180,671) ends
18px above the bug's top row (y=689). Side-by-side at display size
(`qa/images/stage-batch2/compare-river.png`): the new crop is genuinely
better in the 1132px-wide figure slot — the installed 480x273 upscales 2.36x
there, the new 1180x671 displays near-native. Honest caveat: the source is
360p, so the gain is display-size matching, NOT true resolution (same class as
the pilot's fallback note). Alt unchanged.

### 5. terms-contact — INSTALLED 1170x410 (0INQhLXmkCs @ 0:05, 1080p)
The browser rejected this video (burned-in phone + logo throughout). The
measured crop proves otherwise: phone "866-869-4167" glyphs end y~74, FLOOD
DAMAGE PRO logo bottom y~101; crop (0,110,1170,520) starts below both (9px
margin). Cursor x~1230 excluded by the right edge (1170). Crop viewed at
100%: wet wood floors + black underlayment + planks removed, no phone, no
logo, no cursor. Alt unchanged.

### 6. bonita-springs-services — INSTALLED 917x470, crop B (22nuvW5z1tQ @ 0:30, 1080p)
The browser rejected this video (blue banner + BROOKLYN logo throughout).
Measured rows: banner top row y=597, logo bottom y~110-114; clean band
y=115..596. Two clean crops were staged and both viewed at 100%: A
(0,120,917,590) keeps the left sheeted furniture + both air movers but has NO
worker and a sliver of the worker's arm at the right edge; B (288,120,1205,590)
keeps the worker (fully in frame, crouching over the blue air mover) + window
+ bucket + right air mover + sheeted furniture. **B installed** — the better
composition, the worker is the human element. Cursor (1214,458)-(1221,469)
excluded by B's right edge (1205, 9px margin). The stained ceiling is above
y=120, out of frame — so the alt is CORRECTED to "A living room being dried
with a worker and a blue air mover, furniture in plastic sheeting" (ceiling
clause dropped). Place caveat stands: this is the same Brooklyn video as the
round-2 file; the banner is gone, the place is still Brooklyn, not Bonita
Springs (the owner's re-hunt offer from 2026-11-30 ~05:01 PKT is still
unanswered).

### 7. cost-sizes — INSTALLED 1100x535 (6r1Rs6TcLAQ @ 0:30, 1080p)
The browser rejected this video (banner + HOUSTON logo throughout). Measured
rows: banner white-text rows y~620-650 (banner box top ~600), logo white-box
x=1244-1274 (y30-110); crop (0,0,1100,535) clears both (85px / 144px margins).
Cursor x~1210 excluded. Crop viewed at 100%: two blue air movers + blue
dehumidifier on tile floor + plastic sheeting, no banner, no logo, no cursor.
Alt unchanged.

### 8. sewage-cleanup-safety — INSTALLED 1200x486 (MgHNyl5Emjo @ 0:55, 1080p)
The browser rejected this video (subtitle text across the lower third
throughout 50-60s). Measured rows: subtitle white-text rows y~575-700 (3
lines); crop (0,0,1200,486) ends 89px above the subtitle top. Cursor x~1225
excluded by the right edge (1200, 25px margin). Crop viewed at 100%:
technician in white suit + respirator (mask strap visible) behind yellow
CAUTION tape, mold-stained walls, window — no subtitle, no cursor. Alt
unchanged.

### 9. slab-leak-signs — INSTALLED 1100x529 (6r1Rs6TcLAQ @ 0:05, 1080p)
The browser reported a mismatch: the device is a DIGITAL moisture meter
reading "006%", NOT an infrared thermometer — and the device is confirmed by
viewed pixels. **Alt CORRECTED** from "A gloved hand holding an infrared
thermometer against a tile floor at the baseboard" to "A gloved hand holding
a digital moisture meter against a tile floor at the baseboard". The browser
also rejected the video (banner + HOUSTON logo). Measured rows: banner
white-text rows y~620-640, logo white-box x=1221-1300; crop (0,0,1100,529)
clears both (91px / 121px margins). Cursor at (30,725) is below the crop.
Crop viewed at 100%: gloved hand + digital meter at the baseboard, no banner,
no logo, no cursor.

## Reuse net (fresh disk reads, before commit)

- md5 + 8x8 aHash vs the 99 PHP images (`qa/images/reuse_check.py`): **0 exact
  matches** on all 7 installed files. One close flag: slab-leak-signs vs
  PHP hero-condo-leak.jpg / hero-condo-leak-960w.jpg, dist=10 — adjudicated
  FALSE POSITIVE by full-size viewed pixels: the PHP photo is a wide condo
  living-room shot (water pouring from a stained ceiling, grey sofa, sliding
  doors, palm trees, technician with a meter at the right); the slab crop is
  a close-up of a gloved hand holding a digital meter against a tile floor
  at a baseboard. Different photo; the hash similarity is light-wall +
  floor + dark-object-at-right composition coincidence.
- 8x8 aHash vs the 100 other installed Astro images: two close flags,
  both adjudicated FALSE POSITIVE by full-size viewed pixels:
  insurance-hero vs how-it-works-readings.jpg (dist=8) — that file is a
  hand holding a small yellow/black DIGITAL pin meter reading "8.0" with an
  older man's face at the right; the insurance crop is a black ANALOG Tramex
  meter with a needle gauge. Same subject (moisture meter), different photo,
  different device. slab-leak-signs vs water-removal-surge.jpg (dist=9) —
  that file is an outdoor street scene (two people wading under a blue sky
  with palm trees); the slab crop is an indoor meter close-up. All other
  nearest distances >= 12.

## Verification

- `npm run build` exit 0 (34 pages).
- Page verifiers exit 0, FAILURES: none — all 7 changed pages (insurance,
  north-fort-myers, terms, bonita-springs, cost, sewage-cleanup, slab-leak)
  and the 2 held pages re-run unchanged (burst-pipe, contact).
- Playwright probe (throwaway server :8932, killed by PID after): overflow 0
  at 1440/390/320 on all 7 changed pages; all 7 new images load with the
  correct natural sizes (insurance 933x700, river 1180x671, terms 1170x410,
  bonita 917x470, cost 1100x535, sewage 1200x486, slab 1100x529).
- Screenshots viewed with own eyes: 7/7 desktop full-page + 7/7 mobile-390
  tops (`qa/shots/fullres-batch2/`). All 7 new images render in place, sharp,
  no banner/logo/cursor/watermark. (The sewage desktop full-page shot is
  1440x17821 — a 1200px-wide copy was viewed instead.)
- Ledger updated (`qa/images/ledger-round2.md`, 9 rows: 7 new px + source
  notes, 2 held notes). This report + per-page "Images (full-res batch 2)"
  sections appended to all 9 pages' FINDINGS.

## Follow-ups (not blockers)

- 75 slots remain at fallback resolution after batch 2. Next batch = the
  next-worst slots from `qa/images/ledger-round2.md`.
- about-work + cast-iron-pipe-cleanup still need a different video (480p
  source cannot beat the installed frames) — held since batch 1.
- burst-pipe-hero needs a different video for a genuinely better hero
  (OP30okjpCko is blurry/shaky/dark throughout 80-85s).
- contact-areas: the deck/chair scene is correct as installed; a sharper
  frame would need a different moment/video — or the parent's explicit call
  on illustration (flagged above).
- bonita-springs-services + estero-hero place caveats stand (Brooklyn /
  pays Charlotte sources); the owner's re-hunt offer is still unanswered.
- insurance-hero: TRAMEX brand legible on the meter (equipment label, not
  a channel watermark). If zero source branding is ever required, this slot
  needs a different video.
