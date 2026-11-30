# FINDINGS — A-to-Z People Re-check (independent re-verification)

- **Repo:** `~/workspace/fort-myers-astro`, HEAD `9780c0a`
- **Date:** 2026-11-30
- **Auditor:** people-photos independent re-verification checker (read-only; no file was edited, moved, or deleted; nothing committed)
- **Scope:** every installed image in `public/images/*.jpg`

## Result — FAIL (blocker): 1 of 104 images shows a person

| | count |
|---|---|
| Images adjudicated | **104** |
| **PERSON (any person / any part of a person)** | **1** |
| CLEAN (no person at all) | **103** |

**Pass requires 0/104. This re-check does NOT pass.**

## The one miss (severity: BLOCKER)

### `slab-leak-signs.jpg` — PERSON — page: `/slab-leak/` (`src/pages/slab-leak.astro`)

- **What is visible:** a **black-gloved hand gripping the bottom of the digital moisture meter**, along the bottom edge of the frame on the right side, cut off by the frame edge. Thumb lobe on the left, finger mass on the right, fabric creases visible. The meter reads `006%` against a tile floor at a white baseboard.
- **How confirmed:** the dark mass at the bottom-right was ambiguous at first view, so it was re-examined with two enlarged crops (3x of the bottom-right corner, then 4x of the bottom 129 px). Both show a distinct gloved-hand form — a separate mass from the meter body (visible seam/shadow line between meter bottom and the mass), wider than the meter, with a thumb-shaped lobe and glove fabric folds — not part of the meter, not a shadow, not a case. The file's own live alt text independently describes exactly this: *"A gloved hand holding a digital moisture meter against a tile floor at the baseboard"* (`src/pages/slab-leak.astro:94`).
- **Rule applied:** the brief counts *any* part of a person — hand, arm, leg, foot — including a gloved hand. A partial gloved hand is a PERSON verdict.
- **Action needed:** replace or re-crop this image so no hand is visible (or obtain a clean frame of the meter alone) before the people-free gate can pass. This is the only miss; nothing else in the set needs to change on people grounds.

## Method (independent — no prior claim trusted)

1. Universe reconciled from disk, not from any prior report: **107** `.jpg` files in `public/images/` = **104 adjudicated + 3 `@2x` files excluded** (`hero@2x.jpg`, `crew-work@2x.jpg`, `leak-damage@2x.jpg`). The 3 `@2x` files were each viewed in full as a sameness check: all three show the identical scene as their base file (living room / moisture-meter illustration / stained-ceiling staircase) with no person — exclusion confirmed by pixels, not assumed. (Note: only `hero@2x` is exactly 2x the base dimensions; the other two are larger renders of the same scene, not exact 2x — same scene either way.)
2. Each of the 104 files was viewed individually at full size with `muse.read`, in 13 batches of 8, in alphabetical order. Verdicts were recorded from the pixels only.
3. Ledger alt text was **not** used as evidence. Where an alt claims a person, the pixels were decisive — in 8 cases the alt claims a person the installed pixels do **not** show (see §4); in the 1 PERSON case the pixels and the alt agree.
4. Ambiguous regions were re-examined with enlarged crops (kept in `/tmp`, not in the repo): `slab-leak-signs.jpg` bottom-right (3x + 4x), `flood-storm.jpg` doorway (4x), `terms-hero.jpg` building side (4x), `fort-myers-beach-hero.jpg` under-house area (3x).
5. Shadow rule applied as briefed: a diffuse wash with no person form is NOT a person; a recognisable person-shaped shadow/silhouette IS. No image contained a person-shaped shadow. Empty PPE (gloves with no hand inside) is an object, not a person part — see §3.
6. Page mapping was derived by grepping each filename across `src/` (see table; `hero.jpg` and `drying.jpg` are shared references — full lists in §6).

## Per-image inventory (104 rows)

| # | file | page(s) | verdict | what the viewed pixels show |
|---|---|---|---|---|
| 1 | about-guides.jpg | /about/ | CLEAN | Illustration: moisture meter + blue air mover against a stained wall. No person (alt claims a technician with a phone — not in the pixels). |
| 2 | about-hero.jpg | /about/ | CLEAN | Orange RIDGID air mover on a concrete floor. No person. |
| 3 | about-work.jpg | /about/ | CLEAN | Illustration: wet vacuum, green dehumidifier, drywall sheets, toolbox in a flood-cut room. No workers (alt claims two workers — not in the pixels). |
| 4 | ac-leak-ceiling.jpg | /ac-leak/ | CLEAN | Long water-stain streak on a white ceiling. No person. |
| 5 | ac-leak-hero.jpg | /ac-leak/ | CLEAN | Rust-stained condensate drain pan close-up. No hand (alt claims a hand touching the pan — not in this crop). |
| 6 | ac-leak-mapping.jpg | /ac-leak/ | CLEAN | Thermal camera screen, yellow/pink thermal image of a wall. Dark vertical shape at left is the camera body/door edge, not a person. |
| 7 | appliance-leak-drying.jpg | /appliance-leak/ | CLEAN | Illustration: white box fan in a living room. No hand (alt claims a hand carrying the fan — not in the pixels). |
| 8 | appliance-leak-hero.jpg | /appliance-leak/ | CLEAN | Illustration: washer + green tub of murky water + hose. No person. |
| 9 | appliance-leak-shutoff.jpg | /appliance-leak/ | CLEAN | Washer supply valve box, red/blue valves, black hoses, drain pan. No person. |
| 10 | areas-areas.jpg | /areas/ | CLEAN | Illustration: flooded house, palms, sandbags on the porch. No woman (alt claims a woman on the porch — not in the pixels). |
| 11 | areas-hero.jpg | /areas/ | CLEAN | Gutted room with flood-cut walls and a bathtub. Dark round object at the far right edge is equipment. No person. |
| 12 | areas-permits.jpg | /areas/ | CLEAN | Illustration: green restoration truck on a flooded residential street. No person. |
| 13 | bonita-springs-hero.jpg | /bonita-springs/ | CLEAN | Illustration: boarded house surrounded by floodwater. No person. |
| 14 | bonita-springs-river.jpg | /bonita-springs/ | CLEAN | Illustration: flooded street, two blue dumpsters floating. No woman in waders (alt claims one — not in the pixels). |
| 15 | bonita-springs-services.jpg | /bonita-springs/ | CLEAN | Illustration: living room being dried, sheeted furniture, blue air mover. No worker (alt claims a worker — not in the pixels). |
| 16 | burst-pipe-drying.jpg | /burst-pipe/ | CLEAN | Illustration: clear floor-drying mats + blue air movers in a kitchen. No man (alt claims a man laying out mats — not in the pixels). |
| 17 | burst-pipe-hero.jpg | /burst-pipe/ | CLEAN | Illustration: open sink cabinet, cracked pipe spraying water, wrench on the cabinet floor. No kneeling person (alt claims a person in overalls with the wrench — the wrench is there, the person is not). |
| 18 | burst-pipe-pipes.jpg | /burst-pipe/ | CLEAN | White PVC drain pipes with red PEX behind, in an opened ceiling. No person. |
| 19 | cabinets-box.jpg | /cabinets/ | CLEAN | Swollen brown particleboard edge under a vanity countertop, white cabinet door below. No person. |
| 20 | cabinets-drying.jpg | /cabinets/ | CLEAN | Bathroom vanity with doors open, black air mover on the floor, toilet, tub. No person. |
| 21 | cabinets-hero.jpg | /cabinets/ | CLEAN | Swollen brown MDF core exposed at a cabinet door edge, close-up. No person. |
| 22 | cape-coral-hero.jpg | /cape-coral/ | CLEAN | Square hole cut through tile flooring into a concrete slab, muddy water at the bottom. No person. |
| 23 | cape-coral-water.jpg | /cape-coral/ | CLEAN | Flooded drinking-water meter box in grass. No person. |
| 24 | cape-coral-zip.jpg | /cape-coral/ | CLEAN | Cape Coral canal with slab homes, lanais, docks, boat lifts. No figures. |
| 25 | cast-iron-pipe-camera.jpg | /cast-iron-pipe/ | CLEAN | Sewer-camera view looking down a dark cast-iron pipe. No person. |
| 26 | cast-iron-pipe-cleanup.jpg | /cast-iron-pipe/ | CLEAN | Illustration: flood-cut room, stacked drywall, white dehumidifier, yellow wet vacuum. No technician (alt claims one carrying drywall — not in the pixels). |
| 27 | cast-iron-pipe-hero.jpg | /cast-iron-pipe/ | CLEAN | Trench with a new white PVC elbow and an old cast-iron pipe stub. No person. |
| 28 | ceiling-leak-drying.jpg | /ceiling-leak/ | CLEAN | Blue air mover on a tile floor against a wall, cables, trash bin. No person. |
| 29 | ceiling-leak-hero.jpg | /ceiling-leak/ | CLEAN | Hole cut in a ceiling, pipes visible inside. No person. |
| 30 | ceiling-leak-sagging.jpg | /ceiling-leak/ | CLEAN | Illustration: sagging stained ceiling tile dripping into a bucket, ladder. No person. |
| 31 | commercial-arrival.jpg | /commercial/ | CLEAN | Illustration: hallway with containment plastic sheeting, fan, stacked boards. No person. |
| 32 | commercial-buildings.jpg | /commercial/ | CLEAN | Containment plastic sheeting taped over a doorway, bare wall, carpet. The plastic is translucent but no figure is behind it — light/shadow wash only, no person form. |
| 33 | commercial-hero.jpg | /commercial/ | CLEAN | Hallway with containment plastic and a tool cart. The black bag with a red strap is an equipment bag, not a person. |
| 34 | condo-leak-drying.jpg | /condo-leak/ | CLEAN | Blue LGR dehumidifier in a bathroom, toilet, tub. No person. |
| 35 | condo-leak-hero.jpg | /condo-leak/ | CLEAN | Water stain on a ceiling/wall. No person. |
| 36 | condo-leak-units.jpg | /condo-leak/ | CLEAN | Black pipe in an opened wall between studs. No person. |
| 37 | contact-areas.jpg | /contact/ | CLEAN | Flooded deck, lounge chair with cushions, small table. No person. |
| 38 | contact-hero.jpg | /contact/ | CLEAN | Illustration: pickup truck in front of a house. No person. |
| 39 | contact-ready.jpg | /contact/ | CLEAN | Illustration: dehumidifiers + air movers in an empty room, city view through windows. No person. |
| 40 | cost-hero.jpg | /cost/ | CLEAN | Two blue air movers, cables, a chair. No person. |
| 41 | cost-questions.jpg | /cost/ | CLEAN | Illustration: dehumidifier + yellow air mover in a water-damaged room. No person. |
| 42 | cost-sizes.jpg | /cost/ | CLEAN | Two blue air movers + a dehumidifier on a tile floor. No person. |
| 43 | crew-work.jpg | / (homepage) | CLEAN | Illustration: moisture meter on a stud reading 19.8% MC. No crew despite the filename. |
| 44 | disclaimer-hero.jpg | /disclaimer/ | CLEAN | Storm-damaged living room, pink insulation, furniture. Dark shape in the rear doorway is a ladder. No person. |
| 45 | disclaimer-questions.jpg | /disclaimer/ | CLEAN | Illustration: desk phone, tablet, notebook, plant by a window. No person. |
| 46 | disclaimer-safety.jpg | /disclaimer/ | CLEAN | Illustration: respirator + EMPTY yellow rubber gloves hanging on hooks (PPE objects, no hand inside), bucket, work light, flood-cut moldy wall. See §3. |
| 47 | drying-equipment.jpg | /drying/ | CLEAN | Dehumidifier, white cabinet, yellow cable. No person. |
| 48 | drying-hero.jpg | /drying/ | CLEAN | Air movers, drying mats, yellow hose on a wood floor. No person. |
| 49 | drying-moisture.jpg | /drying/ | CLEAN | Illustration: moisture meter + copper pipe at a baseboard. No person. |
| 50 | drying.jpg | / (homepage) + 11 service pages (§6) | CLEAN | Air movers, drying mats, hoses (wider crop of the same scene as drying-hero). No person. |
| 51 | estero-hero.jpg | /estero/ | CLEAN | Damaged ceiling, white bucket hanging to catch a drip. No person. |
| 52 | estero-pays.jpg | /estero/ | CLEAN | Illustration: opened wall, blue pipes, pink insulation. No person. |
| 53 | estero-season.jpg | /estero/ | CLEAN | Illustration: stained ceiling + moisture meter. No person. |
| 54 | first-hour-checklist-checklist.jpg | /first-hour-checklist/ | CLEAN | Blue air scrubber on a tile floor; chair legs/wheels at the frame edges only. No person. |
| 55 | first-hour-checklist-hero.jpg | /first-hour-checklist/ | CLEAN | Two shutoff valves on a green wall. No person. |
| 56 | first-hour-checklist-shutoff.jpg | /first-hour-checklist/ | CLEAN | Water-heater valve close-up. No person. |
| 57 | flood-cleanup-drying.jpg | /flood-cleanup/ | CLEAN | Illustration: flood-cut room, wet vacuum, dehumidifier. No person. |
| 58 | flood-cleanup-hero.jpg | /flood-cleanup/ | CLEAN | Illustration: blue submersible pump in a floor opening. No person. |
| 59 | flood-cleanup-reentry.jpg | /flood-cleanup/ | CLEAN | Illustration: damaged hallway, doormat. No person. |
| 60 | flood-storm.jpg | / (homepage) | CLEAN | House exterior, debris pile, fridge, truck. White wash at the doorway was zoom-checked at 4x: diffuse light on the wall, no head/body/limbs, no person form. |
| 61 | floors-drying.jpg | /floors/ | CLEAN | Illustration: yellow air mover + blue dehumidifier on a wood floor. No person. |
| 62 | floors-hero.jpg | /floors/ | CLEAN | Vinyl plank floor, trash can, shelf. Black shapes on the shelf are shoes/objects, no legs attached. No person. |
| 63 | floors-types.jpg | /floors/ | CLEAN | Wet wood floor, close-up. No person. |
| 64 | fort-myers-beach-enclosures.jpg | /fort-myers-beach/ | CLEAN | Illustration: stilt house on a beach. No person. |
| 65 | fort-myers-beach-hero.jpg | /fort-myers-beach/ | CLEAN | Stilt house, driveway, trees. Under-house dark area was zoom-checked at 3x: debris/furniture in shadow, no person form. |
| 66 | fort-myers-beach-reentry.jpg | /fort-myers-beach/ | CLEAN | Storm debris lot, discarded appliances. No person. |
| 67 | hero.jpg | / (homepage) + 33 pages (§6) | CLEAN | Living room, sectional sofa, ottoman, dining chairs. No person. |
| 68 | how-it-works-hero.jpg | /how-it-works/ | CLEAN | Dehumidifier plugged into a hallway outlet. No person. |
| 69 | how-it-works-readings.jpg | /how-it-works/ | CLEAN | Illustration: yellow moisture meter reading 8.0. No person. |
| 70 | how-it-works-steps.jpg | /how-it-works/ | CLEAN | Drying mats + yellow hoses + air mover. No person. |
| 71 | insurance-adjuster.jpg | /insurance/ | CLEAN | Illustration: black gauge / moisture-meter device on a plain background. No person. |
| 72 | insurance-coverage.jpg | /insurance/ | CLEAN | Pipe + standing water under a floor. Dark and blurry, but only pipe and water. No person. |
| 73 | insurance-hero.jpg | /insurance/ | CLEAN | Illustration: moisture meter with a gauge. No person. |
| 74 | leak-damage.jpg | / (homepage) | CLEAN | Water-stained ceiling, staircase, wall clock. No person. |
| 75 | lehigh-acres-hero.jpg | /lehigh-acres/ | CLEAN | Illustration: copper pipes + blue pressure tank. No person. |
| 76 | lehigh-acres-services.jpg | /lehigh-acres/ | CLEAN | Two orange air movers + blue dehumidifier in a hallway. No person. |
| 77 | lehigh-acres-well.jpg | /lehigh-acres/ | CLEAN | Illustration: pressure tank + pipes on a tile wall. No person. |
| 78 | mobile-home-drying.jpg | /mobile-home/ | CLEAN | Under-home crawlspace, pipes, plastic sheeting. Bright glare at centre, no person form. |
| 79 | mobile-home-hero.jpg | /mobile-home/ | CLEAN | Damaged subfloor room, pink insulation roll. No person. |
| 80 | mobile-home-layers.jpg | /mobile-home/ | CLEAN | Exposed floor joists + insulation. No person. |
| 81 | north-fort-myers-floor.jpg | /north-fort-myers/ | CLEAN | Damaged floor joists + insulation. No person. |
| 82 | north-fort-myers-hero.jpg | /north-fort-myers/ | CLEAN | Illustration: rotten floor, yellow drill. No person. |
| 83 | north-fort-myers-river.jpg | /north-fort-myers/ | CLEAN | Illustration: flooded street of small homes. No person. |
| 84 | privacy-policy-choices.jpg | /privacy-policy/ | CLEAN | Illustration: flooded house cutaway, sandbags at the door. No person. |
| 85 | privacy-policy-hero.jpg | /privacy-policy/ | CLEAN | Damaged bathroom, tub, toilet. No person. |
| 86 | privacy-policy-sharing.jpg | /privacy-policy/ | CLEAN | Illustration: breaker panel + toolbox; EMPTY orange work gloves on the lower shelf (PPE objects, no hand inside). See §3. |
| 87 | sewage-cleanup-containment.jpg | /sewage-cleanup/ | CLEAN | Illustration: doorway sealed with plastic sheeting, dehumidifier, bucket. No person. |
| 88 | sewage-cleanup-hero.jpg | /sewage-cleanup/ | CLEAN | Flooded basement, shelves, boxes. No person. |
| 89 | sewage-cleanup-safety.jpg | /sewage-cleanup/ | CLEAN | Illustration: moldy room, cleaning supplies, caution tape across a doorway. Dark doorway behind the tape, no person form. |
| 90 | slab-leak-drying.jpg | /slab-leak/ | CLEAN | Flood-cut wall, insulation, blue air scrubber. No person. |
| 91 | slab-leak-hero.jpg | /slab-leak/ | CLEAN | Hole in dirt/concrete, pipe/valve inside. Very dark, but only earth and pipe. No person. |
| 92 | **slab-leak-signs.jpg** | **/slab-leak/** | **PERSON** | **Black-gloved hand gripping the bottom of the digital moisture meter (006%), bottom edge right side, cut off by the frame. See the miss section above.** |
| 93 | terms-contact.jpg | /terms/ | CLEAN | Black underlayment + wood planks. No person. |
| 94 | terms-hero.jpg | /terms/ | CLEAN | Flooded street, red building. Dark shapes at the building side were zoom-checked at 4x: trash bins (one upright, one tipped). No person. |
| 95 | terms-use.jpg | /terms/ | CLEAN | Illustration: flooded room, blue hand pump, open floor hatch. No person. |
| 96 | vacant-home-drying.jpg | /vacant-home/ | CLEAN | Illustration: flood-cut room, vacuum, dehumidifier, air mover. No person. |
| 97 | vacant-home-hero.jpg | /vacant-home/ | CLEAN | Illustration: flooded living room, blue sofa, bookshelves. No person. |
| 98 | vacant-home-rooms.jpg | /vacant-home/ | CLEAN | Illustration: dollhouse cutaway (bedroom/kitchen/bath); clipboard outside the door. No person. |
| 99 | water-heater-leak-drying.jpg | /water-heater-leak/ | CLEAN | White dehumidifier on carpet. No person. |
| 100 | water-heater-leak-hero.jpg | /water-heater-leak/ | CLEAN | Water heater, pipes, rusty water on the floor. No person. |
| 101 | water-heater-leak-locations.jpg | /water-heater-leak/ | CLEAN | Utility sink, water heater, HVAC unit. Dark rectangle on the heater is a label. No person. |
| 102 | water-removal-equipment.jpg | /water-removal/ | CLEAN | Illustration: extractor in a flooded hallway. No person. |
| 103 | water-removal-hero.jpg | /water-removal/ | CLEAN | Illustration: flooded commercial room, wet vacuum, fallen ceiling tiles. No person. |
| 104 | water-removal-surge.jpg | /water-removal/ | CLEAN | Illustration: flooded street, submerged cars, sandbags. No person. |

## 3. Borderline adjudications (all CLEAN — reasoning recorded)

- **`disclaimer-safety.jpg`** — a pair of yellow rubber gloves hangs on wall hooks (top right), plus a respirator mask. The gloves are flat, empty PPE objects: no wrist, arm, or hand inside them, no skin, no fingers gripping anything. An empty glove is not a person's hand. CLEAN.
- **`privacy-policy-sharing.jpg`** — a pair of orange work gloves lies on the lower shelf of a workbench (bottom right). Same reasoning: empty PPE objects, no hand inside. CLEAN.
- **`flood-storm.jpg`** — a bright white wash at the house doorway (right-centre). Re-examined at 4x: diffuse light on the wall/door, no head, no torso, no limbs, no person form. Per the brief's shadow rule, a diffuse wash with no person form is NOT a person. CLEAN.
- **`fort-myers-beach-hero.jpg`** — dark shapes under the stilt house. Re-examined at 3x: amorphous debris/furniture in shadow, no head/limbs, no person form. CLEAN.
- **`terms-hero.jpg`** — dark shapes beside the red building. Re-examined at 4x: trash bins, one upright and one tipped over. CLEAN.
- **`commercial-buildings.jpg`** — translucent containment plastic with a light/shadow wash behind it. No figure, no person form. CLEAN.
- **`slab-leak-hero.jpg` / `insurance-coverage.jpg` / `mobile-home-drying.jpg`** — very dark or blurry frames, but the only content is earth/pipe, pipe/water, and crawlspace/pipes/plastic respectively. No person form in any of them. CLEAN.
- **`floors-hero.jpg`** — black shapes on a shelf are shoes/objects with no legs attached. CLEAN.
- **`first-hour-checklist-checklist.jpg`** — chair legs and caster wheels at the frame edges only; no feet or legs. CLEAN.

## 4. Data-quality note (not people misses): ledger alt text vs installed pixels

In 8 cases the ledger alt text (and, where checked, the live alt) describes a person who is **not** in the installed pixels — the alt appears to describe the source video moment or the intended scene, not the installed crop/illustration. These are alt-accuracy issues, not people misses; all 8 images are CLEAN on pixels:

| file | alt claims | pixels actually show |
|---|---|---|
| about-guides.jpg | technician holding a phone showing a moisture-meter photo | illustration: meter + air mover, no technician, no phone |
| about-work.jpg | two workers with wet vacuum + dehumidifier | illustration: vacuum + dehumidifier + drywall, no workers |
| ac-leak-hero.jpg | a hand touching a rust-stained drain pan | drain pan close-up, no hand |
| appliance-leak-drying.jpg | a hand carrying a box fan | illustration: fan in a living room, no hand |
| areas-areas.jpg | a woman standing on a flooded porch | illustration: flooded house + sandbags, no woman |
| bonita-springs-river.jpg | a woman in waders photographing a flooded street | illustration: flooded street + dumpsters, no woman |
| bonita-springs-services.jpg | a living room being dried with a worker | illustration: room + air mover, no worker |
| burst-pipe-drying.jpg | a man laying out drying mats | illustration: mats + air movers, no man |
| burst-pipe-hero.jpg | a person bent over under a sink with spraying water | illustration: sink cabinet + spraying pipe + wrench, no person |
| cast-iron-pipe-cleanup.jpg | a technician carrying drywall | illustration: drywall stacks + equipment, no technician |

(10 rows — the same pattern. Worth correcting the alts separately; it does not change any people verdict.)

Conversely, the 1 PERSON verdict (`slab-leak-signs.jpg`) is a case where the alt is accurate and the pixels confirm it.

## 5. Universe reconciliation

- `.jpg` files on disk in `public/images/`: **107**
- Excluded `@2x` files (each viewed; same scene as base, no person): **3** — `hero@2x.jpg` (990x742), `crew-work@2x.jpg` (1400x780), `leak-damage@2x.jpg` (1920x1080)
- Adjudicated: **104** = 100 ledger rows (`qa/images/ledger-round2.md`) + 4 homepage files not in the ledger (`hero.jpg`, `crew-work.jpg`, `leak-damage.jpg`, `flood-storm.jpg`)
- Totals: **1 PERSON, 103 CLEAN. Result 1/104 — FAIL (blocker).**

## 6. Shared-reference page lists (from `grep` across `src/`)

- **`drying.jpg`** — homepage `/` plus: `/ceiling-leak/`, `/appliance-leak/`, `/burst-pipe/`, `/cabinets/`, `/condo-leak/`, `/flood-cleanup/`, `/floors/`, `/mobile-home/`, `/slab-leak/`, `/vacant-home/`, `/water-heater-leak/` (12 pages total).
- **`hero.jpg`** — homepage `/` plus 33 pages: `/water-removal/`, `/drying/`, `/sewage-cleanup/`, `/ac-leak/`, `/ceiling-leak/`, `/about/`, `/appliance-leak/`, `/areas/`, `/bonita-springs/`, `/burst-pipe/`, `/cabinets/`, `/cape-coral/`, `/cast-iron-pipe/`, `/commercial/`, `/condo-leak/`, `/contact/`, `/cost/`, `/disclaimer/`, `/estero/`, `/first-hour-checklist/`, `/flood-cleanup/`, `/floors/`, `/fort-myers-beach/`, `/how-it-works/`, `/insurance/`, `/lehigh-acres/`, `/mobile-home/`, `/north-fort-myers/`, `/privacy-policy/`, `/slab-leak/`, `/terms/`, `/vacant-home/`, `/water-heater-leak/` (34 pages total — shared/OG reference).
- Every other image is referenced by exactly the one page shown in the table.

## 7. What is needed to pass

Replace or re-crop **`slab-leak-signs.jpg`** (`/slab-leak/`) so that no hand — gloved or otherwise — is visible in the frame, then re-run this people check on the replacement file. No other image requires any people-related change. Nothing was committed by this audit.
