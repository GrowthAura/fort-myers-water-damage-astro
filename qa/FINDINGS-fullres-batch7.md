# YouTube full-res batch 7 — 8 installed, 1 held — 2026-11-30 (local only)

Cloud-browser capture: browser-task:343f2b1c-d93e-5b10-98b4-b6e9e236a148,
Environment 1, 04:52-05:03 UTC (11 min), captions off, genuinely signed out
(Sign in button, no avatar/Create in every screenshot). 9/9 frames captured;
all adjudicated by viewed pixels at 100% before install. Install script:
`qa/images/install-fullres-batch7.py` (Arizona venv python). Probe:
`qa/images/probe-fullres-batch7.py` (port 8937, killed by PID after — note:
the first server's PID file held a stale PID; the live server was found via
`ss` and killed by its verified PID 8615).

## Verdict table

| Slot | Old → New px | Source | Verdict |
|---|---|---|---|
| areas-areas | 640x360 → **1470x827** | jr-2j699XF8 @ 53s, 1080p | INSTALLED |
| areas-permits | 640x360 stays | ANsiGdDGyT8 @ 30s, 1080p | HELD — dry street + legible third-party phone on the truck door |
| burst-pipe-drying | 640x360 → **1156x650** | 7sjMewv3wJg @ 25s, 1080p | INSTALLED (alt corrected) |
| burst-pipe-pipes | 640x360 → **1470x827** | A5ADFInxg4s @ 121s, 2160p 4K | INSTALLED |
| cabinets-box | 640x360 → **1475x830** | -epwO5ZawjM @ 18s, 1080p | INSTALLED (alt corrected) |
| cabinets-drying | 640x360 → **832x468** | vZlz3D_gt3Y @ 27s, 1080p | INSTALLED |
| cape-coral-zip | 640x360 → **1470x827** | MJW2b4WY6Bo @ 50s exact, 1440p | INSTALLED |
| ceiling-leak-drying | 640x360 → **1475x830** | jg45cIRuBHM @ 26s, 1080p | INSTALLED (alt corrected) |
| condo-leak-units | 640x360 → **1475x830** | kMcbTJaVPuU @ 209s, 1080p | INSTALLED |

3 alt corrections in this batch (all to match what the new frame actually
shows): burst-pipe-drying, cabinets-box, ceiling-leak-drying. All alts
dash-free. Width/height on every img tag set from the file's real pixel size.

## Per-slot proof

### areas-areas — INSTALLED 1470x827
Woman standing on a flooded porch, floodwater at right, damaged palms/house
behind her in Lee County, Florida; excellent, sharp, well-lit. Same scene as
the installed file, much sharper. The small Reuters watermark the browser
reported is in the player BLACK BAR, outside the cropped video frame —
verified by viewing the full frame at 100%: the player frame itself carries
no watermark (the full-frame shot `20261130T040838.428721789Z/look.3.png`
shows the bar; the staged crop `qa/images/stage-batch7/areas-areas-crop.jpg`
was viewed at 100% with no watermark in it). Alt unchanged.

### areas-permits — HELD
The new frame (ANsiGdDGyT8 @ 30s, 1080p) shows the green/red SERVPRO truck
on a residential street/driveway with a man walking beside it — but the
street is DRY, not visibly flooded, and the truck door carries a legible
third-party phone number **"480-503-2090" (SERVPRO of Phoenix)**, proven by
viewing the door region at 100% (`qa/images/stage-batch7/areas-permits-phone-zoom.png`,
from the staged crop at (0,0,1470,827): digits are clear on the white door
sticker). No 16:9 crop can exclude it — it sits mid-frame on the truck door,
not at an edge. Installing this frame would put another company's phone
number on the site — the same class as the contact-hero fix (2026-11-30),
which excluded a third-party phone with a 30px margin. The installed
640x360 file is the mid-dissolve ghosted frame (round-2's weakest — the
round-2 note called it the weakest frame), but the new frame is not
genuinely better overall: a dry street contradicts the alt's "flooded"
claim and the phone is a hard blocker. This slot needs a DIFFERENT video.
The installed file stays; no illustration installed (the illustration order
covers slots with no good real frame — this slot has a real frame, however
weak, and the new capture does not beat it).

### burst-pipe-drying — INSTALLED 1156x650
Man kneeling laying out floor drying mats in a kitchen, two blue air movers,
DRI-EAZ bag behind him; sharp. **Alt corrected** to "A man laying out clear
floor drying mats in a kitchen with blue air movers" — the mats in this video
are CLEAR/TRANSLUCENT, not black, and no yellow hose is visible in this
frame (the installed file's yellow hose is a different moment). DRI-EAZ
branding on the bag is in-scene equipment branding (already disclosed in
round 2). The video carries a faint full-width ghost watermark across the
bottom ("Pla..." / "...ema..." / "...dicul..." / "...ols", text top at
y~655 in the 1470-wide frame, located by viewing the y620-780 region at
100%): the first staged crop (0,0,1369,770) still showed it, the second
(0,0,1182,665) still caught its tops — the final crop (0,0,1156,650) ends
above it and is verified clean at 100% (no letter tops, no bottom-row
artefacts). Trade-off: the bottom mats' bottom edges are cut. The bottom-row
grey scan for the progress bar was inconclusive noise (scene content); the
full frame was viewed at 100% with no progress bar or play pill.

### burst-pipe-pipes — INSTALLED 1470x827
White PVC drain pipes in an opened ceiling with red PEX pipe behind/below
them; excellent, sharp, well-lit. Tight close-up. The small DIY ELIE
watermark the browser reported is in the player black bar, outside the crop
— verified by viewing the full frame at 100%. (Same video as the held
condo-leak-hero, judged on this timestamp's own pixels: this timestamp is
sharp; the hero's was blurry/washed-out.) Alt unchanged.

### cabinets-box — INSTALLED 1475x830
Swollen brown particleboard edge clearly visible under a vanity countertop,
white cabinet door below; sharp. **Alt corrected** to "A swollen brown
particleboard edge under a vanity countertop above a white cabinet door" —
water droplets are NOT visible in this 18s frame (the 10s close-up showed
them; 8-13s is a ghosted transition). The installed file's droplets are lost,
but the display-size side-by-side
(`qa/images/stage-batch7/cabinets-box-side-by-side.jpg`, 1132x637) proves
the new frame reads clearly better than the installed close-up: sharper,
wider context, the swollen edge crisp across the full width.

### cabinets-drying — INSTALLED 832x468
Bathroom vanity with open lower shelves/cabinet, toilet, tub, and a black
air mover on the floor in front at right. The source is a VERTICAL handheld
video (832x828 player frame); the 16:9 band (0,360,832,828) keeps the vanity
+ air mover and drops the mirror. Trade-off: the air mover is partially cut
at the bottom edge (inherent to the source). The installed file carries
black pillarbox bars (round-2 note) — the new crop removes them entirely
and is 832px wide vs ~360px of scene in the installed file. Display-size
side-by-side (`qa/images/stage-batch7/cabinets-drying-side-by-side.jpg`,
1132x637) proves it: the new frame is clearly better. Alt unchanged.

### cape-coral-zip — INSTALLED 1470x827
Cape Coral canal with slab homes, screened lanais at left, docks and a boat
on a lift at right; excellent, sharp, well-lit. No banner or watermark in
the crop. Alt unchanged.

### ceiling-leak-drying — INSTALLED 1475x830
Blue air mover on a tile floor against a wall; the black floor drying mat is
mostly obscured behind the air mover (only a dark edge at top). **Alt
corrected** to "A blue air mover on a tile floor against a wall" — the mat
clause is dropped. Display-size side-by-side
(`qa/images/stage-batch7/ceiling-leak-drying-side-by-side.jpg`, 1132x637)
proves the new frame reads clearly better than the installed file (the
mover's details legible, the installed file mushy). Source is soft/shaky
handheld; the new frame is still much sharper. Alt corrected accordingly.

### condo-leak-units — INSTALLED 1475x830
Opened wall cavity with a black cast-iron drain pipe and metal clamp, wet
stained studs; excellent, sharp, well-lit. No banner or watermark in the
crop. Alt unchanged.

## Reuse net

`qa/images/reuse_check.py` (fresh disk reads vs the 99 PHP images) run on the
staged crops BEFORE install and re-run on the installed files AFTER install:
**0 exact md5 on all 8.** 1 close aHash flag — cabinets-drying vs
hero-sewage-cleanup.jpg / hero-sewage-cleanup-960w.jpg, dist 9 — adjudicated
NOT a reuse by full-size viewed pixels: the PHP photo is a hazmat-suited
technician vacuuming black sewage in a bathroom (white suit, respirator,
plastic containment, toilet) — a completely different photo from the
cabinets-drying crop (empty bathroom vanity, open shelves, black air mover,
no person). Same class as batch 6's ac-leak-ceiling flag: 8x8 aHash is weak
on bright/near-monochrome images.

## Verification

- `npm run build` exit 0, 34 pages.
- Page verifiers exit 0, FAILURES: none — areas, burst-pipe, cabinets,
  cape-coral, ceiling-leak, condo-leak.
- Probe (`qa/images/probe-fullres-batch7.py`, port 8937): FAILURES: none —
  overflow 0 at 1440/390/320 on all 6 changed pages; all 8 figures load at
  their installed natural sizes.
- Screenshots viewed: 6/6 desktop full-page + 6/6 mobile-390 top
  (`qa/shots/fullres-batch7/`) — every new figure renders in place, no
  defects. (The ceiling-leak + condo-leak desktop shots were viewed as
  50%-downscaled copies — the originals exceed the image reader's size
  limit; the figures were already verified at 100% in their staged crops.)
- EXIF: ImageDescription "fortmyerswaterdamagerestoration.us" on all 8;
  NO GPS on any (all inner pages); NO XMP (asserted in the install script).
  No upscaling: installed at the crops' native pixel sizes, JPG q85.

## Remaining after batch 7

41 slots not yet full-res = 31 fallback + 10 held (batch-6 count 49 minus
batch 7's 8 installs; areas-permits joins the held set). Held-for-different-
video: burst-pipe-hero, about-work, cast-iron-pipe-cleanup, condo-leak-hero,
slab-leak-hero, terms-hero, bonita-springs-river, privacy-policy-choices,
areas-permits — plus contact-areas (excluded from work: its installed photo
is correct) and appliance-leak-drying (installed photo is the good front
view, no re-capture needed). 2 of the fallback (flood-cleanup-drying,
vacant-home-drying) are the 480p-max 5Vl67YD38fQ source and also need
different videos, not re-captures. Next batch = next-worst of the
still-fallback rows from `qa/images/ledger-round2.md`.
