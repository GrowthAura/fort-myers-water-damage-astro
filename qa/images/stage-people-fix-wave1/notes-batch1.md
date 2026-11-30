# People-fix wave 1, batch 1 — notes (9 hero slots)

Staged 2026-11-30 by the batch coordinator. All 9 slots staged (4 real video
frames, 5 flat-3D illustration fallbacks). Nothing installed: the parent installs
centrally from manifest-batch1.json. No .astro, CSS, Layout or ledger file was
touched. All source mp4s were deleted after frame extraction; dl/ holds only
the parent's GUecuymrTVM.mp4. Contact sheets + frame dirs kept in this stage
dir as evidence (frames-<VIDEO> / sheet-<VIDEO>-*.jpg).

Reuse net: `python3 qa/images/reuse_check.py` (md5 + 8x8 aHash vs the 99 PHP
images, fresh disk reads) on every staged file, plus an md5 check against every
installed public/images/*.jpg. All 9: 0 exact md5, 0 md5 dups vs installed.
One aHash flag adjudicated below (north-fort-myers, dist 10).

## 1. contact-hero.jpg — 850x638 — ILLUSTRATION FALLBACK
- Source: ANsiGdDGyT8 (76s video), scrubbed 0-75s (whole video), 1fps.
- Why no real frame: the truck appears only at 27s (ghosted dissolve over the
  muddy interior, unusable), 28-29s (technician walking beside it) and 30-32s
  (man with a tablet in front of the truck, truck behind). No truck-only moment
  exists before 28s or anywhere else in the video. End cards 66-75s are a
  SERVPRO logo + phone (941) 575-5910, unusable.
- Illustration: green/white wrapped pickup in a driveway, Florida home, palm.
  Viewed at 100%: no person, no text, no logo. 1920x1280 generation,
  centre-crop (107,0,1813,1280) -> LANCZOS 850x638, JPG q85.
- Reuse: md5 b198aa759da194cfc8f4dfd670178937, nearest aHash 14. PASS.
- New alt: "A green and white wrapped restoration truck parked in a driveway in front of a Florida home"

## 2. lehigh-acres-hero.jpg — 880x660 — ILLUSTRATION FALLBACK
- Source: 9fTzXVIQDBY (209s), scrubbed 0-159s (+-90s), 1fps.
- Why no real frame: the presenter is in every wide shot of the blue tank
  against the block wall (9-58s, 63-116s, 131-153s). The only no-person tank
  frames are extreme close-ups: s0060-62 (tank top + tool) and s0157 (pipes),
  neither shows the tank against the wall, and both carry the burned-in
  "THE FAMILY Handyman" channel watermark. s0121 (tank top + wall + switch)
  has a hand entering bottom-right. No wide no-person tank shot exists.
- Illustration: blue pressure tank + copper pipes + gauge against a beige
  block wall. Viewed at 100%: no person, no text. Centre-crop -> 880x660.
- Reuse: md5 b89261f79232e2c6b6227bea0b66049c, nearest aHash 13. PASS.
- New alt: "A blue well pressure tank with copper pipes against a concrete block wall"

## 3. north-fort-myers-hero.jpg — 1035x776 — ILLUSTRATION FALLBACK
- Source: iCNdHRoCags (637s), scrubbed 0-99s (+-90s), 1fps.
- Why no real frame: the man (or his hands/arms/knees) is in EVERY frame
  0-98s. s0056-57 show the floor with his arm/leg at the frame edge. Frames
  34-39 also carry a burned-in "Subscribe" overlay.
- Illustration: opened rotten floor, exposed joists, yellow insulation, drill,
  curtained window. Viewed at 100%: no person, no text. Centre-crop -> 1035x776.
- Reuse: md5 552c6775d2a5be8be151730c21d7723f. Nearest aHash8 = 10 vs PHP
  corpus hero-cost.jpg / hero-cost-960w.jpg (flagged CLOSE, rule wants >10).
  ADJUDICATED NOT A REUSE by viewed pixels: hero-cost.jpg is a PHOTO of a
  technician kneeling at a water-damaged wall with a moisture meter, a totally
  different scene, subject and medium from this rotten-floor illustration.
  16x16 aHash distance 61/256, md5s differ. The 8x8 hit is a coarse-hash
  artifact (both images are bright-walled on top, darker below). Visual
  comparison decides per project rule.
- New alt: "An opened rotten floor section with exposed joists and insulation in a manufactured home"

## 4. vacant-home-hero.jpg — 856x642 — ILLUSTRATION FALLBACK
- Source: DZI6TnF-fK4 (264s), scrubbed 0-134s (+-90s), 1fps.
- Why no real frame: the man is in the muddy living room with the futon in
  every frame 42-71s (and the captions "REMOVE WET OR DAMP BELONGINGS" /
  "CARPETS LAMINATES VINYL" are burned in at 43-71s). Clean no-person frames
  DO exist at s0109-114, but they show a DIFFERENT room (bedroom with a
  stripped insulation wall and mattress), not the required living room with
  the futon. Using them would change the scene, so illustration fallback.
- Illustration: muddy living room, blue futon with mud, debris, bookshelves,
  rain outside the window. Viewed at 100%: no person, no text. Centre-crop -> 856x642.
- Reuse: md5 4f7797d5ccf9d1e767d1a6a83bc469c5, nearest aHash 11. PASS.
- New alt: "A muddy living room with a blue futon and debris on the floor after a flood"

## 5. disclaimer-hero.jpg — 940x705 — REAL FRAME
- Source: COvfTSpnWrU @ 126s, yt-dlp android f18; crop (80,0,560,360) ->
  LANCZOS 940x705, JPG q85.
- Frame: gutted room, exposed ceiling joists, pink insulation piles stacked
  left, couch + coffee table, debris. Viewed at 100%: NO person (the man bent
  over in s0125 is gone by 126s), no text, no watermark. s0127 is the same
  shot; 126s chosen as closest to the 125s ledger timestamp.
- Reuse: md5 20b59f6f98ad117ee148e824aa5296c6, nearest aHash 18. PASS.
- New alt: "A gutted room with exposed ceiling joists and piles of pink insulation after a flood"

## 6. fort-myers-beach-hero.jpg — 1000x750 — REAL FRAME
- Source: COvfTSpnWrU @ 232s, yt-dlp android f18; crop (80,0,560,360) ->
  LANCZOS 1000x750, JPG q85.
- Frame: the same elevated white home from the driveway, ground-level
  enclosure open below, palm trees. Viewed at 100%: NO person, no text, no
  watermark.
- JUDGEMENT CALL (for the parent): the exact ledger shot at 160-161s (white
  exterior staircase, worker in the yard) always has the worker in it, and no
  4:3 crop can exclude him (he stands centre-frame between house and stairs).
  The 232s frame is the same home from the front, but the staircase is NOT
  visible from this angle, so the new alt drops the staircase. The only other
  no-person options were s0163 (a different, pale-yellow elevated home) and
  s0170-174 (the empty ground-floor enclosure interior). Real frame of the
  actual home was judged better than an illustration.
- Reuse: md5 6d2402d23c168d19704864db8cc0bed2, nearest aHash 17. PASS.
- New alt: "An elevated white home with a ground level enclosure below, seen from the driveway"

## 7. privacy-policy-hero.jpg — 1027x770 — REAL FRAME
- Source: COvfTSpnWrU @ 22s, yt-dlp android f18; crop (80,0,560,360) ->
  LANCZOS 1027x770, JPG q85.
- Frame: the flooded bathroom moments after the vanity was carried out
  (20-21s show the worker carrying it): bathtub, toilet with tank askew,
  debris, damaged walls. Viewed at 100%: NO person, no text, no watermark.
  Same bathroom, same scene as the ledger shot, vanity already removed.
- Reuse: md5 31dc33bf905f07699da2db94243e1b34, nearest aHash 20. PASS.
- New alt: "A flooded bathroom with a bathtub and toilet surrounded by debris and damaged walls"

## 8. sewage-cleanup-hero.jpg — 1027x770 — REAL FRAME
- Source: BA4J1O0wsA8 @ 2s, yt-dlp android f18; crop (80,0,560,360) ->
  LANCZOS 1027x770, JPG q85.
- Frame: the flooded basement wide shot (standing sewage water, floor drain,
  storage shelves, stained walls) before the technicians enter. The
  technicians are in every basement frame 25-41s; the 50-59s end card is a
  PuroClean logo + phone, unusable. Viewed at 100%: NO person, no text.
- Note: dl/BA4J1O0wsA8.mp4 was already present at batch start and had
  vanished by the time slot 8 ran (I never deleted it); re-downloaded via
  yt-dlp, same video, then deleted after extraction.
- Reuse: md5 b27471330caad11929653d2f360ac562, nearest aHash 18. PASS.
- New alt: "A flooded basement with standing sewage water, storage shelves and a floor drain"

## 9. water-removal-hero.jpg — 907x680 — ILLUSTRATION FALLBACK
- Source: Ti0BuZ354is (70s), scrubbed 0-69s (whole video), 1fps.
- Why no real frame: people hold hoses in every red-wall frame 19-48s, and
  EVERY frame carries the burned-in SERVPRO overlay logo (bottom centre) plus
  text overlays ("GOT WATER DAMAGE?" 1-7s, "OFFICE FLOODED?" 9-13s,
  "AIR MOVERS PLACED" 51-52s, "WATER REMOVED" 55-58s, "COMPLETELY DRY!"
  60-62s, green SERVPRO end card + phone 63-69s). The logo cannot be cropped
  out of any 4:3 crop (it sits at x~380-470 of the 640-wide frame; every
  480-wide window includes it).
- Illustration: flooded commercial space, red wall, standing water, fallen
  ceiling tiles, hose + wet vacuum. Viewed at 100%: no person, no text.
  Centre-crop -> 907x680.
- Reuse: md5 e6fce8d39d3c5d1ab762899c9380e8c4, nearest aHash 27. PASS.
- New alt: "A flooded commercial space with a red wall, debris, standing water and a wet vacuum"

## Still-open slots
None. All 9 staged. Open judgement calls for the parent (not blockers):
- Slot 6: staircase not visible in the chosen real frame (see slot 6 note).
- Slot 3: aHash8 10 vs PHP hero-cost.jpg, adjudicated not-a-reuse (see slot 3 note).
- Slot 4: clean real frames exist but of the bedroom, not the living room
  (s0109-114); illustration used instead. Parent may overrule.
- Slot 2: clean real close-ups exist (s0060 tank top, s0157 pipes) but they
  show neither the tank against the wall nor are they watermark-free.
