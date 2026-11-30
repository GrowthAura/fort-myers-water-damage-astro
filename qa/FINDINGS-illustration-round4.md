# Illustration round 4 — burst-pipe-hero, privacy-policy-choices, water-removal-surge (2026-11-30)

## Verdict

Three slots, **3 installed, 0 held**:

| Slot | Old → New px | Verdict |
|---|---|---|
| burst-pipe-hero | 480x360 → **960x720** | INSTALLED |
| privacy-policy-choices | 499x360 → **1200x866** | INSTALLED |
| water-removal-surge | 640x360 → **1280x720** | INSTALLED |

All three are flat-3D illustrations generated 1920x1280, centre-cropped to the
slot's exact ratio, LANCZOS resized, JPG q85, honestly labelled as
illustrations (NOT photos) in the ledger, per-page FINDINGS and here.
Installed locally only; NOT pushed.

## Why illustrations

Hunt round 3's browser capture (browser-task:647999b5, 2026-11-30 11:13–11:31
PKT, Env 1, captions off, genuinely signed out) found NO good real frame for
any of these three:

- burst-pipe-hero: primary Z-CtSZL88j0 "How To Handle A Burst Pipe" (4K) —
  all talking-head to camera at 0:05, 0:41, 1:01, 1:31, 2:02, no person bent
  under a bathroom sink with spraying water; alternate 2OhPo_5AEhs "Temporary
  Fix For Burst Pipe" (1080p) — wall-pipe / hole-in-wall repair, no under-sink
  spraying, THIPRO.COM burned watermark; backup Short oy9pFpoo0Mk — vertical
  source, burned-in "TURN THE WATER OFF!" text, under-cabinet view with no
  spraying person. The THIRD hunt round with no scene-exact landscape video
  for this slot (hunt round 1's hCyPFPdnlF0 + VVYvJrCDUd8 also failed).
- privacy-policy-choices: primary R7WqzOkbHB0 "'It's pretty much gone': Ft.
  Myers residents return home" (1080p) — boat, wrecked boats, interviews,
  aerials, WP burned watermark and SUBSCRIBE overlay, no couple in waders
  surveying a flooded home; alternate VcsWETLR4ag (4K) — vlogger selfie/bike,
  boat, debris/sand piles, no couple surveying a home.
- water-removal-surge: primary VcsWETLR4ag (4K, vertical source) — boat,
  debris, no two people wading knee-deep in brown floodwater on a flooded
  street; alternate tJe1XL9aWdA (1080p) — press conference, aerial Lee County
  boats, a SINGLE person wading (not two), burned yellow location banners,
  The Guardian watermark.

Per the owner's standing order (2026-11-30 ~05:37 PKT — for slots with NO good
real frame, CREATE a good 3D-style illustrated image, "pyaari si", and install
it), illustrations were generated instead. bPi5C1Nx0uI (AP restricted) was NOT
used anywhere.

## What was generated and installed

- burst-pipe-hero: generation
  `qa/images/illustrations/media-generation-burst-pipe-hero-illustration-0-4b0e0658-f455-466e-a39d-7c0dbc74ade6.webp`
  (1920x1280, NO EXIF groups at all), prompt: a person in work clothes bent
  over under an open bathroom sink cabinet, water spraying out from a burst
  pipe under the sink, seen from behind and to the side, holding a wrench.
  Install: centre-cropped to the exact 4:3 ratio, LANCZOS resized to 960x720
  (above the 495x371 display slot), JPG q85 (135,080 bytes).
- privacy-policy-choices: generation
  `qa/images/illustrations/media-generation-privacy-policy-choices-illustr-0-b22e1285-55ba-4f06-a637-5db4c6478ac3.webp`
  (1920x1280, NO EXIF groups at all), prompt: a couple in waders standing in
  brown floodwater in front of their flooded single-story home in Florida,
  surveying the damage, seen from behind at a natural distance. Install:
  centre-cropped to the exact 499/360 ratio, LANCZOS resized to 1200x866
  (above the ~1130px display slot), JPG q85 (214,147 bytes).
- water-removal-surge: generation v2
  `qa/images/illustrations/media-generation-water-removal-surge-illustrati-0-5391c78c-1f8a-47be-8cb8-14febc6141b5.webp`
  (1920x1280, NO EXIF groups at all), prompt: two people wading through brown
  floodwater on a flooded residential street in Florida after a hurricane, the
  water reaching up to their knees, seen from behind at a natural distance.
  Install: centre-cropped to the exact 16:9 ratio, LANCZOS resized to
  1280x720, JPG q85 (254,410 bytes). The v1 generation
  (`...-7dec7c9a-7c9b-4643-86ab-ba33c1409b30.webp`, same prompt without the
  knee-depth clause) was staged and viewed first, but its water reached only
  the figures' shins/ankles — NOT knee deep — so it was NOT installed; it
  stays as an untracked source in `qa/images/illustrations/`.
- Install script: `qa/images/install-illustration-round4.py` (Arizona venv
  python); staged crops viewed before install at
  `qa/images/stage-illustration-round4/`.
- Metadata (all three): fresh PIL save strips ALL source metadata (incl. any
  AI metadata); only EXIF ImageDescription
  `fortmyerswaterdamagerestoration.us` written back. NO GPS, NO XMP (asserted
  by reading each file back). No reuse net run: illustrations have no photo to
  reuse.

## Pixel check (viewed at 100%)

- burst-pipe-hero: person in denim overalls kneeling, bent over under the open
  bathroom sink cabinet, head bowed toward the cracked pipe, water spraying
  out in a fan and splashing across the cabinet floor; wrench in hand. The
  wrench hand is natural (fingers wrapped around the handle, thumb visible);
  the second hand near the spray is natural; face not visible (head bowed,
  seen from behind/side), no distortion. No text, no logos, no phone, no
  watermark. Minor, disclosed: the wrench carries a tiny illegible tool
  marking (in-scene equipment marking, same class as the earlier TRAMEX/ZEUS
  disclosures).
- privacy-policy-choices: a couple in green waders, seen from behind, standing
  in brown floodwater in front of their flooded single-story home (garage open
  with debris, palm trees, overcast sky). Faces not visible, hands natural
  (on hips), no distortion. No text, no logos, no phone, no watermark (the
  mailbox's red flag is not text).
- water-removal-surge (v2): two people in hooded jackets with backpacks, seen
  from behind, wading through brown floodwater on a flooded residential
  street (single-story homes, palm trees, overcast sky, floating debris).
  Faces not visible (hood + bucket hat), hands natural at their sides, no
  distortion. No text, no logos, no phone, no watermark. Minor, disclosed:
  the v2 figures read slightly younger (shorts, backpacks, bucket hat) than
  v1's hooded adults, and the waterline is just below the knee on the right
  figure, shin on the left, mid-stride — it reads as knee-deep wading at
  display size; the right palm tree is slightly cut at the frame edge
  (acceptable framing, same class as areas-permits' cut palm).

## Alt

- burst-pipe-hero — UNCHANGED: "A person bent over under a bathroom sink
  cabinet with water spraying out" — the illustration shows exactly what the
  alt claims.
- privacy-policy-choices — CORRECTED (explicit, areas-permits precedent):
  OLD "A couple in waders standing in floodwater surveying their flooded home
  in Bonita Springs" → NEW "A couple in waders standing in floodwater
  surveying their flooded home" — an illustration cannot show a specific
  place; the new alt is what the pixels show.
- water-removal-surge — CORRECTED (explicit, areas-permits precedent): OLD
  "Two people wading knee deep in brown floodwater on a flooded street in Lee
  County, Florida, after Hurricane Ian" → NEW "Two people wading knee deep in
  brown floodwater on a flooded street" — an illustration cannot show a
  specific place/event; the new alt is what the pixels show.
- `width`/`height` on each img tag set from the installed file's real pixel
  size.

## Verification

- `npm run build` exit 0 (34 pages).
- Page verifiers exit 0, FAILURES: none (burst-pipe, privacy-policy,
  water-removal).
- Probe `qa/images/probe-illustration-round4.py` (dist/ on :8944) —
  FAILURES: none. Overflow 0 at 1440/390/320 on all 3 pages. All 3 figures
  load at installed natural sizes; burst-pipe-hero displays 493x369 @1440
  (exact 4:3), privacy-policy-choices 1130x815 @1440 (exact 499/360),
  water-removal-surge 1130x636 @1440 (exact 16:9), no distortion. Probe server
  killed by verified PID (the PID file held a stale PID 14894 while the live
  server was 14899 — killed by the `ss`-verified PID, same class as batches
  7–9 and round 3).
- Screenshots viewed: 3 desktop full-page + 3 mobile-390
  (`qa/shots/illustration-round4/`) — all 3 illustrations sit cleanly in
  place (burst-pipe hero, privacy-policy "Your choices", water-removal "Storm
  surge and saltwater"), subjects whole and legible at mobile size. The two
  oversized mobile shots (burst-pipe, water-removal) were viewed as 50%
  downscales; figures were verified at 100% in the staged crops.
- The generated source webps stay untracked in `qa/images/illustrations/`
  (same as the pilot's and rounds 2–3's illustration sources).

## Remaining

Ledger-verified after this install: 100 rows, **86 done** (73 full-res photos
+ 13 illustrations: 3 pilot + areas-permits + 5 round 2 + 1 round 3 + 3 round
4), **14 held**. Fallback count is 0 (grep: 0 remaining `INSTALL as-is` /
`INSTALL, extra crop` rows). The 14 held = 1 excluded (contact-areas) + 10
no-recapture (installed photo is the good view: appliance-leak-drying,
drying-equipment, drying-moisture, first-hour-checklist-checklist,
first-hour-checklist-shutoff, fort-myers-beach-reentry, insurance-coverage,
north-fort-myers-floor, slab-leak-hero, terms-hero) + **3 still needing
different videos/illustrations**: sewage-cleanup-containment,
water-removal-equipment, condo-leak-hero (its real photo stays unless the
owner orders an illustration).
