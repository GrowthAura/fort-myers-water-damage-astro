# PASS2A MANIFEST — Fort Myers Astro second-pass hunt (2026-12-15)

Hunt + stage only. No install, no src/public writes, no commit.
All 5 slots staged with real photos, broader-but-honest section relevance.
No people/hands/reflections in any staged crop (full frame + crop viewed).
Different photo per slot. No first-pass rejects re-staged.
Staged files are ratio crops of the originals, still >= target (no upscale);
installer downscales to target.

Reuse nets (2026-12-15):
- Precise filename/author grep across ~/workspace *.md/*.txt (excluding
  backups, agents, fort-myers*, .hatch): no hits for DublinMold,
  Post-Katrina_Mold, Olive_Hill_Kentucky, Achim Hering, florida_hotel_01,
  Painters Street New Orleans, Karen Apricot, 2019_broken_tile,
  Gerardolagunes. "Infrogmation" hits only San Bruno findings for a
  DIFFERENT file (MidCityFloodClothing2.jpg). Bare "44501" hits are hash
  substrings in corpus files, not this photo.
- md5 of all 5 staged files vs 107 files in fort-myers-astro/public/images:
  no collisions.

---

## about-guides — target 1458x820 — STAGED
- Staged: `about-guides/mold-speckled-wall-fema-44501-olive-hill.jpg`
  3000x1688, 1,404,340 bytes, md5 a319adff558c5e1049420080ca2b3089
- Source: Wikimedia Commons `File:FEMA - 44501 - Olive Hill Kentucky mold.jpg`
  https://commons.wikimedia.org/wiki/File:FEMA_-_44501_-_Olive_Hill_Kentucky_mold.jpg
- Author/license: Liz Roll / FEMA, **Public domain** (Commons extmetadata).
  Olive Hill, KY, 2010-06-02, mold after flooding.
- Original: 3000x1993. Crop box (0,150,3000,1838).
- Pixels: interior wall with dense black mold speckling around a double
  light switch, water-stained lower wall; left side torn open showing
  studs, cracked green-painted plaster and brick. No people.
- Alt: "Interior wall speckled with black mold around a light switch, with
  a torn-open section showing studs and cracked plaster"
- Reuse: clear per nets above.

## drying-moisture — target 640x360 — STAGED
- Staged: `drying-moisture/cracked-water-damaged-drywall-florida-hotel-achim-hering.jpg`
  6192x3483, 4,437,636 bytes, md5 53797b4b7d1aae072523448da409bcda
- Source: Wikimedia Commons
  `File:Drywall mould and water damage florida hotel 01.png`
  https://commons.wikimedia.org/wiki/File:Drywall_mould_and_water_damage_florida_hotel_01.png
- Author/license: Achim Hering, **CC BY 3.0** (attribution required).
  Description: "Mouldy drywall with water damage in Florida hotel bathroom."
  2014-03-28.
- Original: 6192x4112 PNG. Crop box (0,150,6192,3633) — excludes the
  camera date stamp at bottom-right of the original.
- Pixels: pale yellow drywall ceiling/wall with a dark open crack, faint
  moisture spotting, and a peeling patch above striped wallpaper at the
  lower-right edge. No people.
- Alt: "Cracked, moisture-spotted drywall with a peeling patch above
  striped wallpaper"
- Reuse: clear per nets above.
- Note: weakest of the five visually (mostly pale surface) but genuinely
  Florida moisture-damaged drywall; honest for the drying/moisture slot.

## insurance-hero — target 933x700 — STAGED
- Staged: `insurance-hero/mold-stained-bedroom-dublin-street-infrogmation.jpg`
  1944x1458, 523,265 bytes, md5 0c61d7a1223363c9ebd7cc25cc8d5d6b
- Source: Wikimedia Commons
  `File:Post-Katrina Mold in House on Dublin Street Carrollton New Orleans.jpg`
  (redirect File:DublinMold.jpg)
  https://commons.wikimedia.org/wiki/File%3ADublinMold.jpg
- Author/license: Infrogmation of New Orleans, **CC BY 2.5**
  (attribution required), 2005-10-29. Mold in Carrollton bedroom after
  Katrina leaks + vacancy.
- Original: 1944x2592. Crop box (0,0,1944,1458).
- Pixels: bedroom corner with heavy mold staining across ceiling and
  upper walls, ceiling fan with globe light and pull chains, bright
  multi-pane window at right. No people/reflections.
- Alt: "Bedroom ceiling and walls heavily stained with mold around a
  ceiling fan beside a bright window"
- Reuse: clear per nets above (San Bruno Infrogmation hit is a different
  file).

## insurance-adjuster — target 1372x710 — STAGED
- Staged: `insurance-adjuster/mold-damaged-room-painters-street-karen-apricot.jpg`
  2816x1457, 828,137 bytes, md5 bb97469da54fec24e9fb20200ea9d28c
- Source: Wikimedia Commons `File:Painters Street New Orleans interior.jpg`
  https://commons.wikimedia.org/wiki/File:Painters_Street_New_Orleans_interior.jpg
- Author/license: Karen Apricot, **CC BY-SA 2.0** (attribution +
  share-alike on the image). Gentilly, New Orleans home interior after
  Katrina levee failure; mold on walls, warped furniture.
- Original: 2816x2112. Crop box (0,0,2816,1457).
- Pixels: wide damaged room — three large mold blooms on the back wall,
  overturned/warped furniture and a stained mattress in the foreground,
  floral curtains over a bright window at right. No people.
- Alt: "Flood-damaged room with large mold patches on the wall and
  overturned furniture below a curtained window"
- Reuse: clear per nets above.

## slab-leak-signs — target 1100x529 — STAGED
- Staged: `slab-leak-signs/cracked-slate-tile-bathroom-floor-gerardolagunes.jpg`
  3096x1489, 895,558 bytes, md5 32c279f0f84066eb75bdc003681ae4e3
- Source: Wikimedia Commons `File:2019 broken tile in bathroom.jpg`
  https://commons.wikimedia.org/wiki/File:2019_broken_tile_in_bathroom.jpg
- Author/license: Gerardolagunes, **CC BY-SA 4.0** (attribution +
  share-alike on the image), 2019-04-14.
- Original: 3096x4128. Crop box (0,1400,3096,2889) — excludes toilet at
  top and a blurred object at bottom-right of the full frame.
- Pixels: dark slate bathroom floor tiles with white accent tiles;
  cracks run across several adjacent tiles in the center and right;
  baseboard at left, tiled tub/shower wall at right. No people.
- Alt: "Cracks running across dark slate bathroom floor tiles with white
  accent tiles"
- Reuse: clear per nets above.

---

## Candidates viewed and rejected this pass (evidence)
- Pexels 18132318 Yusuf Celik: blank commercial wall, damage only at floor
  line — too weak.
- Pexels 14032089: abandoned orange room, peeling ceiling — decay look.
- Pexels 7434331: abstract mildew texture, Bloemfontein South Africa.
- Pexels 10631759 / 18302377: abandoned flooded interiors; 18302377 has
  European radiator.
- Pexels 5214204 wet cracked concrete: outdoor/asphalt look, held as
  fallback only, not needed.
- Wikimedia Cracked_tile_flooring.jpg (Mk2010, CC BY 4.0): shattered tile
  but camera GPS in Taiwan — wrong country, rejected in favor of
  Gerardolagunes.
- Wikimedia Bathroom-mold.jpg (Milliped, CC BY-SA 3.0): moldy ceiling
  around exhaust fan, likely UK/EU fixture — wrong-country risk.
- FEMA 24781 (Andrea Booher, PD): resident in frame — people, rejected.
- Image-search CLI pools (mold/baseboard, dehumidifier, ceiling stain):
  zero Pexels/Wikimedia/FEMA-eligible results.

## License flags for installer
- Attribution required: Achim Hering CC BY 3.0, Infrogmation CC BY 2.5.
- Attribution + share-alike (image itself): Karen Apricot CC BY-SA 2.0,
  Gerardolagunes CC BY-SA 4.0.
- Public domain: Liz Roll/FEMA Olive Hill.
