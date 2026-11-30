# YouTube full-res batch 8 — 7 installed, 2 held — 2026-11-30 (local only)

Cloud-browser capture: browser-task:928c5991-35ae-5cd8-ab83-33375e73c57c,
Environment 1, 04:24-04:32 UTC (8 min), captions off, genuinely signed out
(Sign in button, no avatar/Create in every screenshot). 9/9 frames captured;
all adjudicated by viewed pixels at 100% before install. Install script:
`qa/images/install-fullres-batch8.py` (Arizona venv python). Probe:
`qa/images/probe-fullres-batch8.py` (port 8938, killed by verified PID
after — note: the PID file held a stale PID 11154; the live server was
found via `ss` and killed by its verified PID 11158).

## Verdict table

| Slot | Old → New px | Source | Verdict |
|---|---|---|---|
| contact-ready | 640x360 → **1351x760** | GUecuymrTVM @ 83s, 2160p 4K | INSTALLED |
| cost-questions | 640x360 → **1351x760** | HE9aVU_9D-A @ 94s, 1080p max | INSTALLED |
| disclaimer-questions | 640x360 → **1351x760** | ANsiGdDGyT8 @ 63s, 1080p | INSTALLED |
| disclaimer-safety | 640x360 → **1351x760** | BA4J1O0wsA8 @ 31s, 720p max | INSTALLED |
| drying | 640x360 → **1351x760** | 8R7hLGBumgU @ 23s, 720p max | INSTALLED |
| drying-equipment | 640x360 stays | 9kcCq0y3evw @ 47s, 1080p | HELD — new frame cuts the dehumidifier off at the bottom edge |
| drying-moisture | 640x360 stays | HE9aVU_9D-A @ 192s, 1080p | HELD — new frame is a blurry wall corner, meter mostly out of frame |
| estero-pays | 640x360 → **1351x760** | GUecuymrTVM @ 27s, 2160p 4K | INSTALLED (alt corrected) |
| estero-season | 640x360 → **1351x760** | XEG6wl3htec @ 39s, 720p max | INSTALLED (alt corrected) |

2 alt corrections in this batch (both to match what the new frame actually
shows): estero-pays, estero-season. All alts dash-free. Width/height on
every img tag set from the file's real pixel size.

## Per-slot proof

### contact-ready — INSTALLED 1351x760
Empty apartment being dried, technician in a yellow shirt standing in the
middle of the room, blue dehumidifier + two air movers at right, crates at
left; sharp, well-lit. Same scene as the installed file, much sharper (the
installed file is the wider shot; the new frame is a closer shot of the
same moment). The 80s frame (shot 043111, 1475x830) carried hover-state
player chrome — progress bar at y~745, a "Day 6 - Drying" chapter pill and
a play button at the bottom-right — so the 83s frame (shot 043115,
1475x765) was used instead. The crop (62,0,1413,760) ends above the
bottom-edge progress bar (a red seek dot at y~762, verified by viewing the
bottom 40 rows at 2x). The browser's "Day 6 on-site" burned-in text at 80s
was the chapter pill (player chrome), not burned-in text — the 83s frame
carries no text. RCR branding on the cap + shirt ("RCR RUMSEY
CONSTRUCTION & RESTORATION") — same video as how-it-works-hero, already
disclosed there; DRI-EAZ branding on the dehumidifier is in-scene equipment
branding. The far-right air mover is partially cut at the right edge.
Alt unchanged.

### cost-questions — INSTALLED 1351x760
Man adjusting a yellow air mover on a hardwood floor, blue dehumidifier
behind him; sharp, well-lit. Same scene as the installed file, much
sharper. No banner or watermark in the crop. The "ZEUS EXTREME" label on
the air mover is in-scene equipment branding. Alt unchanged.

### disclaimer-questions — INSTALLED 1351x760
Split screen: man on the phone at a desk (bottom-left) and a woman on the
phone with a tablet (right), water overlay top/bottom; source is soft/old
(same video as the installed file). The display-size side-by-side
(`qa/images/stage-batch8/disclaimer-questions-side-by-side.jpg`, 1132x637)
proves the new frame reads clearly better than the installed 640x360 at
display size — faces, tablet and keyboard all crisper; the installed
upscaled version is mushy. Alt unchanged.

### disclaimer-safety — INSTALLED 1351x760
Technician in a white protective suit, respirator and yellow gloves taping
plastic sheeting to a wall in a basement; dark basement but the subject is
well-lit and sharp. Same scene as the installed file, much sharper. No
banner or watermark in the crop. Alt unchanged.

### drying — INSTALLED 1351x760
Two blue air movers and a black dehumidifier running in a room with flood
cut walls and floor drying mats, yellow hose; sharp, well-lit. Same scene
as the installed file, much sharper. No banner or watermark in the crop.
Alt unchanged. (Homepage figure — `index.astro`.)

### drying-equipment — HELD
The new frame (9kcCq0y3evw @ 47s, 1080p) shows the green/grey DRI-EAZ
dehumidifier only from the top half down — it is CUT OFF at the bottom edge
(handle + control panel visible, wheels and base out of frame) — and the
grey machine on the cabinet dominates the right side. The INSTALLED
640x360 file shows the FULL dehumidifier on wheels, the whole white cabinet
and the yellow hose running down — the better photo of "a dehumidifier and
a yellow hose beside a flood cut wall". Display-size side-by-side
(`qa/images/stage-batch8/drying-equipment-side-by-side.jpg`, 1132x637)
proves it. Sharper but worse-composed is not genuinely better — the same
call as batch 6's appliance-leak-drying hold. The new frame itself is
sharp (not motion-blurred), so the shaky-source caveat did not materialise;
the hold is on composition, not quality. Installed file stays; no
re-capture needed (the installed photo is the good full view).

### drying-moisture — HELD
The new frame (HE9aVU_9D-A @ 192s, 1080p) is a blurry close-up of a grey
wall corner + white baseboard; the hand at bottom-right holds a black
object (the meter, mostly out of frame) — you cannot tell it is a moisture
meter. The INSTALLED 640x360 file shows the meter clearly with its "REL"
display, the hand holding it against the wall at the baseboard, and the
pipe + hole — far better. Display-size side-by-side
(`qa/images/stage-batch8/drying-moisture-side-by-side.jpg`, 1132x637)
proves it. The browser's "No caveat" was wrong — the same class as batch
2's contact-areas wrong-scene capture and batch 4's wrong watermark claims.
The paid-promotion player label the browser mentioned is moot (the frame is
held). Installed file stays; no re-capture needed (the installed photo is
the good meter shot).

### estero-pays — INSTALLED 1351x760
Opened wall with a blue riser pipe (two blue couplings) and a technician
standing beside it; sharp, 4K. **Alt corrected** to "An opened wall with a
blue riser pipe and a technician standing beside it" — at 27s the
technician's hand is on his HIP (right hand on hip, elbow out), NOT
pointing (the pointing gesture is at ~22-24s, under the "5 floors
affected" text overlay that was correctly avoided). The installed file DID
show pointing, so the old alt was right for the old file; it is wrong for
the new one. RCR branding on the cap + shirt — same video as
how-it-works-hero, already disclosed there. No banner/watermark in the
crop.

### estero-season — INSTALLED 1351x760
A man pressing a moisture meter to a stained ceiling in a home; the meter
is clearly visible in his raised hand, the stain and a light fixture
visible. **Alt corrected** to "A man pressing a moisture meter to a
stained ceiling in a home" — neither the installed file (his arm raised,
meter out of frame entirely) nor the new frame shows pointing. Display-size
side-by-side (`qa/images/stage-batch8/estero-season-side-by-side.jpg`,
1132x637) proves the new frame is genuinely better: the meter is the
subject and it is visible. The channel watermark at bottom-right reported
by the browser is NOT in the player crop — verified by viewing the bottom
strip at 100% (the watermark, if any, sits in the player black bar).
Source is a soft 720p-max old video; the gain is real but modest.

## Reuse net

`qa/images/reuse_check.py` (fresh disk reads vs the 99 PHP images) run on
the staged crops BEFORE install and re-run on the installed files AFTER
install: **0 exact md5 on all 7, and no close aHash flags at all**
(nearest distances 15-22, all above the 10 flag threshold). Nothing to
adjudicate this batch.

## Verification

- `npm run build` exit 0, 34 pages.
- Page verifiers exit 0, FAILURES: none — contact, cost, disclaimer,
  drying, estero (homepage verifier is `qa/verify-homepage.py`).
- Probe (`qa/images/probe-fullres-batch8.py`, port 8938): FAILURES: none —
  overflow 0 at 1440/390/320 on all 5 changed pages; all 7 figures load at
  their installed natural sizes (1351x760).
- Screenshots viewed: 5/5 desktop full-page + 5/5 mobile-390 top
  (`qa/shots/fullres-batch8/`) — every new figure renders in place, no
  defects. (Desktop shots were viewed as 50%-downscaled copies — the
  originals exceed the image reader's size limit; the figures were already
  verified at 100% in their staged crops.) The contact map iframe is blank
  in headless — the known headless-only artifact; its tiles were confirmed
  live on 2026-11-30.
- EXIF: ImageDescription "fortmyerswaterdamagerestoration.us" on all 7;
  NO GPS on any (all inner pages); NO XMP (asserted in the install script).
  No upscaling: installed at the crops' native pixel sizes, JPG q85.

## Remaining after batch 8

33 slots not yet full-res, counted from `qa/images/ledger-round2.md`
(100 rows: 66 full-res/illustration + 1 contact-hero fix = 67 done; 20
fallback + 13 held = 33). Note: the batch-7 report's "41" was overstated
by 3 against the ledger — the ledger is the authority. Held-for-different-
video (9): burst-pipe-hero, about-work, cast-iron-pipe-cleanup,
condo-leak-hero, slab-leak-hero, terms-hero, bonita-springs-river,
privacy-policy-choices, areas-permits — plus the 2 fallback 5Vl67YD38fQ
slots (flood-cleanup-drying, vacant-home-drying, 480p max) that also need
different videos, not re-captures. drying-equipment, drying-moisture and
appliance-leak-drying need no re-capture (their installed photos are the
good ones). contact-areas is excluded (its installed photo is correct).
Next batch = next-worst of the still-fallback rows from
`qa/images/ledger-round2.md`.
