# Group 5 — Place/Property: illustrations → real (HUNT + STAGE ONLY)

Date: 2026-12-15. Scope: hunt + stage only. No install, no `public/` writes,
no `src/` writes, no commit.

## Result: 0 staged / 6 no-candidate

No candidate passed the absolute gate (real photo, no people/hands/reflections,
no AI/illustration, 101% relevant to the exact scene, Florida/US-plausible,
sufficient resolution for the slot crop without upscaling, different image per
slot). Nothing was forced. All six slot directories under
`qa/images/all-real-2026-12-15/group5/` are intentionally empty.

Rejected IDs from `qa/FINDINGS-illustrations-to-real.md` were not re-staged:
28447774, 8488031, 4092030, 40440114, 8624464, 12478164, 20780451, 6000678,
29003660, 10451132, 3615721, 15798784, 28447755. Pexels 13865773 also excluded
(legible "City of Sanford" sign = wrong place for Fort Myers/Lee County).

Reuse ID grep (~/workspace logs excl. fort-myers-astro) and MD5-vs-`public/images`
checks: **not applicable** — no candidate survived 100% pixel/spec review, so
there is no staged ID or file to check. IDs considered and rejected before that
gate are named per slot below.

Current slot files confirmed in `public/images/` at exact slot dimensions:
areas-permits.jpg 1280×720, contact-hero.jpg 850×638,
fort-myers-beach-enclosures.jpg 950×534, lehigh-acres-hero.jpg 880×660,
lehigh-acres-well.jpg 1474×663, north-fort-myers-hero.jpg 1035×776.

---

## 1. areas-permits — 1280×720 — restoration truck on a flooded street
**Verdict: NO CANDIDATE.**

- Existing frames (`qa/images/dl2/ANsiGdDGyT8-frames/`): f006 viewed at 100% —
  wrapped green/flame pickup in a **dry** driveway, dissolve-ghost overlay from
  the edit, no floodwater, no flooded street. f007: technician holding a tablet
  in frame + legible "SUNBELT RENTALS" branding. Prior findings: SERVPRO truck
  scene is dry/debris-covered, branded. All fail scene + people/branding.
- Pexels flooded-truck/street searches: black-and-white European flooded
  streets; Kolkata/Karachi/Mexico City/Buenos Aires flooding (wrong country);
  cars, rickshaws, pedestrians, aerials. "Red Fire Truck Navigating Flooded
  Street" (Pexels 34584636, portrait 3123×4684) is a fire truck, not a
  restoration truck — wrong vehicle, wrong aspect for 1280×720.
- Pexels Florida flood search surfaced 13865773 — already rejected (Sanford sign).
- Wikimedia Hurricane Ian / Fort Myers material: Florida National Guard
  road-clearing photos viewed — people, machinery, sand/debris, dry road; not a
  restoration truck on a flooded street. Commons "Effects of Hurricane Ian in
  Florida" (372 files) and Fort Myers Beach category (68 files) filename scans
  showed wreckage, power-restoration crews, mobile-home parks, signs, panoramas
  — no flooded-street restoration truck. Category page text fetch truncates
  before the file list, so the 372-file list could not be fully enumerated via
  browser.open; filename-targeted searches found nothing matching.

## 2. contact-hero — 850×638 — wrapped restoration truck, driveway, Florida home; NO legible branding/phone
**Verdict: NO CANDIDATE.**

- Existing `ANsiGdDGyT8` frames: technician in frame, SERVPRO trailer/logo,
  third-party phone nearby; findings state no truck-only moment exists. f006
  (above) is dissolve-ghosted with legible wrap graphics. Fails people +
  branding + quality.
- Pexels service-van/box-truck/driveway-truck searches (incl. "service van
  driveway house plumber truck parked home"): U-Haul/moving trucks (branded),
  vintage/camper/food trucks, snowy Toronto driveways (30731306, 30731308 —
  snow = not Florida), Japanese/urban delivery trucks, ordinary SUVs/pickups,
  a man inside a delivery van (6407376 — person), utility fleets in India /
  parking lots. No unbranded wrapped restoration truck in a Florida-home
  driveway exists in the results.

## 3. fort-myers-beach-enclosures — 950×534 — ground enclosure under elevated beach home, stilt columns, concrete slab
**Verdict: NO CANDIDATE.**

- Existing `COvfTSpnWrU` frames viewed: f009 elevated beach home exterior with a
  man on the stairs, ground level cluttered/open, no clean enclosure view;
  f026 ground-level slab + column but a man kneeling/sweeping centre-frame.
  Fails no-people.
- Pexels stilt-house results: Philippines/Borneo, Cape Cod/pier, riverside,
  scenic exteriors — no ground enclosure with slab. `"house on stilts" OR
  "elevated house" beach` site search: no results.
- Wikimedia US stilt-house / Florida candidates downloaded and viewed at 100%:
  elevated white Florida home on concrete stilts with vegetation blocking the
  ground level (no enclosure/slab visible); elevated house over water on timber
  stilts (no enclosure/slab); ruined stilt cottage over water at sunset (wrong
  scene); Seafarers Chapel — elevated building on open timber stilts, legible
  "SEAFARERS CHAPEL" sign, no enclosure, not a beach home. Fort Myers Beach
  Commons category (68 files): beach, panoramas, signs, parrots, sunsets, Ian
  aftermath — no enclosure-interior file.

## 4. lehigh-acres-hero — 880×660 — blue well pressure tank, copper pipes, concrete block wall
**Verdict: NO CANDIDATE.**

- Existing `9fTzXVIQDBY` f010 viewed: two blue tanks against block wall, but
  presenter seated centre-frame and "THE FAMILY Handyman" watermark bottom
  right. Clean close-ups in the set do not show tank-against-wall composition
  or are not watermark-free. Fails people + watermark.
- Pexels "pressure tank" search page: industrial tanks, brewery equipment,
  compressors, gas cylinders, gauges, water-treatment plants. Residential
  well-pump searches returned hand pumps in India/Bangladesh/Pakistan (people,
  wrong country), vintage pumps in France/Belgium, Akron Ohio basements with
  furnace/HVAC (no blue well tank against block wall). 4092030 appeared in
  results — on the rejected list, not considered.
- Wikimedia: `A Simple Well Water Control System.jpg` is 462×341 — too small
  for 880×660 without upscaling. `"well pressure tank" OR "pressure tank"
  residential blue` Commons search: no results.
- USGS public-domain domestic-well photo (1336×1431) viewed and rejected:
  pale-blue outdoor tank on dry golden California hillside, wire fence, legible
  "WELL-X-TROL" / "THE PUMP WORKS" labels, no block wall, no copper-pipe
  composition, not Florida-plausible. (Also outside the named Pexels/Wikimedia
  sources; not staged.)

## 5. lehigh-acres-well — 1474×663 — well head, steel cap, pressure-switch box, conduit, concrete pad, yard
**Verdict: NO CANDIDATE.**

- Wikimedia "well head": ancient puteals, oil/gas wellheads, offshore
  equipment, non-US tube wells. Nothing residential matching cap + switch +
  conduit + pad + yard.
- Pexels: no residential wellhead matching the spec (hand pumps, people,
  wrong countries — see slot 4).
- USGS candidates viewed and rejected: central-Texas well (1336×1002) is
  inside a plywood well house, not a yard, cap not clearly shown, clutter;
  Loudon, New Hampshire well (713×697) is a cap/casing in autumn grass/leaves —
  no switch, no conduit, no concrete pad, too small for 1474×663; California
  domestic well (above) has no concrete pad and wrong landscape. USGS is also
  outside the named sources; none staged.

## 6. north-fort-myers-hero — 1035×776 — opened rotten floor, exposed joists + insulation, manufactured home
**Verdict: NO CANDIDATE.**

- Existing `iCNdHRoCags` contact sheet reviewed frame by frame (64 frames):
  hero frames contain the kneeling man; the people-free opened-floor frames
  (f032, f034) are the same opened floor, same job, adjacent to f033 which is
  already used for `north-fort-myers-floor` on the same page — staging one for
  the hero would duplicate the subject on one page (different-image-per-slot
  rule). Source frames are also only 640×360; a 4:3 crop (480×360) upscaled to
  1035×776 is a 2.16× upscale — unacceptable quality.
- Pexels floor-joist/subfloor/crawl-space searches: finished wood floors,
  renovation rooms, ladders, painting supplies, workers building flooring in
  Vietnam, a home inspector at a crawl-space entrance (32497163 — person,
  exterior). No rotten opened manufactured-home floor.
- Wikimedia Joists category: historic ceiling joists, new construction,
  log-house floor systems, diagrams, non-US structures; rotten-joist result is
  a derelict UK farm building. Mobile/manufactured-home Commons searches:
  exteriors, hurricane/tree/tornado damage, parks — no interior opened-floor
  repair shot.

---

## Notes for parent
- These six scenes are the hardest of the set: branded-truck, well-equipment
  and opened-floor subjects essentially do not exist in Pexels/Wikimedia free
  stock at the required specificity, and every existing video frame carries
  people, branding, watermarks, dissolve ghosts, or is 640×360.
- Honest options: keep illustrations on these six, commission/own-photo shoot,
  or a licensed-stock purchase (outside this task's free-source scope). Do not
  force approximations — e.g. fire truck for restoration truck, snow driveway,
  California hillside well, or a same-page duplicate floor frame.
- Scratch evidence downloads live only under `/tmp/g5/` (not staged).
- Confirmation: no install, no `public/` or `src/` writes, no commit. Only
  writes were this manifest and the six empty slot directories under
  `qa/images/all-real-2026-12-15/group5/`. Pre-existing working-tree changes
  (burst-pipe etc.) were not touched.
