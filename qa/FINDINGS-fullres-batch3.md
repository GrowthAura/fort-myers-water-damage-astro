# YouTube full-res batch 3 — 7 heroes installed, 1 held, 1 flagged

Date: 2026-11-30. Cloud-browser capture (browser-task:93c5c759-c399-5245-bb00-dad45db1d244,
Env 1, 6 min, captions off, signed out): 8 of 9 frames captured, 1 reported no good
frame. Install coordinator QA by viewed pixels; install script
`qa/images/install-fullres-batch3.py`; probe `qa/images/probe-fullres-batch3.py`;
staging `qa/images/stage-batch3/`; screenshots `qa/shots/fullres-batch3/`.
Commit: local only, on top of 5762288 (batch 2). NOT pushed.

All 9 slots are heroes at 480x360 fallback. All 7 installed files are 940x705
(4:3, native crop, JPG q85, no upscaling). EXIF ImageDescription
"fortmyerswaterdamagerestoration.us" on all; NO GPS, NO XMP (asserted by the
install script). Alt + width/height set from the real pixel size.

## Verdict table

| # | Slot | Old → New px | Verdict |
|---|---|---|---|
| 1 | cape-coral-hero | 480x360 → **940x705** | INSTALLED (gF-M9Kx5ojA @ 104s, 1080p60) |
| 2 | ceiling-leak-hero | 480x360 → **940x705** | INSTALLED (kMcbTJaVPuU @ 235s, 1080p) — alt corrected white → beige |
| 3 | condo-leak-hero | 480x360 → — | HELD — new 4K frame not genuinely better at display size |
| 4 | contact-hero | 480x360 → — | FLAGGED — installed frame IS the ghosted dissolve frame; parent's call |
| 5 | cost-hero | 480x360 → **940x705** | INSTALLED (jg45cIRuBHM @ 4s, 1080p) — alt corrected to two movers |
| 6 | disclaimer-hero | 480x360 → **940x705** | INSTALLED (COvfTSpnWrU @ 125s, 1080p) — alt corrected studs → joists |
| 7 | drying-hero | 480x360 → **940x705** | INSTALLED (8R7hLGBumgU @ 38s, 720p max) — alt corrected |
| 8 | first-hour-checklist-hero | 480x360 → **940x705** | INSTALLED (4fD6fy2PNM0 @ 8s exact, 1080p) |
| 9 | floors-hero | 480x360 → **940x705** | INSTALLED (lX8-FL29btU @ 59s, 1080p) |

## Per-slot proof (all staged crops viewed at 100%)

1. **cape-coral-hero** — shot 022607 (gF-M9Kx5ojA @ 104s; requested 100s),
   1080p60. Square hole through tile into concrete slab with muddy water;
   fisheye wide-angle, sharp, well-lit. Crop (200,0,1140,705): mouse cursor
   (x~1170) and the red YouTube Subscribe button (bottom-right corner)
   excluded by the right edge. The worker's shoe-cover foot at the bottom is
   part of the scene. Alt unchanged.
2. **ceiling-leak-hero** — shot 022638 (kMcbTJaVPuU @ 235s; requested 230s),
   1080p. Ceiling with a dark square hole and peeling water-stained paint.
   Crop (180,0,1120,705): cursor (x~1160) + red button excluded. ALT
   CORRECTED: the ceiling is beige/tan, NOT white.
3. **condo-leak-hero** — HELD. Shot 022716 (A5ADFInxg4s @ 17s; requested
   12s), 2160p 4K: wet ceiling bulge with droplet trail — the scene matches,
   but the source is blurry/washed-out gray, low contrast, soft despite 4K
   (the DIY ELIE watermark bottom-right was excludable by crop; sharpness
   is the blocker, not the watermark). Display-size side-by-side
   (`qa/images/stage-batch3/condo-side-by-side.jpg`, left=new, right=
   installed, both 495x371): the new frame is NOT genuinely better — same
   washed-out scene, looser framing, the installed frame is tighter. Same
   bar as batch 2's burst-pipe-hero hold. A better hero needs a different
   video.
4. **contact-hero** — FLAGGED, NOT changed. The INSTALLED 480x360 frame IS
   the dissolve-ghosted frame: the technician's face is doubled and the
   truck scene shows through him — a real defect, live since the round-2
   install (verified by viewing `public/images/contact-hero.jpg`). The video
   ANsiGdDGyT8 has NO clean frame of the intended scene (tech + tablet +
   Sunbelt Rentals truck + SERVPRO wrapped truck): 30s loads black, ~32s is
   the ghosted dissolve — checked across all 10 look.0.jpg shots in the
   browser task (022723–022807), which also show the video's other scenes
   (gutted room + bathtub ~37s, hazmat crew bagging debris). The clean 28s
   frame (022807) shows only the SERVPRO wrapped truck + tech walking, and
   the truck door carries a third-party phone number "480-503-2090" (Phoenix
   area code) legibly. A phone-free tight crop IS possible ((0,0,850,638) of
   the 022807 player frame: truck front + tech, phone at x~880 excluded, no
   player chrome) but it changes the scene and drops the "Fort Myers home"
   claim — the parent's call (tight crop / illustration / new-video hunt).
   The ghosted frame stays until he decides. NOT an illustration candidate
   unilaterally: the slot holds a real photo (same precedent as batch 2's
   contact-areas decision).
5. **cost-hero** — shot 022928 (jg45cIRuBHM @ 4s; requested 5s), 1080p. The
   wide frame shows three blue air movers, but the mouse cursor sits ON the
   right mover (x~1185) and no 4:3 crop can include all three movers without
   it. All 7 alternate look.0.jpg shots were checked (black/loading, quality
   menu open, close-up single mover, same frame with controls visible) — the
   chosen look.1.png frame is the best available. Installed crop (0,0,940,705)
   keeps the left + centre movers, black drying mats and cords, clean of
   cursor and the Express watermark (bottom-right corner). ALT CORRECTED: two
   movers in frame, no dehumidifier visible.
6. **disclaimer-hero** — shot 023019 (COvfTSpnWrU @ 125s; requested 120s),
   1080p. Gutted room, pink insulation piles, exposed ceiling joists, worker
   clearing debris; sharp, well-lit. Crop (160,0,1100,705): cursor (x~1255)
   excluded. ALT CORRECTED: the exposed framing is ceiling joists, not wall
   studs.
7. **drying-hero** — shot 023044 (8R7hLGBumgU @ 38s; requested 35s), 720p
   max. Two blue air movers + black dehumidifier + yellow hose + flood-cut
   walls with exposed studs. Crop (100,0,1040,705): cursor (x~1290)
   excluded. ALT CORRECTED: two movers, and the dehumidifier at bottom-left
   is BLACK, not blue. Disclosure: the dehumidifier carries a small Dri-Eaz
   equipment label — same class as the batch-2 TRAMEX label.
8. **first-hour-checklist-hero** — shot 023112 (4fD6fy2PNM0 @ 8s exact),
   1080p. Hand turning a blue washer supply valve on a green wall with a
   second blue valve beside it; exact match. Crop (180,0,1120,705): cursor
   (x~1210) + tiny channel watermark (bottom-right) excluded. Alt unchanged.
9. **floors-hero** — shot 023137 (lX8-FL29btU @ 59s; requested 55s), 1080p.
   Vinyl planks with a section removed, black underlayment exposed with water
   beading on it and a lifted plank; exact match, sharp, well-lit. Crop
   (160,0,1100,705): cursor (x~1255) excluded. Alt unchanged.

## Reuse net (fresh disk reads, before install)

- md5 + 8x8 aHash of the 7 staged crops vs the 99 PHP images
  (`qa/images/reuse_check.py`): **0 exact matches**; nearest aHash distances
  14–24 (all > 10, no close flags at all).
- aHash vs the other installed Astro images: nearest distances 14–23 (no
  close flags). Small distances vs each slot's OWN installed counterpart are
  expected (same scene, same video, different moment/resolution: floors
  dist=5, disclaimer dist=6, cape-coral dist=10).

## Verification

- `npm run build` exit 0 (34 pages).
- All 9 page verifiers exit 0, FAILURES: none — 7 changed pages (cape-coral,
  ceiling-leak, cost, disclaimer, drying, first-hour-checklist, floors) + 2
  held pages re-run unchanged (condo-leak, contact).
- Playwright probe (throwaway server :8933, killed by PID): overflow 0 at
  1440/390/320 on all 7 changed pages; all 7 new heroes load complete with
  natural size 940x705.
- Screenshots viewed with my own eyes: 7/7 desktop hero-zone renders +
  7/7 mobile-390 tops (`qa/shots/fullres-batch3/`). All 7 new heroes render
  in place, sharp, no cursor/watermark/button/banner. Mobile tops clean
  (header + hamburger, breadcrumb, H1, lede, call button, no overflow).

## Flags for the parent

1. **Contact-hero — needs your call (see slot 4 above).** The live hero is a
   ghosted dissolve frame. Options: (i) install the tight-cropped 28s frame
   ((0,0,850,638) of the 022807 player frame) with a corrected alt, (ii) a
   3D illustration per the owner's order, or (iii) a new-video hunt.
2. **Condo-leak-hero** needs a different video for a genuinely better hero
   (A5ADFInxg4s is washed-out throughout the ceiling sequence).
3. **Drying-hero:** Dri-Eaz equipment label on the dehumidifier (disclosed).
   If zero source branding is ever required, this slot needs a different
   video.
4. **Cape-coral-hero:** fisheye wide-angle from a GoPro-style source
   (disclosed); the photo itself is the slab-hole scene the page needs.

## Follow-ups (not blockers)

- **65 slots remain at fallback resolution** after batch 3 (measured from
  `qa/images/ledger-round2.md`, 100 rows total: 63 INSTALL-as-is + 2
  INSTALL-alt-corrected, 5 HELD, 1 FLAGGED, 29 installed full-res/
  illustration). The 65 are the next-batch pool — but 2 of them
  (flood-cleanup-drying, vacant-home-drying) are the 480p-max 5Vl67YD38fQ
  source and need different videos, not re-captures. On top of the 65:
  4 held-for-different-video (burst-pipe-hero, about-work,
  cast-iron-pipe-cleanup, condo-leak-hero) and 1 flagged (contact-hero) —
  70 slots not yet full-res in total (contact-areas excluded: its installed
  photo is correct, no work remains there). Next batch = next-worst of the
  65 from the ledger.
- The browser task's window displayed signed-in UI (Create/Notifications/
  Avatar) throughout the run, although no sign-in was performed and no
  account actions were taken — noted for the record; future browser tasks
  should confirm the signed-out state at the start.
