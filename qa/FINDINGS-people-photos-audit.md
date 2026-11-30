# FINDINGS — People-Photos Audit (Fort Myers Astro)

**Date:** 2026-11-30 ~13:0x PKT
**Auditor:** people-photos audit coordinator (subagent)
**Rule restated by the owner 2026-11-30 ~12:59 PKT (his words):** "Ur sunao roka tha kye men women ki photo na lgnaaa" + "Tu nye ya fortmyers pr lagyei hye" — he had forbidden photos of men/women, and they are on the Fort Myers site anyway.
**Scope:** AUDIT ONLY — read-only. NO page, image, or CSS file was changed.
**Local HEAD at audit time:** 812fe88 (= live main). Live site: fortmyerswaterdamagerestoration.us.

## Method

- Viewed EVERY installed image at 100% viewed pixels, one file at a time (104 files, 13 batches of 8).
- Universe: the 100 rows of `qa/images/ledger-round2.md` PLUS 4 homepage images that are live on the site but NOT in the ledger (`hero.jpg`, `crew-work.jpg`, `leak-damage.jpg`, `flood-storm.jpg`). The 3 `@2x` files (`hero@2x.jpg`, `crew-work@2x.jpg`, `leak-damage@2x.jpg`) are 2x copies of the same pixels — not counted separately.
- The ledger's alt text was used ONLY as a prior, never as proof. Alt-grep (singular + plural forms) would have found 45 of the 57 people images; **12 people images are alt-silent** (see §5) and **1 alt mentions a person the installed crop excludes** (see §5). Viewed pixels decide.
- Categories: (a) FULL PERSON, face visible. (b) PERSON FROM BEHIND/SIDE, face NOT visible. (c) PARTIAL PERSON ONLY (hand, arm, leg, foot, shadow — no full body, no face).

## Counts

| | Count |
|---|---|
| (a) Full person, face visible | **18** |
| (b) Person from behind/side, face NOT visible | **22** |
| (c) Partial person only | **17** |
| **TOTAL showing any person** | **57 of 104** |
| Clean (no person at all) | **47 of 104** |
| **TOTAL viewed** | **104** |

- Of the 57 people images: **46 are real photos** (YouTube frames) and **11 are illustrations**.
- Of the 14 illustrations on the site: 11 show a person, 3 are clean (`appliance-leak-hero`, `areas-permits`, `bonita-springs-hero`).
- **29 of 34 pages** have at least one people image. The 5 pages with NO people image: `/condo-leak/`, `/mobile-home/`, `/slab-leak/`, `/water-heater-leak/`, `/cabinets/`.
- **17 of 35 hero slots** show a person (homepage hero is clean).

## (a) FULL PERSON, face visible — 18

| # | File | Page | Type | What person is visible |
|---|---|---|---|---|
| 1 | areas-areas.jpg | /areas/ | photo | Woman on a flooded porch, full upper body, face visible (hand to her face, cap on) |
| 2 | burst-pipe-drying.jpg | /burst-pipe/ | photo | Man kneeling laying out clear floor drying mats, face visible in 3/4 view |
| 3 | contact-hero.jpg | /contact/ | photo | Man walking beside the SERVPRO-wrapped truck, face visible |
| 4 | contact-ready.jpg | /contact/ | photo | Man facing the camera talking, face clearly visible, RCR "RUMSEY" shirt |
| 5 | disclaimer-questions.jpg | /disclaimer/ | photo | TWO people: man at a desk on the phone (face visible, glasses) + older woman on the phone with a tablet (face clearly visible) |
| 6 | disclaimer-safety.jpg | /disclaimer/ | photo | Woman in white protective suit + respirator + goggles, face visible in profile (PPE covers eyes/nose/mouth) — borderline call, see §6 |
| 7 | estero-pays.jpg | /estero/ | photo | Man in hi-vis yellow shirt + cap beside the opened wall, face visible in profile |
| 8 | estero-season.jpg | /estero/ | photo | Older man with white hair + glasses pressing a moisture meter to the ceiling, face visible in profile |
| 9 | flood-cleanup-reentry.jpg | /flood-cleanup/ | photo | Man in blue protective suit + full-face respirator, close-up, eyes/upper face visible (respirator covers nose/mouth). Alt mismatch: alt says "entering a home" but the crop is a close-up of his face/shoulders — no home entry visible |
| 10 | floors-drying.jpg | /floors/ | photo | Man kneeling beside the yellow air mover, face visible looking down. (A child's pink doll/toy lies on the floor at left — a toy, NOT a person; no child visible) |
| 11 | fort-myers-beach-reentry.jpg | /fort-myers-beach/ | photo | Man in white shirt + respirator + red ear protection, eyes/upper face visible (mask covers nose/mouth) |
| 12 | how-it-works-hero.jpg | /how-it-works/ | photo | Technician crouching at a hallway wall, face visible, RCR cap + hi-vis shirt |
| 13 | north-fort-myers-hero.jpg | /north-fort-myers/ | photo | Man kneeling beside the opened rotten floor section, face visible in profile, camo cap |
| 14 | terms-use.jpg | /terms/ | photo | Man standing in a doorway holding a pump tool, face visible (glasses, grey beard) |
| 15 | vacant-home-hero.jpg | /vacant-home/ | photo | Man standing in a muddy living room, face visible (glasses, beard) |
| 16 | ceiling-leak-sagging.jpg | /ceiling-leak/ | photo | Man at bottom-right with cap + ear protection + white respirator, eyes visible (mask covers nose/mouth) — LEDGER-SILENT (alt mentions no person) |
| 17 | lehigh-acres-hero.jpg | /lehigh-acres/ | photo | Man in a blue shirt beside the well pressure tank, face visible in profile — LEDGER-SILENT (alt mentions no person) |
| 18 | vacant-home-rooms.jpg | /vacant-home/ | ILLUSTRATION | Man in hi-vis vest + cap holding a flashlight, full figure, face visible in side profile — LEDGER-SILENT (alt mentions no person) |

## (b) PERSON FROM BEHIND/SIDE, face NOT visible — 22

| # | File | Page | Type | What person is visible |
|---|---|---|---|---|
| 1 | bonita-springs-river.jpg | /bonita-springs/ | ILLUSTRATION | Woman in waders from behind, cap + ponytail, camera up, two blue dumpsters |
| 2 | bonita-springs-services.jpg | /bonita-springs/ | photo | Man crouching at right, back of head, face not visible |
| 3 | burst-pipe-hero.jpg | /burst-pipe/ | ILLUSTRATION | Person in overalls kneeling under a bathroom sink cabinet, head bowed, face not visible |
| 4 | cast-iron-pipe-cleanup.jpg | /cast-iron-pipe/ | ILLUSTRATION | Technician carrying flood-cut drywall, cap, back/side, face not visible |
| 5 | commercial-arrival.jpg | /commercial/ | photo | Man bent over cutting drywall, head down, cap, face not visible |
| 6 | cost-questions.jpg | /cost/ | photo | Man from the waist down + arms/hands adjusting a yellow air mover, head out of frame — borderline call, see §6 |
| 7 | fort-myers-beach-enclosures.jpg | /fort-myers-beach/ | photo | Man kneeling sweeping, head bowed, cap, face not visible |
| 8 | fort-myers-beach-hero.jpg | /fort-myers-beach/ | photo | Distant worker in the yard carrying a white panel, face not visible |
| 9 | north-fort-myers-river.jpg | /north-fort-myers/ | photo | Man wading knee-deep in floodwater, seen from behind |
| 10 | privacy-policy-choices.jpg | /privacy-policy/ | ILLUSTRATION | Couple (man + woman) in waders standing in floodwater, seen from behind |
| 11 | privacy-policy-hero.jpg | /privacy-policy/ | photo | Worker in white protective suit + mask removing a bathroom vanity, head bowed, face not visible |
| 12 | sewage-cleanup-containment.jpg | /sewage-cleanup/ | photo | Woman (red hair in a ponytail) in white protective suit + respirator + yellow gloves taping plastic sheeting, head bowed, face not visible |
| 13 | sewage-cleanup-safety.jpg | /sewage-cleanup/ | photo | Technician in white protective suit seen from behind, back of head |
| 14 | sewage-cleanup-hero.jpg | /sewage-cleanup/ | photo | TWO technicians in white protective suits + respirators, heads down, faces not visible |
| 15 | vacant-home-drying.jpg | /vacant-home/ | ILLUSTRATION | Worker crouching with a wet vacuum, helmet + hi-vis vest, head bowed, face not visible |
| 16 | water-removal-surge.jpg | /water-removal/ | ILLUSTRATION | TWO people wading knee-deep in floodwater, seen from behind, hoods/hats, no faces |
| 17 | about-work.jpg | /about/ | ILLUSTRATION | TWO workers from behind/side, caps, faces not visible |
| 18 | flood-cleanup-drying.jpg | /flood-cleanup/ | ILLUSTRATION | TWO workers from behind, hard hats + hi-vis vests, faces not visible |
| 19 | privacy-policy-sharing.jpg | /privacy-policy/ | ILLUSTRATION | TWO technicians at an electrical panel from behind, hard hats, faces not visible |
| 20 | water-removal-equipment.jpg | /water-removal/ | ILLUSTRATION | Technician from behind guiding the carpet extractor, cap + tool belt, face not visible — ALT-SILENT (alt describes only the extractor) |
| 21 | disclaimer-hero.jpg | /disclaimer/ | photo | Man bent over in the damaged room, cap + white mask, head bowed, face not visible — LEDGER-SILENT (alt mentions no person) |
| 22 | water-removal-hero.jpg | /water-removal/ | photo | Person (torso + legs) holding a vacuum hose, head cropped out of frame — LEDGER-SILENT (alt mentions no person) |

## (c) PARTIAL PERSON ONLY — 17

| # | File | Page | Type | What person is visible |
|---|---|---|---|---|
| 1 | about-guides.jpg | /about/ | photo | Hands + forearm (hi-vis sleeve) holding a phone; the phone screen itself shows another hand holding a moisture meter |
| 2 | ac-leak-hero.jpg | /ac-leak/ | photo | Two fingertips at the bottom-right edge |
| 3 | appliance-leak-drying.jpg | /appliance-leak/ | photo | Hand + forearm (orange wristband) carrying a white box fan |
| 4 | drying-moisture.jpg | /drying/ | photo | Hand + forearm holding a moisture meter against a wall |
| 5 | first-hour-checklist-hero.jpg | /first-hour-checklist/ | photo | Hand turning a blue washer supply valve |
| 6 | first-hour-checklist-shutoff.jpg | /first-hour-checklist/ | photo | TWO hands working on the brass drain valve |
| 7 | how-it-works-readings.jpg | /how-it-works/ | photo | Hand holding the pin moisture meter + the out-of-focus back of an older man's head at the right edge — borderline call, see §6 |
| 8 | insurance-adjuster.jpg | /insurance/ | photo | Hand holding the analog moisture meter |
| 9 | insurance-hero.jpg | /insurance/ | photo | Hand holding the analog moisture meter |
| 10 | lehigh-acres-well.jpg | /lehigh-acres/ | photo | Hand turning a valve on the well pressure tank |
| 11 | crew-work.jpg | homepage | photo | ONE gloved hand (dark blue glove) holding a Delmhorst moisture meter against a wood stud |
| 12 | cape-coral-hero.jpg | /cape-coral/ | photo | The photographer's TWO FEET (dark shoe covers) at the bottom edge — LEDGER-SILENT (alt mentions no person) |
| 13 | commercial-hero.jpg | /commercial/ | photo | Hand + forearm (watch) pointing at a doorway — LEDGER-SILENT (alt mentions no person) |
| 14 | flood-cleanup-hero.jpg | /flood-cleanup/ | photo | Legs + muddy work boots (knees down) beside the blue pump — LEDGER-SILENT (alt mentions no person) |
| 15 | floors-types.jpg | /floors/ | photo | ONE grey sneaker (foot) at the right edge — LEDGER-SILENT (alt mentions no person) |
| 16 | how-it-works-steps.jpg | /how-it-works/ | photo | Legs + brown work boots + clasped hands at the left edge — LEDGER-SILENT (alt mentions no person) |
| 17 | north-fort-myers-floor.jpg | /north-fort-myers/ | photo | Hand + forearm gripping a wood beam + a blue-jean knee at the top edge — LEDGER-SILENT (alt mentions no person) |

## Clean — no person at all — 47

`slab-leak-signs.jpg` (see §5 — alt mentions a hand the crop excludes), `hero.jpg`, `leak-damage.jpg`, `flood-storm.jpg`, `drying.jpg`, `about-hero.jpg`, `ac-leak-ceiling.jpg`, `ac-leak-mapping.jpg`, `appliance-leak-hero.jpg` (illus), `appliance-leak-shutoff.jpg`, `areas-hero.jpg`, `areas-permits.jpg` (illus), `bonita-springs-hero.jpg` (illus), `burst-pipe-pipes.jpg`, `cabinets-box.jpg`, `cabinets-drying.jpg`, `cabinets-hero.jpg`, `cape-coral-water.jpg`, `cape-coral-zip.jpg`, `cast-iron-pipe-camera.jpg`, `cast-iron-pipe-hero.jpg`, `ceiling-leak-drying.jpg`, `ceiling-leak-hero.jpg`, `commercial-buildings.jpg`, `condo-leak-drying.jpg`, `condo-leak-hero.jpg`, `condo-leak-units.jpg`, `contact-areas.jpg`, `cost-hero.jpg`, `cost-sizes.jpg`, `drying-equipment.jpg`, `drying-hero.jpg`, `estero-hero.jpg`, `first-hour-checklist-checklist.jpg`, `floors-hero.jpg`, `insurance-coverage.jpg`, `lehigh-acres-services.jpg`, `mobile-home-drying.jpg`, `mobile-home-hero.jpg`, `mobile-home-layers.jpg`, `slab-leak-drying.jpg`, `slab-leak-hero.jpg`, `terms-contact.jpg`, `terms-hero.jpg`, `water-heater-leak-drying.jpg`, `water-heater-leak-hero.jpg`, `water-heater-leak-locations.jpg`.

## §5 Ledger vs pixels — the discrepancies that prove alt text is not a people detector

- **12 people images are alt-silent** (alt mentions no person, pixels show one): `ceiling-leak-sagging` (a), `lehigh-acres-hero` (a), `vacant-home-rooms` (a, illus), `disclaimer-hero` (b), `water-removal-hero` (b), `water-removal-equipment` (b, illus), `cape-coral-hero` (c, feet), `commercial-hero` (c, hand), `flood-cleanup-hero` (c, legs/boots), `floors-types` (c, shoe), `how-it-works-steps` (c, legs/hands), `north-fort-myers-floor` (c, hand/knee).
- **1 alt mentions a person the installed crop excludes:** `slab-leak-signs.jpg` — alt says "A gloved hand holding a digital moisture meter", but the installed 1100x529 crop shows the meter alone against the tile floor; no hand is visible (a tiny dark shape at the bottom-right edge is not identifiable as a hand). Counted CLEAN.
- **1 alt mismatch (not a people-count issue, but the fix round must correct it):** `flood-cleanup-reentry.jpg` — alt says "entering a home" but the installed crop is a close-up selfie of the man's face/shoulders; no home entry is visible. The replacement image's alt must describe what the new pixels show.

## §6 Borderline calls (recorded so the fix round can re-check them)

- `disclaimer-safety.jpg` → (a): face visible in profile, but respirator + goggles cover eyes/nose/mouth. Counted (a) because the face is plainly a woman's face in profile, not hidden.
- `flood-cleanup-reentry.jpg`, `fort-myers-beach-reentry.jpg`, `ceiling-leak-sagging.jpg` → (a): eyes/upper face visible, respirator/mask covers nose/mouth. Counted (a) for the same reason.
- `cost-questions.jpg` → (b): torso + both arms + legs visible, head out of frame. Counted (b) ("body without a visible face"), not (c), because most of the body is in frame.
- `how-it-works-readings.jpg` → (c): one hand is the main person element; the back of an older man's head is only a sliver at the right edge, out of focus. Counted (c).
- `slab-leak-signs.jpg` → CLEAN: see §5.
- `floors-drying.jpg`: a child's pink doll/toy lies on the floor — a toy, NOT a person. Not counted.

## §7 Page impact

Pages with at least one people image (29): home (1), water-removal (3), drying (1), sewage-cleanup (3), ac-leak (1), ceiling-leak (1), cast-iron-pipe (1), vacant-home (3), burst-pipe (2), flood-cleanup (3), appliance-leak (1), floors (2), commercial (2), first-hour-checklist (2), cost (1), insurance (2), cape-coral (1), lehigh-acres (2), north-fort-myers (3), fort-myers-beach (3), estero (2), bonita-springs (2), areas (1), how-it-works (3), about (2), contact (2), privacy-policy (3), terms (1), disclaimer (3).
Pages with NO people image (5): condo-leak, mobile-home, slab-leak, water-heater-leak, cabinets.
Heroes showing a person (17 of 35): ac-leak (c), burst-pipe (b, illus), cape-coral (c), commercial (c), contact (a), disclaimer (b), first-hour-checklist (c), flood-cleanup (c), fort-myers-beach (b), how-it-works (a), insurance (c), lehigh-acres (a), north-fort-myers (a), privacy-policy (b), sewage-cleanup (b), vacant-home (a), water-removal (b).

## §8 Recommended fix approach (for the fix round — NOT done here)

Priority order: (a) first, then (b), then (c). The owner's rule is "no men/women photos" — a person from behind (b) is still a man/woman in the photo, so (b) must also go; (c) is a piece of a person, no face and no identifiable person — fix it too for a clean sweep, but it can be the second wave.

- **(a) Face visible (18, 17 photos + 1 illustration):** the person is usually centre-frame, so re-cropping the same frame will not remove them. Per slot: (1) find a no-people frame from the SAME video (the ledger has the video ID + timestamp per slot — scrub nearby in the same scene); (2) if that video has no good no-people frame, hunt a different video of the same scene; (3) if no real frame exists, generate a no-people 3D illustration of the same equipment/scene (per the owner's illustration order). For the 1 illustration (`vacant-home-rooms`): regenerate the same cutaway scene with no person in it.
- **(b) Face not visible (22, 12 photos + 10 illustrations):** same ladder as (a). Re-crop is possible only where the person sits at an edge (e.g. `bonita-springs-services` — the man is at the right third; a left-side crop could keep the room + air mover, subject to the slot ratio). The 10 illustrations are the easiest fixes: regenerate the same scene with no person (the illustration prompt already exists in the round findings).
- **(c) Partial only (17, all photos):** most partials sit at a frame EDGE and are re-croppable in principle — `ac-leak-hero` (fingertips, bottom-right), `cape-coral-hero` (feet, bottom edge), `floors-types` (shoe, right edge), `commercial-hero` (hand, left edge), `how-it-works-steps` (legs/hands, left edge), `north-fort-myers-floor` (hand/knee, top edge), `flood-cleanup-hero` (legs/boots, right edge) — subject to the slot ratio. The hand-on-meter/valve shots (`insurance-hero`, `insurance-adjuster`, `drying-moisture`, `how-it-works-readings`, `lehigh-acres-well`, `first-hour-checklist-hero`, `first-hour-checklist-shutoff`, `appliance-leak-drying`, `about-guides`, `crew-work`) cannot be re-cropped without losing the meter/valve itself — those need a no-people frame (meter/valve alone) from the same video or a new frame.
- **General fix process (same as the full-res pass):** cloud-browser re-capture from the ledger's video ID + timestamp (or the nearest no-people frame in the same scene) → install with the same QA (viewed pixels at 100%, reuse net md5 + aHash vs the 99 PHP images on fresh disk reads, alt + width/height from the new file's REAL px, EXIF ImageDescription only, no GPS/XMP) → page verifier exit 0 → commit locally. Illustrations: regenerate with the same prompt minus the person, same QA.
- **Alt text:** most (a)/(b) alts name the person ("A man…", "A woman…", "Two technicians…") — every replacement image needs its alt rewritten to describe what the new pixels show. The 12 alt-silent slots need no alt change on that account, but their alts must still be checked against the replacement.
- **NEVER leave a slot empty** (the owner's NO-EMPTY-SLOT rule still stands): every replacement must be installed before the old file is removed from the page. If a slot has no replacement yet, the old file stays until one exists — the fix round must not empty slots.
- **Push:** the fix is a content change — it goes live ONLY on the owner's word + a valid in-window token, like every other push.

## What was NOT done

- No page, image, or CSS file was edited. No file was installed, removed, or renamed.
- No replacement frames were captured and no illustrations were generated — this audit only inventories what is there.
- The design-fix coordinator (hero/footer/images + About cards + mobile call button + eyebrow cut) is running in parallel in the parent chat; this audit did not touch its files.
