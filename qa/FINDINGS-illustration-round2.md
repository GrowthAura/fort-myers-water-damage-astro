# Images — Illustration round 2 (2026-11-30)

Owner order 2026-11-30 ~05:37 PKT: for slots with NO good real frame, CREATE a
good 3D-style illustrated image ("pyaari si", proper image type) and install
it. Two hunt rounds (research + capture) found no good real frame for any of
these 5 slots, so all 5 get illustrations. All 5 are honestly labelled as
illustrations (NOT photos) in the ledger and in each page's FINDINGS.

## Verdict table

| Slot | Old → New px | Source | Verdict |
|---|---|---|---|
| about-work | 480×260 → 1200×650 | ILLUSTRATION, 1920×1280 generation | INSTALLED |
| cast-iron-pipe-cleanup | 480×260 → 1200×650 | ILLUSTRATION, 1920×1280 generation | INSTALLED |
| flood-cleanup-drying | 480×260 → 1200×650 | ILLUSTRATION, 1920×1280 generation | INSTALLED |
| vacant-home-drying | 480×260 → 1200×650 | ILLUSTRATION, 1920×1280 generation | INSTALLED |
| privacy-policy-sharing | 640×360 → 1280×720 | ILLUSTRATION, 1920×1280 generation | INSTALLED |

## Method

- Generated with the media image-generation pipeline, 1920×1280, flat-3D
  style, one prompt per slot describing exactly what the alt claims. Source
  files (untracked, as the pilot's + areas-permits'):
  `qa/images/illustrations/media-generation-<slot>-illustration-0-*.webp`.
  Source generations carry NO EXIF groups at all (verified by reading them
  back).
- Centre-cropped to the slot's exact ratio (480/260 → 1200×650; 16:9 →
  1280×720), LANCZOS resized, JPG q85. Install script:
  `qa/images/install-illustration-round2.py` (Arizona venv python). Staged
  crops viewed at 100% before install
  (`qa/images/stage-illustration-round2/`).
- Metadata: fresh PIL save strips ALL source metadata (incl. any AI
  metadata); only EXIF ImageDescription
  `fortmyerswaterdamagerestoration.us` written back (piexif, asserted by
  reading each file back). NO GPS, NO XMP (asserted).
- Alt text UNCHANGED for all 5 — each illustration shows exactly what its
  alt claims (verified by viewed pixels at 100%). `width`/`height` set from
  the installed files' real pixel sizes.
- No reuse net run: illustrations have no photo to reuse.

## Per-slot proof (all viewed at 100%)

- `about-work.jpg` (1200×650, 130,569 bytes): two workers in a basement
  room, orange wet vacuum bottom-left (whole, hose loop inside the frame),
  green dehumidifier bottom-right (whole), flood cut baseboards/studs along
  the right and back walls. No text, no logos, no phone, no distorted
  faces/hands (workers seen from behind/side, caps on). Hunt history:
  primary nRDLMvTDk7g vertical with permanent burned-in text banners;
  alternate xwnLqVPS4Bk single-presenter demo.
- `cast-iron-pipe-cleanup.jpg` (1200×650, 148,874 bytes): technician
  carrying a sheet of flood cut drywall past exposed studs, white
  dehumidifier centre-right, yellow wet vacuum bottom-right. No text, no
  logos, no phone, no distorted faces/hands. The dehumidifier's small display
  shows tiny illegible digits (in-scene equipment readout, same class as the
  TRAMEX/ZEUS disclosures in earlier batches). Hunt history: primary
  HWmLP4KnaJo vertical Short; alternate TxMC4MkLPRw static studio shot with
  burned-in captions. Round-2 research already flagged this slot as an
  illustration candidate.
- `flood-cleanup-drying.jpg` (1200×650, 121,972 bytes): two workers in a
  flood cut room, hose, yellow wet vacuum, grey dehumidifier, exposed studs.
  No text, no logos, no phone, no distorted faces/hands. Note: the left
  worker's hose is spraying water (reads as rinsing the studs) — the alt
  claims only "with a hose", so it stays accurate. Hunt history: primary
  TNxT6CxEpfI carries a legible third-party phone "(425) 279-7097" +
  HelpMeNow.com banners in every frame (disqualifying); alternate
  f1M2QKvYh7Y flood-cut kitchen at 1:32 is EMPTY.
- `vacant-home-drying.jpg` (1200×650, 147,938 bytes): flood cut room with
  exposed studs, a worker crouching beside a wet vacuum, grey dehumidifier at
  right. No text, no logos, no phone, no distorted faces/hands. Ledger note:
  this row's alt in the ledger drops the word "a" before "dehumidifier" (a
  pre-existing round-2 ledger transcription); the page alt reads "...and a
  wet vacuum and a dehumidifier" and that is what the illustration shows.
  Hunt history: primary jTmQ3hdhGG0's closest frame (0:24–0:29) has exposed
  studs + dehumidifier + air movers but NO crouching worker and NO wet
  vacuum, plus burned-in "Step 2: Dry it out" text and an EnduraFlood logo
  watermark.
- `privacy-policy-sharing.jpg` (1280×720, 136,984 bytes): two technicians
  working together at an open electrical panel in an apartment hallway (unit
  doors 101/102). No text, no logos, no phone, no distorted faces/hands.
  Door numbers are apartment unit numbers, not a phone number. The tool bag
  at the bottom edge is slightly cut — acceptable framing (same class as
  areas-permits' cut palm tree). Hunt history: weak primary owXuIuCCnaw shows
  2–3 men STANDING/TALKING next to a closed SPAN panel in a single-family
  new-build garage — not working on it, not an apartment building; round-2
  research recommended illustration fallback.

## Verification

- `npm run build` exit 0 (34 pages).
- Page verifiers exit 0, FAILURES: none (about, cast-iron-pipe,
  flood-cleanup, vacant-home, privacy-policy).
- Probe `qa/images/probe-illustration-round2.py` (dist/ on :8942):
  FAILURES: none — overflow 0 at 1440/390/320 on all 5 pages; all 5 figures
  load at installed natural sizes (1200×650 ×4, 1280×720 ×1); display
  1130×612 @1440 (480/260 slots) and 1130×636 @1440 (privacy-policy), exact
  ratios, no distortion. Probe server killed by verified PID 10924 (PID file
  matched `ss` — no stale-PID repeat of batches 7–9).
- Screenshots viewed: 5 desktop full-page + 5 mobile-390
  (`qa/shots/illustration-round2/`), plus per-figure element shots at 1440
  and 390 — all 5 illustrations sit cleanly in place, subjects whole and
  legible at mobile size.

## Remaining

- 7 slots still need different videos/illustrations: burst-pipe-hero,
  bonita-springs-river, privacy-policy-choices, sewage-cleanup-containment,
  water-removal-equipment, water-removal-surge, condo-leak-hero (its real
  photo stays unless the owner orders an illustration). 10 held need no
  re-capture (installed photo is the good view). Contact-areas stays
  excluded.
- Ledger tally after this round: 100 rows = 82 done (73 full-res photos + 9
  illustrations: 3 pilot + areas-permits + 5 round 2) + 18 held (1 excluded
  contact-areas + 10 no-recapture + 7 needing different videos /
  illustrations). Fallback count is now 0 — every fallback slot has been
  attempted or illustrated.
