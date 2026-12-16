# FINDINGS — Credit-pattern replacement round 2026-12-17 (LOCAL ONLY, not pushed)

Owner approved 2026-12-17 01:05 PKT. Goal: replace 18 CC/Wikimedia
attribution-requiring photos, cut footer "Photo credits" link + delete
public/photo-credits.txt. Also fixed known defects: contact-ready EU
radiators, privacy EU breaker panel, disclaimer tablet/coffee, condo hero
grey blob, slab-signs no damage, 4 illustrations (about-work,
bonita-springs-services, water-removal-hero, vacant-home-hero).

## Result: 26/26 slots replaced, credit pattern 0

All 18 CC slots + 8 defect slots installed with attribution-free real
photos (Pexels License / FEMA-USDA Public domain / CC0 / on-disk job
frames). Footer link cut, photo-credits.txt deleted, grep
photo-credits/Photo credits in dist+src+public = 0. Disclaimer stale
"images are illustrations" sentence updated to "stock photographs"
(verifier word-diff adjusted deliberately).

Per-slot source/license/pixels/alt/reuse: groupA/B/C/D manifests in
qa/images/credit-round-2026-12-17/.

## Honest caveats (recapture candidates)

4 installed images are upscaled on-disk job frames, soft at full size,
real and people/logo-free, installed because no full-res attribution-free
alternative passed zero-reuse and owner order is all-real + credit cut:
- burst-pipe-hero (2x, dark flooded bathroom vanity) — weakest, recapture first
- water-removal-hero (1.89x, carpet extractor flooded hallway)
- bonita-springs-services (2.5x, drying living room)
- about-work (3.3x, opened wall + red dehumidifier + air mover)
Mild upscales: north-fort-myers-river 1.15x, areas-permits 1.25x,
estero-season 1.45x (FEMA/CC0 originals).
contact-hero: Florida beach house, no driveway (driveway candidates
reuse-blocked). water-removal-equipment: commercial room, small red
scrubber logo. condo-leak-hero: condo towers (no readable ceiling-leak
photo exists attribution-free).

## Verification

Build exit 0, 27 pages. Verifiers 28/28 PASS (alt expectations, footer
sha 4178122f..., disclaimer tokens updated deliberately). Schema audit
exit 0, faq_not_visible=0 all. EXIF ImageDescription correct 26/26, GPS
0 inner (homepage geo-tags unchanged). Screenshots desktop 1440 +
mobile 390, 6 pages: H1 52/40px, scrollW==viewport, credit text absent.
Reuse: ID/filename grep clean, md5 0 dup, aHash16 nearest >=33/256.
