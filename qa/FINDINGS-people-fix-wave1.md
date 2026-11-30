# FINDINGS — People-photos fix, WAVE 1 (audit (a)+(b) + About pair)

Wave 1 complete 2026-11-30 ~13:26 PKT. All 41 wave-1 slots replaced with
no-people images, exact pixel dimensions verified, reuse net clean,
build + affected page verifiers PASS, committed locally (NOT pushed).
Audit: `qa/FINDINGS-people-photos-audit.md` (57 of 104 installed images
showed a person). Wave 1 = all 18 (a) full-person + all 22 (b) behind/side
+ about-guides (c), which came with the freed About pair. The other 16
(c) partial-person slots are WAVE 2 (parent go-ahead pending).

Method per slot: real photo = same video, nearest no-people frame
(yt-dlp android client, format 18, 640x360) -> different video of the same
scene -> no-people flat-3D illustration (1920x1280 source, centre-crop +
LANCZOS resize to the exact installed dims, JPG q85). Illustrations are the
owner-ordered fallback where no good real frame exists. Every replacement:
viewed at 100% by the batch coordinator AND spot-checked at 100% by the
wave coordinator (all 9 batch-1 heroes, both real reentry frames, the
containment fallback, and every close-aHash illustration); reuse net
(md5 + 8x8 aHash vs the 99 PHP images, fresh disk reads) + md5 vs every
other installed file; EXIF ImageDescription only, no GPS, no XMP.
Heroes display at ~500px, so 640x360 real frames are good there (source >=
display); large body slots went to illustrations (a 360p upscale would be
soft). Alt text still names the old person on 38 of the 41 pages (wave-1
rule: files only); the 2 About alts were applied in about.astro because
that file was freed by the design round. All 38 pending rewrites are in
`qa/people-fix-alt-queue.md` for wave 2.

Commits (author Noorullahmian <noorullahchhachher3@gmail.com>, local only):
- 39d1343 proof: how-it-works-hero
- ac8b40a batch 2: 8 illustrations
- b61d320 About: about-work + about-guides (alts applied in about.astro)
- cea9698 batch 3: 6 (4 illustrations + 1 real frame + 1 re-do illustration)
- 60eb82b batch 4: 8 illustrations
- 757ef77 batch 5: 7 illustrations
- 2cc6684 batch 1: 9 heroes (4 real frames + 5 illustration fallbacks)

## All 41 replacements

| file | cat | dims | source | reuse (0 exact md5; nearest aHash) |
|---|---|---|---|---|
| how-it-works-hero.jpg | (a) | 1035x776 | GUecuymrTVM @ 170s, yt-dlp android format 18 (640x360); crop (80,0,560,360) -> resize 1035x776 | 11 |
| burst-pipe-hero.jpg | (b) | 960x720 | ILLUSTRATION, generated 1920x1280, centre-cropped to 4:3, LANCZOS resized | 13 |
| vacant-home-rooms.jpg | (a) | 1120x640 | ILLUSTRATION, generated 1920x1280, centre-cropped to 7:4, LANCZOS resized | 15 |
| areas-areas.jpg | (a) | 1470x827 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1470:827, LANCZOS resized | 17 |
| burst-pipe-drying.jpg | (a) | 1156x650 | ILLUSTRATION, generated 1920x1280, centre-cropped to 578:325, LANCZOS resized | 19 |
| ceiling-leak-sagging.jpg | (a) | 1251x828 | ILLUSTRATION, generated 1920x1280, centre-cropped to 417:276, LANCZOS resized | 20 |
| contact-ready.jpg | (a) | 1351x760 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1351:760, LANCZOS resized | 11 |
| disclaimer-questions.jpg | (a) | 1351x760 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1351:760, LANCZOS resized | 20 |
| disclaimer-safety.jpg | (a) | 1351x760 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1351:760, LANCZOS resized | 13 (re-do) |
| about-work.jpg | (b) | 1200x650 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1200:650, LANCZOS resized | 14 |
| about-guides.jpg | (c) | 1458x820 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1458:820, LANCZOS resized | 12 |
| estero-pays.jpg | (a) | 1351x760 | Flat-3D illustration generated 2026-11-30, qa/images/illustrations/media-generation-estero-pays-illustratio... | 19 |
| estero-season.jpg | (a) | 1351x760 | Flat-3D illustration generated 2026-11-30, qa/images/illustrations/media-generation-estero-season-illustrat... | 23 |
| floors-drying.jpg | (a) | 1351x760 | Flat-3D illustration generated 2026-11-30, qa/images/illustrations/media-generation-floors-drying-illustrat... | 11 |
| terms-use.jpg | (a) | 1476x830 | Flat-3D illustration generated 2026-11-30, qa/images/illustrations/media-generation-terms-use-illustration-... | 10* |
| flood-cleanup-reentry.jpg | (a) | 495x278 | ILLUSTRATION, generated 1920x1280, centre-cropped to 495:278, LANCZOS resized | >10 (re-do) |
| fort-myers-beach-reentry.jpg | (a) | 640x360 | YouTube COvfTSpnWrU @6s (ledger ~60s), yt-dlp android client format 18, 640x360, direct save JPG q85; mp4 d... | 15 |
| bonita-springs-river.jpg | (b) | 1200x866 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1200:866, LANCZOS resized | 5*/8* |
| bonita-springs-services.jpg | (b) | 917x470 | ILLUSTRATION, generated 1920x1280, centre-cropped to 917:470, LANCZOS resized | 13 |
| cast-iron-pipe-cleanup.jpg | (b) | 1200x650 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1200:650, LANCZOS resized | 13 |
| commercial-arrival.jpg | (b) | 1453x820 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1453:820, LANCZOS resized | 11 |
| cost-questions.jpg | (b) | 1351x760 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1351:760, LANCZOS resized | 10* |
| flood-cleanup-drying.jpg | (b) | 1200x650 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1200:650, LANCZOS resized | 15 |
| fort-myers-beach-enclosures.jpg | (b) | 950x534 | ILLUSTRATION, generated 1920x1280, centre-cropped to 950:534, LANCZOS resized | 19 |
| north-fort-myers-river.jpg | (b) | 1180x671 | ILLUSTRATION, generated 1920x1280, centre-cropped to 1180:671, LANCZOS resized | 10* |
| privacy-policy-choices.jpg | (b) | 1200x866 | Flat-3D illustration generated 2026-11-30 (media.generate_image, 1920x1280); source qa/images/illustrations... | 14 |
| privacy-policy-sharing.jpg | (b) | 1280x720 | Flat-3D illustration generated 2026-11-30 (media.generate_image, 1920x1280); source qa/images/illustrations... | 21 |
| sewage-cleanup-safety.jpg | (b) | 1200x486 | Flat-3D illustration generated 2026-11-30 (media.generate_image, 1920x1280); source qa/images/illustrations... | 15 |
| vacant-home-drying.jpg | (b) | 1200x650 | Flat-3D illustration generated 2026-11-30 (media.generate_image, 1920x1280); source qa/images/illustrations... | 10* |
| water-removal-equipment.jpg | (b) | 1280x720 | Flat-3D illustration generated 2026-11-30 (media.generate_image, 1920x1280); source qa/images/illustrations... | 8* |
| water-removal-surge.jpg | (b) | 1280x720 | Flat-3D illustration generated 2026-11-30 (media.generate_image, 1920x1280); source qa/images/illustrations... | 24 |
| sewage-cleanup-containment.jpg | (b) | 640x360 | ILLUSTRATION FALLBACK: no no-people frame of the sheeting scene exists in BA4J1O0wsA8 (full 0-59s scrub at ... | 13 |
| contact-hero.jpg | (a) | 850x638 | illustration-fallback, media.generate_image flat-3D 1920x1280; centre-crop (107,0,1813,1280) -> resize 850x638 | 14 |
| lehigh-acres-hero.jpg | (a) | 880x660 | illustration-fallback, media.generate_image flat-3D 1920x1280; centre-crop (107,0,1813,1280) -> resize 880x660 | 13 |
| north-fort-myers-hero.jpg | (a) | 1035x776 | illustration-fallback, media.generate_image flat-3D 1920x1280; centre-crop (107,0,1813,1280) -> resize 1035... | 10* |
| vacant-home-hero.jpg | (a) | 856x642 | illustration-fallback, media.generate_image flat-3D 1920x1280; centre-crop (107,0,1813,1280) -> resize 856x642 | 11 |
| disclaimer-hero.jpg | (b) | 940x705 | COvfTSpnWrU @ 126s, yt-dlp android f18; crop (80,0,560,360) -> resize 940x705 | 18 |
| fort-myers-beach-hero.jpg | (b) | 1000x750 | COvfTSpnWrU @ 232s, yt-dlp android f18; crop (80,0,560,360) -> resize 1000x750 | 17 |
| privacy-policy-hero.jpg | (b) | 1027x770 | COvfTSpnWrU @ 22s, yt-dlp android f18; crop (80,0,560,360) -> resize 1027x770 | 20 |
| sewage-cleanup-hero.jpg | (b) | 1027x770 | BA4J1O0wsA8 @ 2s, yt-dlp android f18; crop (80,0,560,360) -> resize 1027x770 | 18 |
| water-removal-hero.jpg | (b) | 907x680 | illustration-fallback, media.generate_image flat-3D 1920x1280; centre-crop (107,0,1813,1280) -> resize 907x680 | 27 |

Old alt -> new alt per slot (wave-2 queue; About pair already applied):

- **how-it-works-hero.jpg**: "A technician crouching at a hallway wall with a blue dehumidifier at the right" -> "A blue dehumidifier in a hallway with a moisture meter on the floor"
- **burst-pipe-hero.jpg**: "A person bent over under a bathroom sink cabinet with water spraying out" -> "Open bathroom sink cabinet with a cracked pipe spraying water and a wrench inside"
- **vacant-home-rooms.jpg**: "Room-by-room return check of a vacant Fort Myers home after time away" -> "Flat illustration of a vacant home cutaway showing the kitchen, bedroom and bathroom for a room by room return check"
- **areas-areas.jpg**: "A woman standing on a flooded porch with floodwater and damaged palms behind her in Lee County, Florida" -> "Illustration of a flooded porch with floodwater and damaged palm trees behind it in Lee County, Florida"
- **burst-pipe-drying.jpg**: "A man laying out clear floor drying mats in a kitchen with blue air movers" -> "Clear floor drying mats laid out in a kitchen with blue air movers and a dehumidifier"
- **ceiling-leak-sagging.jpg**: "A ceiling panel sagging down with a large brown water stain" -> "Ceiling panel sagging down with a large brown water stain and a bucket below catching drips"
- **contact-ready.jpg**: "An empty apartment being dried with a technician, dehumidifiers and air movers" -> "Empty apartment being dried with dehumidifiers and blue air movers by large windows"
- **disclaimer-questions.jpg**: "A man on the phone at a desk and a woman on the phone with a tablet" -> "Office desk with a phone and a tablet beside a notebook and pen"
- **disclaimer-safety.jpg**: "A technician in a white protective suit, a respirator and yellow gloves working on a wall in a basement" -> "Basement wall cut open to the studs with mold staining, a respirator and yellow gloves hanging on hooks and a work light and bucket nearby"
- **about-work.jpg** [APPLIED in about.astro]: "Two workers in a basement room with an orange wet vacuum and a green dehumidifier and flood cut baseboards" -> "A basement room with an orange wet vacuum and a green dehumidifier and flood cut baseboards"
- **about-guides.jpg** [APPLIED in about.astro]: "A technician holding a phone showing a photo of a moisture meter reading" -> "A digital moisture meter showing a reading against a damp wall with a blue air mover nearby"
- **estero-pays.jpg**: "An opened wall with a blue riser pipe and a technician standing beside it" -> "An opened wall with a blue riser pipe and pink insulation between wooden studs"
- **estero-season.jpg**: "A man pressing a moisture meter to a stained ceiling in a home" -> "A stained ceiling with a blue moisture meter pressed against the stain"
- **floors-drying.jpg**: "A man kneeling beside a yellow air mover on a hardwood floor with a blue dehumidifier behind him" -> "A yellow air mover on a hardwood floor with a blue dehumidifier behind it"
- **terms-use.jpg**: "A man standing in a doorway holding a tool with a blue pump at his feet and water on the floor" -> "A doorway with a blue pump and water on the floor beside an open crawlspace"
- **flood-cleanup-reentry.jpg**: "A man in a blue protective suit and a full face respirator entering a home" -> "An open doorway into a home interior with a floor mat at the threshold"
- **fort-myers-beach-reentry.jpg**: "A man in a white shirt, a respirator and red ear protection with storm debris and a damaged home behind him" -> "Storm debris piled in a yard with damaged homes behind it"
- **bonita-springs-river.jpg**: "A woman in waders photographing a flooded street with blue dumpsters floating" -> "Illustration of a flooded residential street with two blue dumpsters floating in brown floodwater"
- **bonita-springs-services.jpg**: "A living room being dried with a worker and a blue air mover, furniture in plastic sheeting" -> "Illustration of a living room being dried with a blue air mover and furniture covered in plastic sheeting"
- **cast-iron-pipe-cleanup.jpg**: "A technician carrying flood cut drywall past exposed studs with a dehumidifier and a wet vacuum" -> "Illustration of a flood cut room with exposed studs, stacked drywall, a dehumidifier and a wet vacuum"
- **commercial-arrival.jpg**: "A crew member cutting drywall in an office hallway with plastic containment and a grey air mover in the foreground" -> "Illustration of an office hallway with plastic containment, stacked cut drywall and a grey air mover"
- **cost-questions.jpg**: "A man adjusting a yellow air mover on a hardwood floor with a blue dehumidifier behind him" -> "Illustration of a hardwood floor with a yellow air mover and a blue dehumidifier"
- **flood-cleanup-drying.jpg**: "Two workers in a flood cut room with a hose, a wet vacuum and a dehumidifier" -> "Illustration of a flood cut room with a coiled hose, a wet vacuum and a dehumidifier"
- **fort-myers-beach-enclosures.jpg**: "A man sweeping the concrete slab floor of the ground level enclosure under an elevated home with stilt columns" -> "Illustration of the ground level enclosure under an elevated beach home with stilt columns and a concrete slab floor"
- **north-fort-myers-river.jpg**: "A man wading knee deep in floodwater on a street between mobile homes in North Fort Myers" -> "Illustration of a flooded street between mobile homes in North Fort Myers"
- **privacy-policy-choices.jpg**: "A couple in waders standing in floodwater surveying their flooded home" -> "A flooded home surrounded by floodwater with sandbags at the front door and water inside the ground floor rooms"
- **privacy-policy-sharing.jpg**: "Two technicians working together at an electrical panel in an apartment building" -> "An open electrical panel in an apartment building utility room with a toolbox and tools on a workbench beside it"
- **sewage-cleanup-safety.jpg**: "A technician in a white protective suit and respirator behind yellow caution tape in a room with mold stained walls" -> "A room with mold stained walls and yellow caution tape across the doorway with cleaning supplies and a dehumidifier"
- **vacant-home-drying.jpg**: "A flood cut room with exposed studs, a worker crouching and a wet vacuum and a dehumidifier" -> "A flood cut room with exposed wall studs, a wet vacuum, a dehumidifier and an air mover fan"
- **water-removal-equipment.jpg**: "A portable carpet extractor working on a flooded red carpet in a hallway" -> "A portable carpet extractor working on a flooded red carpet in a hallway"
- **water-removal-surge.jpg**: "Two people wading knee deep in brown floodwater on a flooded street" -> "A flooded street with brown floodwater covering the road and submerged cars"
- **sewage-cleanup-containment.jpg**: "A technician in a protective suit taping clear plastic sheeting over a doorway" -> "Clear plastic sheeting taped over a doorway in a water damaged room with a dehumidifier and a bucket beside it"
- **contact-hero.jpg**: "A SERVPRO wrapped truck with a technician walking beside it" -> "A green and white wrapped restoration truck parked in a driveway in front of a Florida home"
- **lehigh-acres-hero.jpg**: "A blue well pressure tank against a block wall with a presenter gesturing" -> "A blue well pressure tank with copper pipes against a concrete block wall"
- **north-fort-myers-hero.jpg**: "A man kneeling beside an opened rotten floor section in a manufactured home" -> "An opened rotten floor section with exposed joists and insulation in a manufactured home"
- **vacant-home-hero.jpg**: "A man standing in a muddy living room with a futon and debris on the floor after a flood" -> "A muddy living room with a blue futon and debris on the floor after a flood"
- **disclaimer-hero.jpg**: "A gutted room with exposed ceiling joists and piles of insulation after a flood" -> "A gutted room with exposed ceiling joists and piles of pink insulation after a flood"
- **fort-myers-beach-hero.jpg**: "An elevated white home with a white exterior staircase, a worker in the yard beside the stairs and a ground level enclosure below" -> "An elevated white home with a ground level enclosure below, seen from the driveway"
- **privacy-policy-hero.jpg**: "A worker in a white protective suit removing a bathroom vanity in a flooded home" -> "A flooded bathroom with a bathtub and toilet surrounded by debris and damaged walls"
- **sewage-cleanup-hero.jpg**: "Two technicians in white protective suits and respirators removing sewage water from a flooded basement" -> "A flooded basement with standing sewage water, storage shelves and a floor drain"
- **water-removal-hero.jpg**: "A flooded commercial space with a red wall, debris and standing water" -> "A flooded commercial space with a red wall, debris, standing water and a wet vacuum"

## Coordinator re-dos (2)

1. **disclaimer-safety.jpg** (batch 2): the staged illustration showed the
   white protective suit hanging EMPTY on a hook — no person, but a
   person-shaped silhouette. Under the absolute rule it was regenerated
   with no suit at all (respirator + gloves on hooks, work light, bucket).
   Manifest new_alt updated to drop the suit mention.
2. **flood-cleanup-reentry.jpg** (batch 3): the staged real frame
   (U6lEVpn-SzQ @5s, portrait band crop, 1.375x upscale) was dark and soft
   even at 495x278 — the child flagged it as the weakest in the batch, and
   the video was already fully scrubbed, so no better real frame exists.
   Re-done as a sharp illustration of the same scene (open doorway, floor
   mat whole at the threshold, water-damaged hallway beyond). Same new alt.

## Close aHash flags — all adjudicated NOT reuse by viewed pixels

Every flagged pair is a generated illustration vs a real corpus photo of a
different scene (coarse 8x8 hash coincidence: bright-top / dark-bottom
layout). Visual comparison decides per project rule; 16x16 aHash checked
where the child recorded it (terms-use 75/256, north-fort-myers-hero
61/256 — same photo would be 0-2/256).

- terms-use 10 vs hero-sewage-cleanup.jpg (real photo, suited worker vacuuming sewage in a bathroom) — staged file is a flat-3D doorway illustration.
- bonita-springs-river 5/8 vs hero-commercial.jpg (real photo, office interior with a man) and area-lehigh-acres.jpg (real photo, dry street) — staged file is a flooded-street illustration with two blue dumpsters.
- cost-questions 10 vs help-sewage-cleanup.jpg (real photo, person in a white hazmat suit) — staged file is a hardwood-floor + air-mover illustration.
- north-fort-myers-river 10 vs hero-flood-cleanup.jpg (real photo, man mopping a living room) — staged file is a flooded-street-between-mobile-homes illustration.
- vacant-home-drying 10 vs hero-how-it-works.jpg (real photo, man crouching by sliding doors) — staged file is a flood-cut-room illustration.
- water-removal-equipment 8 vs kinds-sewage-backup.jpg (real photo, sewage-flooded bathroom) — staged file is a carpet-extractor-on-red-carpet illustration.
- north-fort-myers-hero 10 vs hero-cost.jpg (real photo, technician at a wall with a moisture meter) — staged file is a rotten-floor illustration.

## Judgement calls accepted (batch 1 heroes)

- **fort-myers-beach-hero**: the 160s staircase shot always has the worker
  centre-frame; the chosen 232s frame is the same elevated white home from
  the driveway, staircase not visible from that angle — new alt drops the
  staircase honestly. Real frame of the actual home beats an illustration.
- **vacant-home-hero**: clean real frames exist (109-114s) but of the
  BEDROOM, not the living room with the futon — using them would change
  the scene, so illustration of the living room was used.
- **lehigh-acres-hero**: clean real close-ups exist (tank top @60s, pipes
  @157s) but show neither the tank-against-wall scene nor are
  watermark-free (burned-in Handyman watermark) — illustration used.
- **sewage-cleanup-containment** (batch 5): all 60 frames of BA4J1O0wsA8
  scrubbed at 1fps; the sheeting scene (t=25-33) shows the technician in
  every frame; t=50-59 is a PuroClean logo/phone end card — illustration
  fallback of the sheeting scene used.
- **contact-hero**: ANsiGdDGyT8 has no truck-only moment (27s ghosted
  dissolve; 28-32s technician; 66-75s SERVPRO logo/phone end card) —
  illustration of a green/white wrapped truck used (no text, no logo).
- **water-removal-hero**: people in every red-wall frame and a burned-in
  SERVPRO logo in every frame that no 4:3 crop can exclude — illustration used.

## Verification

- `npm run build`: 34 pages, Complete (re-run after each batch install).
- Page verifiers, all FAILURES: none — how-it-works, burst-pipe,
  vacant-home, areas, ceiling-leak, contact, disclaimer, about, estero,
  floors, terms, flood-cleanup, fort-myers-beach, bonita-springs,
  cast-iron-pipe, commercial, cost, north-fort-myers, privacy-policy,
  sewage-cleanup, water-removal, lehigh-acres (23 distinct pages; several
  re-run across batches).
- No .astro file touched in wave 1 except about.astro (2 alt lines only).
  No global.css, no Layout.astro. No body copy touched.

## Still open — WAVE 2 (parent go-ahead pending)

16 (c) partial-person slots (hand/arm/leg/foot at a frame edge):
ac-leak-hero, appliance-leak-drying, drying-moisture,
first-hour-checklist-hero, first-hour-checklist-shutoff,
how-it-works-readings, insurance-adjuster, insurance-hero,
lehigh-acres-well, crew-work (homepage), cape-coral-hero, commercial-hero,
flood-cleanup-hero, floors-types, how-it-works-steps,
north-fort-myers-floor. Most are re-croppable at the frame edge (subject
to the slot ratio + exact-dimensions rule); the hand-on-meter/valve shots
(insurance-hero, insurance-adjuster, drying-moisture,
how-it-works-readings, lehigh-acres-well, first-hour-checklist-hero/shutoff,
appliance-leak-drying, crew-work) need a no-people frame (meter/valve
alone) from the same video or a new frame. Plus the 38 pending alt
rewrites in `qa/people-fix-alt-queue.md` (applied per page once the links
coordinator finishes, then verifiers + commit).

No slot was left empty at any point: every replacement was installed
before the old file was overwritten (same filename, new pixels).
Nothing pushed — live push waits on the owner's word + token.
