# Group A manifest — credit round 2026-12-17 (stage only, NO install)

All 8 slots staged at exact current dims, EXIF ImageDescription=fortmyerswaterdamagerestoration.us, no GPS.
Viewed: contact sheets (Pexels batch, Commons batch, surge batch, well batch, final 8) + individual full-size finalists (contact 14792585, surge, lehigh-hero). No people/hands/faces/reflections, no illustrations, no logos/banners/captions/watermarks in staged crops (corners checked on final sheet).
Reuse nets: md5 vs all public/images/*.jpg = 0 matches every slot. aHash16 (16x16, /256) nearest in public/images reported per slot (all >=40 = clearly different). Pexels ID grep: rg -w in ~/workspace *.md/*.txt excluding backups/out/corpus/banned/id-net/audit-list files and this hunt dir.
Rejected-ID list checked: none of the staged Pexels IDs is on it.

## north-fort-myers-river 1180x671 — STAGED
- Source: Wikimedia Commons, FEMA DR4337 (Hurricane Irma, Astor FL). LicenseShortName via Commons API: **Public domain**. Original 1022x681.
- File: `File:FEMA - DR4337 Homes are still flooded in parts of Astor, Florida.jpg`
- URL: https://upload.wikimedia.org/wikipedia/commons/2/2d/FEMA_-_DR4337_Homes_are_still_flooded_in_parts_of_Astor%2C_Florida.jpg
- Pixels: flooded residential street under blue sky, brown water reflecting trees/houses, grass verge left, single-story homes right, power lines. No people/cars.
- Note: 1022px source upscaled x1.15 to 1180 — slight softness, acceptable; no larger PD version found.
- Proposed alt: "Flooded residential street in Florida with homes and trees reflected in standing water"
- Reuse: md5 0 matches; aHash16 nearest 48/256 (disclaimer-questions.jpg).

## water-removal-surge 1280x720 — STAGED
- Source: Wikimedia Commons, FEMA 37215. LicenseShortName: **Public domain**. Original 2475x1523.
- File: `File:FEMA - 37215 - Cars travel through flooded Welasco,Texas streets.jpg` (Gulf-coast Texas, Hurricane Dolly; visually generic surge street, palms, US trucks — no place-identifying signage)
- URL: https://upload.wikimedia.org/wikipedia/commons/7/7e/FEMA_-_37215_-_Cars_travel_through_flooded_Welasco%2CTexas_streets.jpg
- Pixels: red + white pickup trucks driving through deep floodwater covering street, palm trees, low commercial building, grey storm sky. Drivers not visible (tinted glass, distance). License plate small/illegible at slot size.
- Proposed alt: "Pickup trucks driving through deep floodwater covering a street lined with palm trees"
- Reuse: md5 0; aHash16 nearest 72/256 (appliance-leak-drying.jpg).

## areas-permits 1280x720 — STAGED
- Source: Wikimedia Commons, FEMA DR4337 (Deltona, Volusia County FL). LicenseShortName: **Public domain**. Original 1022x681.
- File: `File:FEMA - DR4337 Water engulfs yards at Deltona, Florida, home in Volusia.jpg`
- URL: https://upload.wikimedia.org/wikipedia/commons/8/8f/FEMA_-_DR4337_Water_engulfs_yards_at_Deltona%2C_Florida%2C_home_in_Volusia.jpg
- Pixels: Florida homes with garage/screen enclosure standing in still floodwater, palms and oaks, mirror reflections. No people.
- Note: upscaled x1.25 to 1280 — mild softness flagged.
- Proposed alt: "Florida homes surrounded by floodwater with palm trees reflected on the surface"
- Reuse: md5 0; aHash16 nearest 61/256 (commercial-buildings.jpg).

## contact-hero 850x638 — STAGED (partial spec match, flagged)
- Source: Pexels 14792585 (Pexels License, attribution-free). Downloaded w=1600 (1600x1067).
- URL: https://www.pexels.com/photo/beach-house-on-a-seaside-during-daytime-14792585/ ; CDN https://images.pexels.com/photos/14792585/pexels-photo-14792585.jpeg?auto=compress&cs=tinysrgb&w=1600
- Pixels: single-story pale-pink Florida-style beach house behind seawall, coconut palms, sandy shore and Gulf water foreground, blue sky. No people, no signage.
- FLAG: no driveway visible (seawall/beach frontage instead). Cleaner driveway candidates were rejected for reuse (10854898 used on Tulsa/Bixby; 8583638 in Plano3/Tulsa logs) or wrong architecture (Key West Victorians 31312912/31546926, also in Cape Coral candidate reports; NC two-story subdivisions). Parent may swap if driveway is mandatory.
- Proposed alt: "Single-story Florida beach house with palm trees behind a seawall on a sandy shore"
- Reuse: ID grep 0 log hits; md5 0; aHash16 nearest 74/256 (drying-hero.jpg / estero-pays.jpg).

## fort-myers-beach-enclosures 950x534 — STAGED
- Source: Pexels 20564139 "House on a River" (Pexels License). 1600x1067 download.
- URL: https://www.pexels.com/photo/house-on-a-river-20564139/
- Pixels: mint-green elevated coastal house on dark timber pilings over water, wraparound deck/railing, stairs, blue sky. No people. Pilings/enclosure-under-house clearly readable.
- Proposed alt: "Elevated coastal house on timber pilings over the water with a wraparound deck"
- Reuse: ID grep 0 hits; md5 0; aHash16 nearest 69/256 (ac-leak-ceiling.jpg / commercial-hero.jpg).

## lehigh-acres-hero 880x660 — STAGED
- Source: Wikimedia Commons. LicenseShortName: **Public domain**. Original 1704x2352 (portrait, center-cropped).
- File: `File:Water well tank.JPG`
- URL: https://upload.wikimedia.org/wikipedia/commons/2/2b/Water_well_tank.JPG
- Pixels: tall galvanized well pressure tank with pressure gauge, valves and control wiring against utility-room wall, brick edge left. No people, no readable logos.
- Proposed alt: "Galvanized well pressure tank with gauge and control wiring in a utility room"
- Reuse: md5 0; aHash16 nearest 67/256 (drying-moisture.jpg).

## lehigh-acres-well 1474x663 — STAGED
- Source: Wikimedia Commons. LicenseShortName: **Public domain**. Original 2784x1856.
- File: `File:Wells (6466591333).jpg`
- URL: https://upload.wikimedia.org/wikipedia/commons/7/77/Wells_%286466591333%29.jpg
- Pixels: outdoor well equipment — long horizontal well pipe with red valve wheels, electrical control boxes, green equipment cabinet, chain-link fence and pine trees behind, grass/dirt foreground. No people.
- Proposed alt: "Outdoor well pump pipe, valves and electrical control boxes on a grassy lot"
- Reuse: md5 0; aHash16 nearest 40/256 (floors-types.jpg) — lowest of the set, still far above same-photo band (0-8).

## vacant-home-hero 856x642 — STAGED
- Source: Pexels 35493915 (Pexels License, Peter Vang empty-room series). 1600x900 download.
- URL: https://www.pexels.com/photo/spacious-empty-room-with-wooden-flooring-35493915/
- Pixels: completely empty room, wood-look flooring, light grey walls, white doors, hallway to empty closet shelves, recessed light. Real photo, not illustration. No people, US outlets/trim.
- Proposed alt: "Empty vacant home interior with wood flooring, grey walls and white doors"
- Reuse: ID grep 0 hits; md5 0; aHash16 nearest 50/256 (burst-pipe-pipes.jpg).

## Tried / rejected (summary)
- Pexels flood search: mostly Kolkata/Karachi/Malaysia (wrong country), B&W stranded cars (28447755 family, rejected list), people wading. Aerial flooded villages = Malaysia/Cambodia, rejected.
- Commons CC-BY rejects: Fort Myers Beach flag/Ian + Florida National Guard Ian photos (CC BY 2.0 — attribution, excluded by task), USDA NRCS Flickr well tanks (CC BY 2.0).
- Commons "No restrictions" well photos excluded (not Public domain/CC0 per LicenseShortName rule).
- Groundwater well pumps facility photo: PD but date stamp 01/23/2007 in corner + industrial scale — not used.
- Drought-mitigation solar well: PD but large portrait of a man — rejected (people rule).
- dl2 job frames not used: no slot needed a 640px frame given PD/Pexels finds at/above slot width except the two 1022px FEMA Florida floods (flagged upscale).
