# GROUP 3 — FLOOD/PLACE — HUNT+STAGE ONLY (2026-12-15)

No install, no public/src writes, no commit. All 6 staged from Wikimedia Commons
(original full-res files). Every staged file viewed full-frame + native-pixel
corner crops (TL/TR/BL/BR 700x500) by the hunter. Rejected IDs from
qa/FINDINGS-illustrations-to-real.md were NOT re-staged (incl. 28447774,
28447755, 8488031, 4092030, 40440114, 8624464, 12478164, 20780451, 6000678,
29003660, 10451132, 3615721, 15798784).

Reuse method: precise filename grep (rg, text logs md/txt/json/html/py/js/
astro/xml/csv) across ~/workspace excluding fort-myers-astro, agents/,
backups/, call-recordings/; md5 vs fort-myers-astro/public/images/.
Result: 5/6 filenames zero hits; the first bonita-springs-river pick
(Hurricane_Irma_Flooding_in_Vero_Beach.jpg) HIT in
chesterfield-water-damage-tulsa1/qa/images-work/id-nets-lines.txt:1559/1562
(used as fort-myers-florida-suburban-flooding.jpg on the old
fort-myers-water-damage site) and also contains a small person by the garage
at native pixels — REMOVED and replaced (see slot 3). All 6 final md5s: no
match in public/images/.

## 1. areas-areas — target 1470x827
- Staged: areas-areas/FEMA_-_37590_-_Community_Flooding_in_Florida.jpg
- Source: https://commons.wikimedia.org/wiki/File:FEMA_-_37590_-_Community_Flooding_in_Florida.jpg
- License/author: Public domain (FEMA Photo Library), Barry Bahler/FEMA, 2008-08-21.
  Commons description: houses on Sea Gate Circle, Bird Island / North Brevard
  County, FL, locked in by Tropical Storm Fay flooding.
- Dims: 3000x1993 (>= target, no upscale). md5 d43549e8eea39a573e66a31160808fc4.
- Pixels: real photo, NO people anywhere incl. corners/reflections; single-story
  Florida home behind deep floodwater covering street/yard, multiple cabbage
  palms, blue Chevrolet pickup + white car + trailer on the right (US plate).
  Florida/Gulf-coast plausible; no place-name sign.
- Crop plan: (0,150,3000,1838) = 3000x1688 -> resize 1470x827.
- Proposed alt: "Floodwater covering a residential street in front of a single-story Florida home with palm trees"
- Reuse: filename grep 0 hits; md5 no public match. CLEAR.

## 2. bonita-springs-hero — target 960x720
- Staged: bonita-springs-hero/FEMA_-_37613_-_Neighborhoodl_flooded_in_Central_Florida.jpg
- Source: https://commons.wikimedia.org/wiki/File:FEMA_-_37613_-_Neighborhoodl_flooded_in_Central_Florida.jpg
- License/author: Public domain (FEMA), Barry Bahler/FEMA, 2008-08-24, Deltona, FL
  (Tropical Storm Fay).
- Dims: 3216x2136. md5 78d9160e0e5e1c40e2cf4923d1cc8653.
- Pixels: real photo, NO people incl. corners; single-story home surrounded by
  still brown floodwater reaching the garage and front yard, white sedan in
  flooded driveway (Florida plate), oaks/palm at edges. No boarded windows —
  alt must drop that claim; no place-name sign (house number 602 only).
- Crop plan: (184,0,3032,2136) = 2848x2136 (4:3) -> resize 960x720.
- Proposed alt: "A single-story Florida home surrounded by floodwater with a white car in the flooded driveway"
- Reuse: filename grep 0 hits; md5 no public match. CLEAR.

## 3. bonita-springs-river — target 1200x866
- Staged: bonita-springs-river/FEMA_-_37615_-_Community_flooded_by_Tropical_Storm_Fay_in_Florida.jpg
- Source: https://commons.wikimedia.org/wiki/File:FEMA_-_37615_-_Community_flooded_by_Tropical_Storm_Fay_in_Florida.jpg
- License/author: Public domain (FEMA), Barry Bahler/FEMA, 2008-08-24, Deltona, FL.
- Dims: 3216x2136. md5 385b657a208fbfc6a518dbf489e3f7ef.
- Pixels: real photo, NO people incl. corners; flooded residential street
  stretching past single-story homes, palm + pines, yellow winding-road sign
  with 20 M.P.H. plaque standing in the water, mirror reflection. No dumpsters
  (old illustration claim dropped in alt); no place-name sign.
- Crop plan: (128,0,3088,2136) = 2960x2136 -> resize 1200x866.
- Proposed alt: "A flooded residential street with a 20 mile per hour sign standing in the floodwater in front of Florida homes"
- Reuse: filename grep 0 hits; md5 no public match. CLEAR.
- Rejected first pick: Hurricane Irma Flooding in Vero Beach.jpg (CC0) —
  cross-site reuse (old fort-myers-water-damage site) + a person by the garage
  visible at native pixels. Removed from staging, do not re-stage.

## 4. north-fort-myers-river — target 1180x671
- Staged: north-fort-myers-river/Hurricane_Ian_Aftermath_in_North_Port,_Florida_10.jpg
- Source: https://commons.wikimedia.org/wiki/File:Hurricane_Ian_Aftermath_in_North_Port,_Florida_10.jpg
- License/author: CC BY-SA 4.0, PCHS-NJROTC (own work), 2022-09-29, North Port,
  Florida (Gulf coast, just north of Lee County), Hurricane Ian aftermath.
  Attribution + share-alike required if installed.
- Dims: 4032x3024. md5 1617706eed9d0924c659abf7663c70a4.
- Pixels: real photo; flooded residential street, leaning stop-sign back in the
  water, pines/palms, single-story homes and cars on the right.
  MANDATORY CROP: the full frame contains (a) a black vehicle visor top-left
  and (b) two distant people far right (~x3750,y1400). Both are excluded by
  the crop below — verified on the cropped preview, no people in crop.
  Homes are single-story houses, NOT mobile homes — alt must not claim mobile
  homes (see hunt evidence).
- Crop plan (MANDATORY, do not widen): (0,400,3400,2334) = 3400x1934 -> resize 1180x671.
- Proposed alt: "A flooded residential street with a leaning stop sign in the floodwater after a hurricane in Florida"
- Reuse: filename grep 0 hits; md5 no public match. CLEAR.
- Mobile-home hunt evidence (no clean flooded-mobile-home Florida photo found):
  FEMA Ames Iowa mobile homes (people in frame, wrong state);
  Maple Leaf Mobile Home Park after Ian, Port Charlotte (dry street, no flood);
  Davie FL mobile home (tree-crush, no water); Dadeland after Andrew (destruction,
  no floodwater street). Flooded-street Florida photo staged instead, honest alt.

## 5. privacy-policy-choices — target 1200x866
- Staged: privacy-policy-choices/FEMA_-_37558_-_Flooded_neighborhood_in_Central_Florida.jpg
- Source: https://commons.wikimedia.org/wiki/File:FEMA_-_37558_-_Flooded_neighborhood_in_Central_Florida.jpg
- License/author: Public domain (FEMA), Barry Bahler/FEMA, 2008-08-20, Malabar, FL
  (Tropical Storm Fay).
- Dims: 3000x1889. md5 06476623d822d437692eecbd9f65f1d8.
- Pixels: real photo, NO people incl. corners; yellow single-story Florida home
  cut off by deep floodwater across the whole foreground, palms and slash pines
  standing in the water, rain. NO sandbags visible — alt must drop the sandbag
  claim (see hunt evidence).
- Crop plan: (0,0,2617,1889) = 2617x1889 -> resize 1200x866 (keeps house + palms,
  trims right-hand pine trunks).
- Proposed alt: "A single-story Florida home cut off by floodwater with palm trees standing in the water"
- Reuse: filename grep 0 hits; md5 no public match. CLEAR.
- Sandbag hunt evidence: Commons sandbag searches returned Arkansas FEMA
  sandbagged home (FEMA 34764 — bare winter trees, no palms, wrong state),
  Missouri/North Dakota sandbag lines (people), Louisiana levee sandbagging
  (people). No Florida/Gulf sandbagged-home photo without people found;
  flooded-home Florida photo staged instead, honest alt.

## 6. water-removal-surge — target 1280x720
- Staged: water-removal-surge/Flood102405.JPG
- Source: https://commons.wikimedia.org/wiki/File:Flood102405.JPG
- License/author: CC BY 3.0, Averette (Marc Averette), own work, 2005-10-24,
  Key Haven, Florida, Hurricane Wilma flooding. Attribution required if installed.
- Dims: 1600x1200 (>= target; crop 1600x900 -> 1280x720, downscale only).
  md5 b1f35dc9b6255a5c141e258a5affe589.
- Pixels: real photo, NO people incl. corners/car windows/reflections; black
  wagon submerged to the window line in brown floodwater, silver minivan and
  sedan submerged beside it, palms overhead, debris on the water. Exactly the
  slot scene (flooded street, submerged cars), Florida provenance.
- Crop plan: (0,100,1600,1000) = 1600x900 -> resize 1280x720.
- Proposed alt: "Cars submerged in brown floodwater on a flooded street with palm trees after a hurricane in Florida"
- Reuse: filename grep 0 hits; md5 no public match. CLEAR.

## Hunt notes
- Commons searches run: Hurricane Ian/Irma/Irma-flooding Florida, Bonita Springs
  flood, North Fort Myers flood, Lee County flooding, flooded street/home/
  mobile home/sandbags Florida, Milton/Idalia/Helene/Charley Florida, FEMA
  Central Florida Fay series, North Port Ian aftermath series (17), Venice Ian.
- Rejected on pixels/place: Brickell (people, high-rise), Ortega Jacksonville
  (rescue boat with people), Clay County (collapsed house), Tampa Bayshore
  (downtown skyline), Key West 1975/1980 (dated/B&W-look), Iowa mobile homes
  (people), Arkansas sandbags (wrong state, bare trees), North Port 14
  (windshield shirt reflection + lawn sign), Vero Beach Irma (reuse + person).
- No Pexels used; no rejected ID re-staged; different photo per slot; all six
  are genuine Florida flood photos, none claims Lee County/Bonita/North Fort
  Myers in the proposed alt (provenance is other Florida communities, pixels
  are Florida-plausible with no contradicting signs).
