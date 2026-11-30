# YouTube full-res batch 5 — 7 figures installed, 3 held

Date: 2026-11-30. Cloud-browser capture (browser-task:a4c13e6b-da7b-5fb1-a977-a6c2e0110a05,
Env 1, 15 min, captions off, genuinely signed out): all 10 frames captured.
Install coordinator QA by viewed pixels; install script
`qa/images/install-fullres-batch5.py`; probe
`qa/images/probe-fullres-batch5.py`; staging `qa/images/stage-batch5/`;
screenshots `qa/shots/fullres-batch5/`.
Commit: local only, on top of c5dbf5a (batch 4). NOT pushed.

All 10 slots were section figures (not heroes) at fallback resolution. All 7
installed files are JPG q85, byte-copy crops, no upscaling. EXIF
ImageDescription "fortmyerswaterdamagerestoration.us" on all; NO GPS, NO XMP
(asserted by the install script). Alt + width/height set from the real pixel
size. Reuse net (`qa/images/reuse_check.py`, fresh disk reads vs the 99 PHP
images): 0 exact md5 on all 7; one close aHash flag (ceiling-leak-sagging vs
hero-sewage-cleanup.jpg, dist 10) adjudicated NOT a reuse by full-size viewed
pixels — the PHP photo is a hazmat-suited technician vacuuming sewage in a
bathroom with a toilet; a different photo entirely.

## Verdict table

| # | Slot | Old → New px | Verdict |
|---|---|---|---|
| 1 | bonita-springs-river | 499x360 → — | HELD — 360p-max video, same moment, no genuine gain (side-by-side proves it) |
| 2 | privacy-policy-choices | 499x360 → — | HELD — 360p-max video, same moment, no genuine gain (side-by-side proves it) |
| 3 | ac-leak-mapping | 640x284 → **1037x460** | INSTALLED (6LHEO6giT2A @ 0s, 1080p) — alt corrected: no hand visible |
| 4 | lehigh-acres-well | 640x288 → **1474x663** | INSTALLED (9fTzXVIQDBY @ 125s, 1080p) |
| 5 | cast-iron-pipe-camera | 640x295 → **1464x675** | INSTALLED (LFIcRlAOFw0 @ 25s, 720p max) |
| 6 | slab-leak-drying | 640x299 → **1201x561** | INSTALLED (0INQhLXmkCs @ 14s, 1080p) |
| 7 | ceiling-leak-sagging | 544x360 → **1251x828** | INSTALLED (UerSWuet54Y @ 576s, 720p max) |
| 8 | lehigh-acres-services | 640x306 → **1471x703** | INSTALLED (0INQhLXmkCs @ 33s, 1080p) |
| 9 | cape-coral-water | 640x320 → **1474x737** | INSTALLED (cOkqhYAlu4U @ 201s, 2160p 4K) |
| 10 | slab-leak-hero (re-capture) | 480x360 → — | HELD — sharper, but worker's head cut at top + fitting obscured by plastic sheet |

## Per-slot proof (all staged crops viewed at 100%)

1. **bonita-springs-river** — HELD. Shot 031009 (h-YUmmO8ZFs @ 64s;
   requested 60s), 360p MAX (only option). Woman in waders photographing a
   flooded street, blue dumpsters floating at left; sharp/well-lit. AP
   watermark top-right (left edge x=1161, measured). But the video tops out at
   360p, so the browser screenshot is an UPSCALE of a 640x360 frame — a crop
   from it has LESS effective detail (~460x360) than the installed 499x360
   file. Display-size side-by-side
   (`qa/images/stage-batch5/bonita-river-side-by-side.jpg`, 1132x817,
   left=new crop, right=installed) proves no genuine gain; the new crop's
   framing is also slightly tighter on the woman (her right side at the crop
   edge). Installed file stays. Same 360p ceiling as the bonita-springs-hero
   illustration source.
2. **privacy-policy-choices** — HELD. Shot 031049 (h-YUmmO8ZFs @ 106s;
   requested 100s), 360p MAX. Couple in waders standing in floodwater in
   front of flooded Bonita Springs homes. AP watermark top-right. Same 360p
   ceiling as #1: a crop from the upscaled screenshot has LESS effective
   detail (~454x360) than the installed 499x360 file. Display-size
   side-by-side (`qa/images/stage-batch5/privacy-choices-side-by-side.jpg`,
   1132x817) proves no genuine gain; the installed framing (man's face more
   toward camera) is as good or better. Installed file stays.
3. **ac-leak-mapping** — INSTALLED 1037x460. Shot 031138 (6LHEO6giT2A @ 0s
   exact), 1080p. Thermal camera close-up, yellow/pink thermal image of a
   wall/door, louvered door at left, wooden floor at right. The burned-in
   "CALIBER HOME INSPECTIONS, LLC" banner (white-text top row y=620) and the
   person's leg at top-right are both excluded by ending the crop at x=1037
   (banner starts x~1050). The display is fully visible with all three
   on-screen readings (73.2, 77.3, 70.0). The camera's top curve and E8 logo
   are cut by this crop — no clean crop keeps both the full display and the
   camera top at the slot ratio (the display bottom y~660 and the banner top
   y~620 overlap in y; the first staged crop (0,30,1290,602) cut the display
   bottom and was rejected + restaged twice). Disclosed trade-off. The
   installed 640x284 file ALSO shows no hand, and carries a tiny CALIBER
   house-logo sliver at its bottom-right corner — the new crop REMOVES that
   sliver. ALT CORRECTED: "A hand holding a thermal camera showing a yellow
   and pink thermal image of a wall" -> "A thermal camera showing a yellow
   and pink thermal image of a wall" — no hand is visible in ANY frame of
   this video (the browser's "hand partially visible at the top edge" was not
   borne out by pixels; the installed alt was wrong for the installed file
   too). Crop (0,215,1037,675) → 1037x460.
4. **lehigh-acres-well** — INSTALLED 1474x663. Shot 031226 (9fTzXVIQDBY @
   125s; requested 120s was an electrical switch, not the scene), 1080p.
   Pressure gauge top-left, brass valves centre, blue PEX pipe bottom-left,
   hand turning a valve centre-right. "THE FAMILY Handyman" watermark
   (grey-text top row y=704, measured) excluded by ending the crop at y=663
   (41px margin). Hand slightly motion-blurred, gauge/valves sharp. Crop
   (0,0,1474,663) → 1474x663.
5. **cast-iron-pipe-camera** — INSTALLED 1464x675. Shot 031602 (LFIcRlAOFw0
   @ 25s; requested 20s was the trench/monitor setup), 720p MAX.
   Sewer-camera view looking down a dark scaled/corroded cast-iron pipe,
   pipe opening centred. Burned-in "4 ft" distance overlay (x~1010-1190,
   y~690-760, located by viewing the bottom-right quadrant at 100% — the
   pale-text detector's y=600 was a false positive from pipe texture)
   excluded by ending the crop at y=675. Camera-light flare washes out the
   bottom-left corner (in the scene, same as the installed file). Crop
   (5,0,1469,675) → 1464x675.
6. **slab-leak-drying** — INSTALLED 1201x561. Shot 031647 (0INQhLXmkCs @
   14s), 1080p. Flood-cut wall with exposed studs and CertainTeed insulation,
   blue dehumidifier on a tile floor (grey dehumidifier partly at right).
   Phone "866-869-4167" (white-text bottom y=108, measured), "FLOOD DAMAGE
   PRO" (bottom y~90) and "Available 24/7" blue banner (top y=682, measured)
   are ALL excluded by the crop (200,120,1401,681): starts below the phone
   and logo, ends above the banner. The left windowsill is cut by this crop
   (disclosed). Crop (200,120,1401,681) → 1201x561.
7. **ceiling-leak-sagging** — INSTALLED 1251x828. Shot 031723 (UerSWuet54Y
   @ 576s; requested 570s had a man drilling obscuring the panel), 720p MAX.
   Popcorn ceiling panel sagging down with a large brown water stain, worker
   in mask/ear protection bottom-right not obscuring the panel; slight
   softness; no banner/watermark. Crop (110,0,1361,828) → 1251x828.
8. **lehigh-acres-services** — INSTALLED 1471x703. Shot 031816 (0INQhLXmkCs
   @ 33s; video only 0:39 long), 1080p. Two orange Ridgid air movers
   foreground/right, blue LGR 2000 dehumidifier centre-back, concrete slab
   floor with flood-cut baseboards on both sides. Phone-number banner
   (bottom y~80) and "FLOOD DAMAGE PRO" logo (bottom y~110, located by
   viewing the top-right corner at 100%) are both excluded by the crop
   (0,125,1471,828). CAUGHT IN QA: the first staged crop (0,100,1474,805)
   had the FLOOD DAMAGE PRO logo visible at its top-right corner — the
   white-text detector's y=79 was wrong (the logo text is light grey, below
   the detector's >225 threshold); restaged to start y=125 and re-verified
   at 100%. The LGR 2000 label sits at the top edge, slightly cut — same as
   the installed file. Crop (0,125,1471,828) → 1471x703.
9. **cape-coral-water** — INSTALLED 1474x737. Shot 032316 (cOkqhYAlu4U @
   201s; requested 200s), 2160p 4K. Flooded drinking-water meter box in
   grass, dark/brown water, meter visible in the centre, probe stick at left,
   grass all around; exact match, sharp/well-lit. The tiny channel subscribe
   mark at the extreme bottom-right edge is excluded by ending the crop at
   y=737 (PIL scan found no red pixels in the bottom-right corner). Crop
   (0,0,1474,737) → 1474x737.
10. **slab-leak-hero** (re-capture) — HELD. Shot 032421 (NJWss4WGBHA @ 199s;
    requested 197s), 2160p 4K. Wider view of the hole cut in the concrete
    slab with the slab edge clearly visible as a white edge across the top of
    the hole, wet muddy soil at the bottom, copper pipe at bottom-left. The
    new frame IS sharper — but the worker's head is cut at the top edge and
    the pipe fitting is obscured by the plastic sheet the worker is holding
    over the hole's centre (the Quikrete bag at bottom-right is excluded by
    the crop). Display-size side-by-side
    (`qa/images/stage-batch5/slab-leak-hero-side-by-side.jpg`, 495x371,
    left=new crop, right=installed) proves it. The installed 480x360 frame
    shows the hole + a pipe fitting + muddy water + the white slab edge
    cleanly with no people — the better hero even though softer. A crop
    starting below the head (y=100) still hides the fitting behind the sheet,
    so no crop of this frame fixes it. Needs a different video. This is the
    second hold for this slot (batch 4 held the @ 204s muddy close-up for
    0/3 alt claims visible).

## Verification

- `npm run build` exit 0 (34 pages).
- Page verifiers exit 0, FAILURES: none — ac-leak, lehigh-acres,
  cast-iron-pipe, slab-leak, ceiling-leak, cape-coral (the 6 changed pages)
  + bonita-springs + privacy-policy (the 2 held pages, unchanged files,
  re-run as a guard).
- Probe `qa/images/probe-fullres-batch5.py` (Playwright, server :8935,
  killed by PID 3222 after — the pid file held the subshell's PID, not the
  server's; kill by the `ss` PID): FAILURES: none — overflow 0 at 1440/390/320
  on all 6 changed pages; all 7 installed figures load at their installed
  natural sizes.
- Screenshots viewed: 6/6 desktop full-page + mobile-390 top
  (`qa/shots/fullres-batch5/`). All 7 installed figures render in place,
  sharp, no overlays, no layout breakage; FAQ all open; footer clean.
- 1 alt correction (ac-leak-mapping, hand). No other alt changed.

## Remaining

63 slots were not yet full-res after batch 4; batch 5 installs 7 and holds 3,
so **56 slots remain not yet full-res** (counted from `qa/images/ledger-round2.md`
just now: 101 slot rows = 42 full-res installed + 3 illustrations + 47 fallback
+ 9 held). Of the 9 held, contact-areas needs NO replacement (its installed
photo is correct — excluded). The other 8 held slots need NEW-VIDEO hunts, not
re-captures: burst-pipe-hero, about-work, cast-iron-pipe-cleanup,
condo-leak-hero, slab-leak-hero, terms-hero, bonita-springs-river,
privacy-policy-choices. Two more fallback slots also need a new video rather
than a re-capture (their source is 5Vl67YD38fQ, 480p max):
flood-cleanup-drying, vacant-home-drying. Batches 6+ continue worst-first from
the ledger. The 360p-max videos (h-YUmmO8ZFs, 5Vl67YD38fQ) cannot yield a
genuine full-res gain by re-capture — their slots need a different
(higher-res) video or an illustration per the owner's order, not another
capture from the same source.
