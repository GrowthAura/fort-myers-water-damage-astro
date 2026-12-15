# PASS3 MANIFEST — Fort Myers Astro (2026-12-15)

Hunt + stage only. No install, no src/public writes, no commit by this pass.
5 slots staged under `pass3/<slot>/` (original + `crop-preview.jpg` =
exact install-ratio crop, viewed full-size). All crops >= target, no
upscale. No people/hands/legs/reflections in any install crop (see
per-slot notes for full-frame exclusions). Different photo per slot;
none duplicates installed `drying.jpg`/`drying-hero.jpg` scene
(blue air movers on wood floor, opened walls).

Coordinator rejects honoured, not re-staged: Dublin Street Infrogmation
(insurance), Murphy Ballroom dark basement (flood), Pexels 6368808
clean caution-tape room (sewage), crawlspace hose (equipment).

## Reuse nets (2026-12-15, fresh disk reads)

- md5 vs 107 files in `fort-myers-astro/public/images`: no collisions
  (originals and crop previews).
- aHash16 vs public/images, nearest distance: insurance 64, flood 73,
  sewage crop 57, equipment 48, home-drying crop 76 — all in the
  different-photo band (same photo = 0-2).
- Cross-site filename/title grep (`rg`, *.md/*.txt/*.html across
  ~/workspace, excl. agents/backups/proactivity/self_improvement and
  this pass3 dir): `NavarreFloodedroom2`, `Editor_B_Downstairs`,
  `Hollygrove_New_Orleans`, `Hubice_u_zem`, `Odicaf`, `Clendenin`
  = 0 hits. `160701-A-XX000` = 1 hit, Rocky Mount IMAGE-LOG recording
  it as NOT installed there ("stays empty") — not a live use.
- First picks killed by these nets (evidence, not staged):
  - `Moldy Livingroom Eastern New Orleans after Katrina.jpg`
    (King Prince) — Lake Oswego mold hero, live.
  - `New Orleans Living Room After Katrina.jpg` (King Prince) —
    San Bruno condo card.
  - `Carpet Cleaning Machine Rug Doctor.jpg` (Ingolfson, PD) —
    High Desert `carpet-water-extraction-machine.webp`.
  - `XPOWER air mover blower fan in use.jpg` — state site + Tulsa +
    San Bruno/Delaware. `XPower air mover sits in the corner.jpg` —
    state site + Rocky Mount card.
  - `WestendToxicHallway.jpg` + `Gutted Kitchen Neron...jpg` — Tulsa.
  - `NavarreUtilityroomMold.jpg` — same room/moment as the insurance
    pick below (portrait framing of the identical scene); dropped to
    avoid a same-site duplicate scene.

---

## 1. insurance-hero — target 933x700 — STAGED
- Staged: `insurance-hero/wikimedia-navarre-flooded-room-mold-infrogmation.jpg`
  2592x1944, 3,991,534 bytes, md5 4e9a5be0a34299786e55346dc250192e
- Source: Wikimedia Commons `File:NavarreFloodedroom2.jpg`
  https://commons.wikimedia.org/wiki/File:NavarreFloodedroom2.jpg
- Author/license: Infrogmation of New Orleans, **CC BY 2.5**
  (attribution required). Interior of damaged home in formerly flooded
  Navarre neighborhood, New Orleans, after Hurricane Katrina
  (EXIF 2005-10-22).
- Crop: full frame (0,0,2592,1944), ratio 4:3 = target ratio.
  Installer downscales to 933x700.
- Pixels (viewed full-size): laundry/utility room — black mold patches
  on both walls at floodline height, hanging clothes, detergent shelf,
  toppled appliance foreground left, muddy washer, step ladder, laundry
  basket, bright blinded window right. No people/reflections.
- Alt: "Mold patches on the walls of a flood-damaged laundry room with
  a toppled appliance and hanging clothes"
- Flag: cluttered contents-heavy frame; mold is clearly visible but
  not the sole subject. US residential, Florida-plausible room type.

## 2. flood-cleanup-hero — target 909x682 — STAGED
- Staged: `flood-cleanup-hero/wikimedia-editor-b-downstairs-flooded-room-everson.jpg`
  2048x1536, 1,411,450 bytes, md5 a8add38918d09bc5d94cc41b19e4b89c
- Source: Wikimedia Commons `File:Editor B Downstairs.jpg`
  https://commons.wikimedia.org/wiki/File:Editor_B_Downstairs.jpg
- Author/license: Bart Everson, **CC BY 2.0** (attribution required).
  Room in formerly flooded home, Mid-City New Orleans, 2005-09-25.
  (A different Everson file, Kitchen_after_Katrina, is on San Bruno;
  this file has 0 workspace hits.)
- Crop: full frame (0,0,2048,1536), ratio 4:3 = target ratio.
- Pixels: bright orange-walled living room, staircase left, overturned
  mold-speckled red chair and furniture, blue storage tub, debris and
  muddy floor, black front door center. No people. A child's crayon
  drawing of a girl is taped to the door — a drawing, not a person;
  flagging for coordinator's call.
- Alt: "Overturned furniture and debris across the floor of a bright
  flood-damaged living room with orange walls"
- Flag: NO standing water/hose/pump in frame — bright residential
  flood aftermath, not active flooding. No free-licensed bright
  standing-water home interior survived the reuse nets (the Commons
  USFWS flooded-interior is live on 3 sites; Pexels flooded interiors
  are abandoned/European or prior rejects).

## 3. sewage-cleanup-safety — target 1200x486 — STAGED
- Staged: `sewage-cleanup-safety/wikimedia-hollygrove-flooded-home-interior-apricot.jpg`
  2448x3264, 2,262,005 bytes, md5 a9101d77b67ec817698478a35f1e6ad1
- Source: Wikimedia Commons
  `File:Hollygrove New Orleans Post-Katrina Federal Flood Home Interior.jpg`
  https://commons.wikimedia.org/wiki/File:Hollygrove_New_Orleans_Post-Katrina_Federal_Flood_Home_Interior.jpg
- Author/license: Karen Apricot, **CC BY-SA 2.0** (attribution +
  share-alike on the image). Inside formerly flooded Hollygrove home.
  (Painters Street by same author is staged pass2a insurance-adjuster;
  this is a different photo/house.)
- Crop: (0,1500,2448,2491) = 2448x991, ratio 2.47 = target ratio.
- Pixels: sunlit contaminated room — debris-covered red floor,
  overturned chairs piled on a sofa right, peeling/mold-speckled walls
  and door frame, wreckage through the doorway. No people; faint
  indistinct shapes in the door glass at far left are not an
  identifiable person/reflection.
- Alt: "Debris and overturned chairs piled in a contaminated,
  flood-damaged room with peeling walls"
- Flag: no containment plastic/caution tape; contamination reads via
  debris + peeling mold-speckled walls. San Bruno rejected this file
  on visual grounds for a hero (no standing water) — reuse-clear.

## 4. water-removal-equipment — target 1280x720 — STAGED
- Staged: `water-removal-equipment/wikimedia-extractor-nozzle-carpet-odicaf.jpg`
  1328x747, 180,828 bytes, md5 8d85cfddf7f22b480c3aa07344c3251c
- Source: Wikimedia Commons `File:Hubice u země.jpg`
  https://commons.wikimedia.org/wiki/File:Hubice_u_zem%C4%9B.jpg
- Author/license: Petr Jileček alias Odicaf, **CC BY-SA 4.0**
  (attribution + share-alike on the image), 2016-12-02, Teplice.
  Description: upholstery-cleaning nozzle detail.
- Crop: (24,13,1304,733) = 1280x720 exactly.
- Pixels: close-up of a grey extractor/vacuum floor nozzle with yellow
  wheel detail resting on striped blue-grey carpet, shallow depth of
  field. Equipment alone, no people/hands, no text/branding, no
  foreign cues in frame.
- Alt: "Close-up of an extraction nozzle resting on striped carpet"
- Flags: (a) dims only just above target — installer uses crop as-is,
  no downscale headroom; (b) carpet reads dry, nozzle is an
  upholstery/carpet-cleaning head, not a wet-vac canister; (c) Czech
  origin but scene is generic. Rejected alternatives: sump-pump pit
  (NJ basement, Florida-implausible), truck-mount/Beale vans (branded,
  phone numbers), submersible pump in outdoor ditch, studio vacuum.

## 5. home-drying (homepage fifth image) — target ~1200x650 — STAGED
- Staged: `home-drying/wikimedia-fan-drying-flood-damaged-building-clendenin.jpg`
  1593x1195, 866,609 bytes, md5 a689c80eb098e880aa9bcb3ea5531d48
- Source: Wikimedia Commons `File:160701-A-XX000-023 (27947328352).jpg`
  https://commons.wikimedia.org/wiki/File:160701-A-XX000-023_(27947328352).jpg
- Author/license: Chief National Guard Bureau, **CC BY 2.0**
  (attribution required), 2016-07-02. Caption: "A fan dries the inside
  of a flood-damaged building in Clendenin, W.Va."
- Crop: (0,300,1220,961) = 1220x661, ratio 1.846 ≈ 1200x650.
  IMPORTANT: full frame has a person in camouflage with a backpack in
  the right-hand doorway (x>1220); this crop excludes them entirely
  (verified in crop preview). Installer must use this crop box, not
  the full frame.
- Pixels: large green wheeled drum fan drying a gutted room — exposed
  studs right, stained concrete walls, bright windows left, painted
  flower on wall, ductwork above. No people in crop. Scene is wholly
  different from installed drying.jpg/drying-hero.jpg (blue movers,
  wood floor).
- Alt: "A large green drying fan running in a gutted, flood-damaged
  room with exposed studs"
- Flag: single drum fan (not air-mover row/dehumidifier), basement-like
  concrete room rather than a Florida living space; honest drying
  scene, weakest Florida-plausibility of the five.

## License flags for installer
- Attribution required: Infrogmation CC BY 2.5, Bart Everson CC BY 2.0,
  Chief National Guard Bureau CC BY 2.0.
- Attribution + share-alike (image itself): Karen Apricot CC BY-SA 2.0,
  Petr Jileček CC BY-SA 4.0.
- No public-domain/Pexels pick survived scene + reuse nets this pass.
