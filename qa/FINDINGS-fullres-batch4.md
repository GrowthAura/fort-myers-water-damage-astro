# YouTube full-res batch 4 — 7 heroes installed, 2 held

Date: 2026-11-30. Cloud-browser capture (browser-task:1fd7a4a3-0f68-5dc1-8bb6-b4dff1aed8f7,
Env 1, 11 min, captions off, genuinely SIGNED OUT — the browser signed out via
the account menu first; the window initially showed signed-in UI "AquaRevive
Restoration"): all 9 frames reported GOOD. Install coordinator QA by viewed
pixels; install script `qa/images/install-fullres-batch4.py`; probe
`qa/images/probe-fullres-batch4.py`; staging `qa/images/stage-batch4/`;
screenshots `qa/shots/fullres-batch4/`.
Commit: local only, on top of 4c13e3d (contact-hero fix). NOT pushed.

All 9 slots were heroes at 480x360 fallback. All 7 installed files are JPG q85,
byte-copy crops, no upscaling. EXIF ImageDescription
"fortmyerswaterdamagerestoration.us" on all; NO GPS, NO XMP (asserted by the
install script). Alt + width/height set from the real pixel size.

## Verdict table

| # | Slot | Old → New px | Verdict |
|---|---|---|---|
| 1 | fort-myers-beach-hero | 480x360 → **1000x750** | INSTALLED (COvfTSpnWrU @ 160s, 1080p) — alt corrected: worker BESIDE the stairs |
| 2 | how-it-works-hero | 480x360 → **1035x776** | INSTALLED (GUecuymrTVM @ 184s, 2160p 4K) — alt corrected: no moisture meter visible |
| 3 | mobile-home-hero | 480x360 → **1027x770** | INSTALLED (67ANuMRcjJo @ 24s, 1080p) |
| 4 | north-fort-myers-hero | 480x360 → **1035x776** | INSTALLED (iCNdHRoCags @ 9s, 1080p) |
| 5 | privacy-policy-hero | 480x360 → **1027x770** | INSTALLED (COvfTSpnWrU @ 20s, 1080p) — alt corrected: removing the vanity |
| 6 | sewage-cleanup-hero | 480x360 → **1027x770** | INSTALLED (BA4J1O0wsA8 @ 38s, 720p max) |
| 7 | slab-leak-hero | 480x360 → — | HELD — new 4K frame shows no slab edge, fitting or muddy water |
| 8 | terms-hero | 480x360 → — | HELD — new frame is a red log cabin in a mountain valley, not Fort Myers |
| 9 | water-heater-leak-hero | 480x360 → **1027x770** | INSTALLED (7-cCcYviJqQ @ 12s, 1080p) |

## Per-slot proof (all staged crops viewed at 100%)

1. **fort-myers-beach-hero** — shot 025255 (COvfTSpnWrU @ 160s; the ledger's
   t≈80 is WRONG — at 1:20 the video shows the bathroom demo, see #5; the
   exterior shot is brief at ~2:40), 1080p. White elevated house at left,
   prominent white exterior staircase at right foreground, worker in the yard
   BESIDE the stairs (not on them), ground-level enclosure below; sharp, sunny,
   well-lit. The browser claimed a small channel watermark bottom-right — NO
   watermark found in the pixels at 100%. The ONLY player-chrome artifact in
   the whole batch is a red progress-bar seek-handle dot in this frame
   (30 red px at x929–939, y766–769), killed by shaving the crop bottom to
   y=750: installed crop (250,0,1250,750) → 1000x750. ALT CORRECTED: "An
   elevated white home with a white exterior staircase, a worker in the yard
   beside the stairs and a ground level enclosure below". Ledger source note
   corrected to 160s.
2. **how-it-works-hero** — shot 024706 (GUecuymrTVM @ 184s; requested 170s
   shows only the dehumidifier/meter close-up without the technician; 184s is
   the same scene sequence WITH him), 2160p 4K, sharp, well-lit. Technician
   crouching at a hallway wall, hand flat on the wall, blue dehumidifier at
   the right; NO moisture meter visible in frame. Crop (443,0,1478,776) →
   1035x776. ALT CORRECTED: "A technician crouching at a hallway wall with a
   blue dehumidifier at the right". Disclosure: RCR branding on the cap +
   dehumidifier — same class as the TRAMEX/Dri-Eaz equipment labels.
3. **mobile-home-hero** — shot 024748 (67ANuMRcjJo @ 24s; ledger t≈20),
   1080p. Rotten water-stained mobile-home floor with a hole and pink
   insulation through a doorway (white door at left); sharp, well-lit, slight
   softness in the dark hole area only. The browser claimed a small Drew's
   channel watermark bottom-right — NO watermark found in the pixels at 100%.
   Crop (225,0,1252,770) → 1027x770. Display-size side-by-side
   (`qa/images/stage-batch4/mobile-home-side-by-side.jpg`, left=new,
   right=installed, both 495x371) proves genuinely better. Alt unchanged.
4. **north-fort-myers-hero** — shot 024821 (iCNdHRoCags @ 9s; ledger t≈10),
   1080p. Man kneeling beside an opened rotten floor section in a
   manufactured home; sharp, well-lit (window backlight at right). The
   browser claimed a Straight Arrow channel watermark bottom-right — NO
   watermark found in the pixels at 100%. Crop (0,0,1035,776) → 1035x776.
   Alt unchanged.
5. **privacy-policy-hero** — shot 025312 (COvfTSpnWrU @ 20s; the ledger's
   t≈10 is WRONG — 0:10 is a black fade-in; the bathroom scene runs ~0:16–
   0:40, 20s is the cleanest frame), 1080p. Worker in a white protective
   suit (mask/cap, red gloves) removing a bathroom vanity in a flooded home;
   sharp, well-lit. The browser claimed a small channel watermark
   bottom-right — NO watermark found in the pixels at 100%. Crop
   (225,0,1252,770) → 1027x770. ALT CORRECTED: "A worker in a white
   protective suit removing a bathroom vanity in a flooded home" — he is
   removing the vanity, not tearing out a wall. Ledger source note corrected
   to 20s.
6. **sewage-cleanup-hero** — shot 024847 (BA4J1O0wsA8 @ 38s; ledger t=35),
   720p MAX. Two technicians in white protective suits and respirators
   removing sewage water from a flooded basement, work light at right; sharp,
   well-lit. YouTube's 'AI content' label is on the PAGE, not burned into
   the frame; no banner in frame. Crop (200,0,1227,770) → 1027x770.
   Display-size side-by-side (`qa/images/stage-batch4/sewage-cleanup-side-by-side.jpg`,
   left=new, right=installed, both 495x371) proves genuinely better — sharper,
   both techs fully visible, no work-light glare. Alt unchanged.
7. **slab-leak-hero** — HELD. Shot 025414 (NJWss4WGBHA @ 204s; requested 170s
   is a blurry close-up of a mud clod over the hole), 2160p 4K, sharp,
   flashlit — but the frame is a muddy close-up: blue-gloved hand + trowel +
   mud clods, examined at 100% (centre + bottom-left zooms). NO visible
   concrete slab edge, NO clearly identifiable pipe fitting, NO muddy water —
   0/3 of the installed alt's claims are visible. The INSTALLED 480x360
   frame DOES show the hole + a pipe fitting + the white slab edge at left,
   so it is better for the page. The brief forbade re-opening the browser,
   so the wider hole view at ~3:17 (1080p, if it shows the slab context)
   was NOT captured — all NJWss4WGBHA snapshot dirs carry t=170s in their
   manifests. A better hero needs a different video or a 3:17 re-capture.
8. **terms-hero** — HELD. Shot 025005 (ANsiGdDGyT8 @ 0s), 1080p, sharp,
   well-lit — but it is a DIFFERENT scene from the installed frame: a red
   LOG CABIN in a mountain valley with pines, unambiguously not Fort Myers.
   The installed 480x360 frame is a maroon street building standing in
   floodwater (at least plausibly a Florida street scene) — a better place
   fit. The shot lasts only ~0:00–0:03. A genuinely Fort Myers flood shot
   needs a different video.
9. **water-heater-leak-hero** — shot 025108 (7-cCcYviJqQ @ 12s exact), 1080p.
   Grey water heater with a rusty brown puddle/stain spreading across the
   concrete floor around the tank base in a utility room (shelves at right);
   exact match, sharp, well-lit, no caveat. Crop (451,0,1478,770) →
   1027x770. Alt unchanged.

## Reuse net (fresh disk reads, before install)

- md5 + 8x8 aHash of the 7 staged crops vs the 99 PHP images
  (`qa/images/reuse_check.py`): **0 exact matches**; 3 close aHash flags,
  ALL adjudicated FALSE POSITIVES by full-size viewed pixels:
  - how-it-works vs PHP help-sewage-cleanup.jpg (dist 9): different
    person/room/subject — hi-vis tech at a hallway wall vs white-suited
    worker vacuuming sewage in a bathroom.
  - mobile-home vs PHP kinds-water-heater-leak.jpg (dist 7): rotten floor +
    pink insulation vs rusty water heater in a garage with boxes.
  - mobile-home vs Astro cabinets-drying.jpg (dist 10): rotten floor vs
    bathroom vanity + toilet + air mover.
- aHash vs the other installed Astro images: nearest 10–17 (no close flags).
- Re-run on the 7 INSTALLED files after install: 0 exact, nearest aHash
  13–15 (all > 10, no close flags).

## Verification

- `npm run build` exit 0 (34 pages).
- All 9 page verifiers exit 0, FAILURES: none — 7 changed pages
  (fort-myers-beach, how-it-works, mobile-home, north-fort-myers,
  privacy-policy, sewage-cleanup, water-heater-leak) + 2 held pages re-run
  unchanged (slab-leak, terms).
- Playwright probe (throwaway server :8934, killed by PID): overflow 0 at
  1440/390/320 on all 7 changed pages; all 7 new heroes load complete with
  their new natural sizes (1000x750 / 1035x776 / 1027x770 / 1035x776 /
  1027x770 / 1027x770 / 1027x770).
- Screenshots viewed with my own eyes: 7/7 desktop hero-zone renders +
  7/7 mobile-390 tops (`qa/shots/fullres-batch4/`). All 7 new heroes render
  in place, sharp, no cursor/watermark/button/banner. Mobile tops clean
  (header + hamburger, breadcrumb, H1, lede, call button, no overflow).

## Flags for the parent

1. **Slab-leak-hero** needs a different video or a 3:17 re-capture (see slot
   7 above). The installed frame stays — it is the better photo.
2. **Terms-hero** needs a different video for a genuinely Fort Myers flood
   shot (see slot 8). The installed frame stays — it is the better place
   fit.
3. **How-it-works-hero:** RCR branding on the cap + dehumidifier
   (disclosed). If zero source branding is ever required, this slot needs a
   different video.
4. **Browser watermark claims were wrong 4/4 this batch** (fort-myers-beach,
   mobile-home, north-fort-myers, privacy-policy): the browser reported a
   small channel watermark bottom-right on all four, and NO watermark exists
   in any of the four frames at 100%. Watermark claims must keep being
   checked against the pixels, never trusted.
5. **Ledger timestamps corrected:** fort-myers-beach 80s → 160s,
   privacy-policy 10s → 20s (both wrong in the ledger; the browser's
   corrections are verified by the frames). Also corrected in the ledger:
   how-it-works 170s → 184s, mobile-home ~20s → 24s, north-fort-myers ~10s
   → 9s, sewage-cleanup 35s → 38s.

## Follow-ups (not blockers)

- **63 slots remain not yet full-res** after batch 4 (measured from
  `qa/images/ledger-round2.md`, 100 rows total: 56 still fallback + 7 HELD).
  The 7 held-for-different-video: burst-pipe-hero, about-work,
  cast-iron-pipe-cleanup, condo-leak-hero, slab-leak-hero, terms-hero +
  contact-areas (excluded — its installed photo is correct, no work remains
  there). Of the 56 fallback, 2 (flood-cleanup-drying, vacant-home-drying)
  are the 480p-max 5Vl67YD38fQ source and need different videos, not
  re-captures. Next batch = next-worst of the 56 from the ledger.
- The browser task ran genuinely signed out this time (signed out via the
  account menu first) — the pattern that works; keep it for batch 5.
