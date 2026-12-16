# Fort Myers Group B image hunt — 2026-12-17 (stage only, NO install)

Staged under `qa/images/credit-round-2026-12-17/groupB/<slot>/<slot>.jpg`, exact target dims,
EXIF ImageDescription (270) = `fortmyerswaterdamagerestoration.us`, no GPS (verified per file).
No src/public writes, no commit. All finalists viewed full-size incl. corners; staged crops re-viewed.
Reuse: Pexels/FEMA ID grep over `~/workspace` logs/manifests/reports (excl. this hunt, node_modules,
backups, agents) + md5 (0 collisions) + aHash16 vs all `public/images` files (nearest reported;
all ≥49/256, i.e. no same-photo match). Rejected-list Pexels IDs were not used.

## estero-season — 1351x760 — STAGED (UPSCALE FLAG)
- File: `estero-season/estero-season.jpg`, md5 f1f3bb12dbfe1352389b6cfd2609a1ea
- Source: Wikimedia Commons `File:Ceiling sheetrock damaged by water so paint was peeling.jpg`
  (Tomwsulcer), https://commons.wikimedia.org/wiki/File:Ceiling_sheetrock_damaged_by_water_so_paint_was_peeling.jpg
- License: **CC0** (Commons API LicenseShortName verified). Original 931x678.
- Crop (0,70,931,594), then **upscaled 931→1351 (1.45x)** — only true ceiling-stain/peeling
  attribution-free frame found; a prior Fort Myers round rejected it for upscale, so treat as
  fallback-grade. No full-res alternative found (8624464 is on the rejected list).
- Pixels: peeling paint and brown water staining across a white ceiling. No people/logos.
- Alt: "Peeling paint and brown water stains spreading across a ceiling"
- Reuse: ID/name grep = zero installed-use hits (one prior reject mention, one zero-hit log line);
  nearest aHash16 drying-hero.jpg 75/256.

## drying-moisture — 640x360 — STAGED
- File: `drying-moisture/drying-moisture.jpg`, md5 ae6cd6effbd6e26562ee2bccdf6f776d
- Source: Pexels 10647627, https://www.pexels.com/photo/photo-of-a-peeled-concrete-wall-10647627/
  CDN w=1600 fetched (1600x900). License: Pexels License (attribution-free).
- Pixels: cracked wall, large peeling-paint patches, green moisture/mold tint along the bottom.
  No people/logos. Caveat: wall surface reads plaster/concrete rather than interior drywall.
- Alt: "Cracked wall with peeling paint and moisture staining along the base"
- Reuse: ID grep zero hits; nearest aHash16 contact-ready.jpg 87/256.

## insurance-adjuster — 1372x710 — STAGED
- File: `insurance-adjuster/insurance-adjuster.jpg`, md5 21f3054cab43caab522bb37e89f71436
- Source: Pexels 31640541 (Abandoned Room in West Newton, Minnesota, US),
  https://www.pexels.com/photo/abandoned-room-in-west-newton-minnesota-31640541/ (1600x1067).
  License: Pexels License.
- Crop (0,80,1600,908). Pixels: empty damaged room, ceiling section torn open to lath,
  debris across the floor, baseboard damage. No people/logos.
- Alt: "Damaged empty room with a torn-open ceiling and debris across the floor"
- Reuse: ID grep zero hits; nearest aHash16 ac-leak-hero.jpg 78/256.

## slab-leak-signs — 1100x529 — STAGED (caveat)
- File: `slab-leak-signs/slab-leak-signs.jpg`, md5 9e094c0072dbe6a7f51feb8edc5b24de
- Source: Pexels 18644893,
  https://www.pexels.com/photo/view-of-a-bathroom-and-part-of-a-room-in-an-abandoned-dirty-house-18644893/
  (1600x1067). License: Pexels License.
- Crop (0,240,1600,1010). Pixels: turquoise-tile bathroom, grime/mold-darkened tile floor and
  grout, water-stained wall in the adjoining room, bucket under the sink. Mirror shows no person.
  Caveat: damage/grime is visible but no active standing water; the cleaner tile-damage frame
  (Pexels 5718906) is a known Leipzig, Germany bathroom and was rejected as wrong-country.
- Alt: "Tiled bathroom with a grime-darkened floor and water-stained adjoining wall"
- Reuse: ID grep zero hits; nearest aHash16 bonita-springs-river.jpg 74/256.

## burst-pipe-hero — 960x720 — NONE (honest empty)
- No attribution-free, people-free standing-water kitchen/floor frame found that also passes
  zero-reuse: FEMA 39111 (wet floor, Puerto Rico) is already staged/installed on this site
  (terms-use, Dec 15 pass2b); FEMA 41268 is a state-site hero; Pexels standing-water results were
  outdoor puddles/streets or people; dl2 job frames for burst pipe show a person spraying water.
  `burst-pipe-hero/` left empty rather than staging a wrong or reused photo.

## ceiling-leak-sagging — 1251x828 — STAGED
- File: `ceiling-leak-sagging/ceiling-leak-sagging.jpg`, md5 be9d9b08dae5ebf121a7465140adf182
- Source: Wikimedia Commons `File:Homes in Need (20220125-RD-LSC-0461).jpg` (USDA Rural
  Development), https://commons.wikimedia.org/wiki/File:Homes_in_Need_(20220125-RD-LSC-0461).jpg
- License: **Public domain** (Commons API LicenseShortName verified). Original 4032x2268.
- Crop (300,0,3727,2268). Pixels: water-stained ceiling panel separated/sagging at the seam,
  mold spotting, insulation exposed at the break. Faint printed text on the panel backing only.
  No people/logos.
- Alt: "Water-stained ceiling panel sagging at the seam with insulation exposed"
- Reuse: filename grep zero hits; nearest aHash16 vacant-home-rooms.jpg 54/256.
  (Pexels 16863840 collapsed ceiling rejected: live on Owasso roof-leak.)

## estero-pays — 1351x760 — STAGED
- File: `estero-pays/estero-pays.jpg`, md5 ae373229e2f8ab5974d4fb70827247c0
- Source: Wikimedia Commons `File:FEMA - 45062 - Wall demolition at Rocky Boy Indian Reservation
  in Montana.jpg`, https://commons.wikimedia.org/wiki/File:FEMA_-_45062_-_Wall_demolition_at_Rocky_Boy_Indian_Reservation_in_Montana.jpg
- License: **Public domain** (Commons API verified). Original 3000x2000.
- Crop (1200,560,2950,1544) — excludes the worker in the full frame (verified in staged crop:
  no person/hand/foot). Pixels: opened wall cavity with studs, pink insulation pulled out onto
  the floor, mold staining along the remaining drywall base. No pipe visible (caveat).
- Alt: "Opened wall cavity with insulation pulled out and mold along the drywall base"
- Reuse: filename grep zero hits; nearest aHash16 drying-moisture.jpg 49/256.
  (FEMA 41326 gutted studs rejected: state-site hero. Pexels 4092026 rejected: live on Plano 3.)

## insurance-hero — 933x700 — STAGED
- File: `insurance-hero/insurance-hero.jpg`, md5 525191bd22533192f23ca98c48015f24
- Source: Wikimedia Commons `File:FEMA - 10887 - Photograph by Mark Wolfe taken on 09-14-2004
  in Florida.jpg`, https://commons.wikimedia.org/wiki/File:FEMA_-_10887_-_Photograph_by_Mark_Wolfe_taken_on_09-14-2004_in_Florida.jpg
- License: **Public domain** (Commons API verified). Original 3008x2000, Florida.
- Crop (900,200,3008,1781) — excludes a branded bucket at lower left. Pixels: mold speckling
  and a flood tide-line on the wall behind hanging clothes, laundry basket below. No people.
- Alt: "Mold and a flood tide-line on the wall behind hanging clothes and a laundry basket"
- Reuse: filename grep zero hits; nearest aHash16 mobile-home-hero.jpg 73/256.
  (FEMA 44263 mold corner rejected: live on High Desert + Tulsa. Vandemere kitchen rejected:
  Tulsa structural drying + visible Bounty logo. South Kearny rejected: state-site hero.)

## flood-cleanup-hero — 909x682 — STAGED
- File: `flood-cleanup-hero/flood-cleanup-hero.jpg`, md5 5ba4bea9e0d9a32ee14e6a545fc027cf
- Source: Pexels 12786903, https://www.pexels.com/photo/the-interior-of-an-abandoned-house-12786903/
  (1600x1067). License: Pexels License.
- Crop (80,0,1503,1067). Pixels: living room with ruined chairs, fallen wall material and
  debris across a wood floor. No people/logos.
- Alt: "Flood-damaged living room with ruined chairs and debris across the floor"
- Reuse: ID grep zero hits; nearest aHash16 sewage-cleanup-hero.jpg 83/256.

## sewage-cleanup-safety — 1200x486 — STAGED
- File: `sewage-cleanup-safety/sewage-cleanup-safety.jpg`, md5 276400a56cb947304dad76ee838d5b66
- Source: Pexels 8859700,
  https://www.pexels.com/photo/completely-destroyed-abandoned-home-interior-8859700/ (1600x1067).
  License: Pexels License.
- Crop (0,419,1600,1067) — excludes a red wall hanging at top left of the full frame.
  Pixels: mold-darkened walls, ruined sofa, contaminated-looking debris and broken material
  across the floor. No people/logos.
- Alt: "Mold-darkened room with a ruined sofa and debris across the floor"
- Reuse: ID grep zero hits; nearest aHash16 leak-damage.jpg 87/256.

## Rejected during hunt (reuse / rules)
- Pexels 16863840 (Owasso live), 4092026 (Plano 3 live), 17139803 (reuse-corpus hit + foreign
  kitchen), 5718906 (Leipzig), 1411392/1411408/1411446/17537662 (Chernobyl/Pripyat),
  37545488 (reed-lath foreign construction), 7717858 (known Acworth reuse).
- FEMA 44263, 41326, 41268, South Kearny (other sites' heroes), 39111 + 44501 (already on this
  site), Vandemere kitchen (Tulsa + Bounty logo).
- No CC-BY/BY-SA sources used; every Commons file verified Public domain/CC0 via Commons API
  `extmetadata.LicenseShortName`.
