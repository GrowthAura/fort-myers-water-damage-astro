# PASS 2B — SECOND-PASS HUNT+STAGE (2026-12-15)

8 slots staged under `pass2b/<slot>/` (source file + `crop-preview.jpg`
= exact install crop, viewed). Stage only: no install, no public/src
writes, no commit. Broader honest section relevance per owner order;
alt text below describes actual pixels only. All crops >= target, no
upscale. No people/hands/legs/reflections in any install crop.
Kill list honoured: 8488035 (Broken Arrow reuse), 10451132, 3615721,
15798784 and GROUP4/GROUP6 rejects not re-staged.

Reuse nets (this is where first picks died — see Rejected):
- md5 vs public/images: no match for any staged file.
- aHash16 vs public/images nearest: burst 79, ceiling 76,
  disclaimer 47, estero 62, flood 78, sewage 57, terms 53,
  water-removal 75 (different-photo band).
- Filename/ID grep (rg, *.md/*.txt/*.html/*.astro across ~/workspace,
  excl. agents/backups/corpus dumps): staged sources have no
  installed-use hits. 6368808 appears only in GROUP4-MANIFEST
  (examined, not used). FEMA 44505 only in Naples id-grep dumps.

## 1. burst-pipe-hero (960x720)
- `wikimedia-praskle-stoupacky-burst-riser-flooded-kitchen.jpg`
  2448x3264, md5 561b492831c04a936ba83554ea7a3490
- Commons `File:Prasklé stoupačky.jpg` (burst riser pipes), Wesagor,
  CC BY-SA 4.0.
- Crop (0,979,2448,2815)=2448x1836. Standing water across a kitchen
  wood floor, red bucket, mop, cabinets, doorway. No people.
- Alt: "Standing water across a kitchen floor with a mop and bucket
  after a burst pipe"
- Flag: pipe itself not in frame; flooded floor is.

## 2. ceiling-leak-sagging (1251x828)
- `wikimedia-water-damage-stained-textured-ceiling.jpg`
  staged 1920x1440 (original 3072x2304), md5 9857cd3d6a8c5d0db0a7438228cd8930
- Commons `File:Water Damage.JPG`, Ed! (Photography Gallery),
  CC BY-SA 3.0. NOT the Texas Atomicdragon136 ceiling file.
- Crop (374,0,1920,1022)=1546x1022. Water-stained textured ceiling,
  peeling patch at the ceiling-wall junction. No people.
- Alt: "A water-stained textured ceiling with peeling paint at the
  wall junction"
- Flag: stain is faint/grainy (Group 1 rejected it for estero-season
  on quality); genuine but weak. The strong Dublin Street mold
  ceiling was rejected: LIVE on Tulsa + Texas (San Bruno findings)
  and also staged by pass2a for insurance-hero.

## 3. flood-cleanup-hero (909x682)
- `wikimedia-murphy-ballroom-flooded-interior.jpg`
  1920x1277, md5 76ff1d3e8f4cb6d3e1ae150e7d47d91d
- Commons `File:2008-03-14 Basement hot water leak in the Murphy
  Ballroom 1.jpg`, Ildar Sagdejev (Specious), CC BY-SA 4.0.
- Crop (550,248,1936,1288)=1386x1040 (excludes Coca-Cola vending
  machine at left). Water pouring down in background, steam,
  standing water across floor. No people.
- Alt: "Standing water across a floor with water pouring down in
  the background inside a flooded building"
- FLAG: dark commercial basement, not a home; weakest hero here.
  Parent may keep hunting. Rejected: New Orleans Post-Katrina living
  room (photo rotated 90 degrees).

## 4. sewage-cleanup-safety (1200x486)
- `pexels-6368808-caution-tape-room.jpg` 3000x1987,
  md5 440fbd32c4db9b32046cf679eb2189a4
- Pexels photo 6368808, Pexels free license.
- Crop (0,556,3000,1771)=3000x1215. Yellow-black caution tape
  stretched across a clean room with three brown leather chairs.
  No people.
- Alt: "Yellow and black caution tape stretched across a room with
  brown leather chairs"
- Flag: clean/gallery-like, no mold. The genuine mold room
  (Painters Street) was dropped: pass2a staged the same photo for
  insurance-adjuster on this site; also its full frame has a person
  at right. Parent: if pass2a's slot changes, Painters crop
  (0,120,2050,950) is the stronger sewage image.

## 5. disclaimer-safety (1351x760)
- `fema-44505-olive-hill-mold-wall.jpg` 1993x3000,
  md5 9daaa7d07fb48aaf76fa4ead7d1f22ae
- FEMA 44505, Liz Roll, public domain, via Commons.
- Crop (0,700,1993,1821)=1993x1121. Mold colonies speckling a white
  wall in a corner. No people.
- Alt: "Mold colonies speckling a white wall in the corner of a room"
- Note: FEMA 44501 (opened mold wall) dropped — pass2a staged it
  for about-guides on this site. 44505 is a different frame.

## 6. water-removal-equipment (1280x720)
- `wikimedia-crawlspace-hose.jpg` 3840x2880,
  md5 5f2c00017389ea0cbe0a6be8bb6068fd
- Commons `File:Crawlspace.jpg`, Alboychenko08, CC BY-SA 4.0.
- Crop (0,720,3840,2880)=3840x2160. Coiled hose foreground, orange
  cone, concrete crawlspace, opening in back wall, cables. No people.
- Alt: "A coiled hose and safety cone inside a concrete crawlspace
  with an opening in the far wall"
- Flag: hose coiled, not extracting; no wet carpet/vacuum. Rejected:
  Stanley wet vacs (yellow branded store display), Craftsman wet vac
  (1232px < 1280 target), Pump sump 3190648767 (used Tulsa),
  Wasserschaden museum fan/dehumidifier (same shoot as High Desert
  5567; legs in frame).

## 7. estero-pays (1351x760)
- `wikimedia-rohrbruch-opened-ceiling-mineral-wool.jpg`
  staged 3840x2880 (original 5184x3888),
  md5 109fcf454ac13f2a1b75dda1944f9cd3
- Commons `File:Rohrbruch Wasserschaden MIneralwolle IMG 3769.jpg`
  (pipe-burst water damage, mineral wool), Ribax, CC BY 4.0.
  Different file from Rocky Mount's Rohrbruch 001/006.
- Crop (0,374,3840,2534)=3840x2160. Opened ceiling/wall cavity:
  wet framing, metal studs, mineral wool insulation, copper pipe
  and wiring. No people.
- Alt: "An opened ceiling cavity with wet framing, mineral wool
  insulation and a copper pipe after a pipe burst"
- Flag: dark, flash-lit, grainy. Rejected: Pexels 6124239 pink
  insulation crop — LIVE on Plano 3 (attic-insulation-6124239.webp
  card, found in plano3 out/ HTML); FEMA 41326 gutted studs (state
  site hero); Vandemere gutted kitchen (Tulsa structural drying);
  Chalmette gutted house (already Fort Myers commercial).

## 8. terms-use (1476x830)
- `fema-39111-wet-floor-interior.jpg` 3000x2000,
  md5 b6a70edc801e85f7b705874534342172
- FEMA 39111, Andrea Booher, public domain, via Commons
  (`File:FEMA - 39111 - Interior of a home in Puerto Rico.jpg`).
- Crop (1350,700,3000,1628)=1650x928. IMPORTANT: full frame has a
  woman at left; this crop excludes her, her hands and the mower
  (verified in preview). Chairs and stacked drawers on a wet,
  reflective floor, louvered window. No people.
- Alt: "Chairs and stacked drawers standing on a wet floor inside a
  flooded home"
- Flag: soft focus. Rejected: Crawlspace under house + Crawlspace
  access panel (both state-site heroes), Old House crawl foundation
  (Swedish red house, wrong place).

## Cross-pass warning for parent
pass2a staged Dublin Street ceiling (insurance-hero), Painters
Street mold room (insurance-adjuster) and FEMA 44501 (about-guides).
Dublin is live on Tulsa + Texas — pass2a's insurance-hero pick is a
cross-site reuse and should not install. This pass avoided all three
photos so pass2a+pass2b together have no same-site duplicates.
