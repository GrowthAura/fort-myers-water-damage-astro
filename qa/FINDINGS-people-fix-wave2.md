# People-fix WAVE 2 — findings (2026-11-30)

Scope: the remaining 16 (c) partial-person slots from the people-photos audit
(`qa/FINDINGS-people-photos-audit.md` — 57 slots total, 41 fixed in wave 1,
`qa/FINDINGS-people-fix-wave1.md`) + the 38 pending alt rewrites from
`qa/people-fix-alt-queue.md`. Base HEAD 90261cb (design round + wave 1 + links
merge, all green). Local only — NOT pushed; a live push waits on the owner's
word + token.

**Result: 16/16 slots replaced, 0 still open. Alt rewrites applied: 38 (queue)
+ 1 crew-work + 11 newframes + 1 recrop = 51 in wave 2.**
Every replacement: viewed at 100% by the coordinator, exact pixel dims of the
old file, same filename, reuse net (md5 + aHash vs the 99 PHP images, fresh
disk reads) 0 exact matches, EXIF ImageDescription
`fortmyerswaterdamagerestoration.us` only, no GPS, no XMP. No slot ever left
empty.

## 1. Wave 2B — 38 alt rewrites (commit 8249b9b)

- Script `qa/apply-alt-queue-wave2.py` parses both tables in
  `qa/people-fix-alt-queue.md`. 40 rows parsed; 2 skipped (about-work.jpg +
  about-guides.jpg — their new alts were already applied in wave 1, verified
  present in about.astro); 38 applied, each old alt found exactly once in
  exactly one page file, 0 missing, 0 ambiguous.
- 21 page files changed (38 insertions / 38 deletions). Queue file marked
  applied. Build 34 pages exit 0; all 21 affected page verifiers + header:
  FAILURES: none.

## 2. Wave 2A — crew-work, homepage body slot (commit e568710)

- Old: one gloved hand (dark blue glove) holding a Delmhorst moisture meter
  against a wood stud. Source video Flood & Fire J6plwSo-KGw t=0:28.
- The same-shoot alternate `qa/images/candidates/crew-work-alt.jpg`
  (1920x800) was REJECTED by viewing — a full man (torso + arms, navy shirt)
  pushing a DriEaz dehumidifier cart.
- New: flat-3D illustration (1920x1280 source): black and yellow pin moisture
  meter against a vertical wood stud in a gutted room, display "19.8% MC",
  NO hand, NO person. Centre-cropped to 1132:631, LANCZOS to 1132x631 +
  1400x780 (@2x). Viewed at 100%. Reuse net clean (0 exact md5, nearest
  aHash 20).
- GPS: verified exact on crew-work.jpg (lat 26.62038055 N, lon 81.84318055 W);
  crew-work@2x.jpg ImageDescription-only (the 5-image geo-tag budget:
  hero, crew-work, leak-damage, flood-storm geo-tagged; @2x files name-only).
- Alt updated in index.astro: old "Technician's gloved hand pressing a
  Delmhorst moisture meter against a wet wood stud, reading 19.8 percent
  moisture" → new "Illustration of a moisture meter against a wet wood stud,
  reading 19.8 percent moisture" (drops the Delmhorst brand — the illustration
  shows no brand). verify-homepage.py: FAILURES: none.
- Homepage hero is CLEAN — not touched.

## 3. Wave 2A — 11 new frames + illustrations (commit c93a1a3)

Child agent cefb4c60 staged all 11; coordinator verified every staged file
at 100% first-hand, dims exact, EXIF clean, md5 vs public/images clean,
reuse net re-run by the coordinator: 0 exact md5, exit 0. Manifest
`qa/images/stage-people-fix-wave2/manifest-newframes.json`; raw illustration
sources in `qa/images/stage-people-fix-wave2/illus-raw/` (committed with the
final wave-2 commit).

### 3.1 Real frames (4)

| Slot | Source | Notes |
|---|---|---|
| commercial-hero | CtNsrCV_R3k f007 | Office hallway, plastic containment taped over doorway. Rejected: f001 text banner, f002 fingertip, f004 caption+emoji, f006 full person. Disclosure: partial "DEWALT" tool-bag branding at right edge — a physical object in the scene, not added. |
| north-fort-myers-floor | iCNdHRoCags f033 | Opened floor, soaked yellow insulation, rotten decking, new joist. Rejected f031 (hand at left edge). |
| first-hour-checklist-hero | 4fD6fy2PNM0 f001 | Two blue washer valves, no hand. Slightly soft at 100% from 1.96x upscale; acceptable at ~363px display. |
| first-hour-checklist-shutoff | 7-cCcYviJqQ f010 | Brass drain valve closeup, no hands. |

### 3.2 Illustrations, flat-3D, 1920x1280 source, centre-crop to slot ratio, LANCZOS to exact dims (7)

| Slot | Why no real frame |
|---|---|
| flood-cleanup-hero | Only pump frame in DZI6TnF-fK4 has legs/boots. |
| insurance-hero | Every meter frame in uSr-cdld2Sc shows a hand. |
| insurance-adjuster | Same video; large-slot preference for the adjuster. |
| drying-moisture | Only hand-free meter frame f021 shows the meter on the floor, no pipe/hole; the @~192s frame is blurry + has a hand. |
| how-it-works-readings | Only meter frame @65s has a hand + back of head; display reads "8.0". |
| lehigh-acres-well | Only valve frame @125s has a hand; every frame carries a Handyman watermark. |
| appliance-leak-drying | Only fan frame f028 @~270s shows a hand/forearm carrying the fan; no frame shows the fan sitting on the floor. |

### 3.3 Coordinator corrections (2)

1. insurance-hero + insurance-adjuster illustrations float on a plain
   background with NO wall — their new alts were corrected in the manifest to
   drop the false "against a wall" clause: now "Illustration of a black analog
   moisture meter with a needle gauge visible" / "Illustration of an analog
   moisture meter, the meter held horizontal".
2. first-hour-checklist-shutoff keeps the child's honest alt ("A brass drain
   valve on a water heater tank") — no blue PEX is in the frame, so the
   prescribed PEX clause would have been false. The staged frame carries the
   tank's physical labels (red "FLAME GUARD" sticker + French instruction
   label) — part of the real scene.

### 3.4 Reuse adjudication

One close flag: shutoff vs area-bonita-springs.jpg, 8x8 aHash dist 9.
Adjudicated NOT-reuse by the coordinator's own 16x16 measurement (50/256);
the corpus file is a waterfront condo scene, the staged file is a brass valve
closeup.

### 3.5 Alts + verification

All 11 alts applied (each old alt found exactly once). Build 34 pages exit 0.
All 9 affected page verifiers (commercial, north-fort-myers, flood-cleanup,
insurance, drying, how-it-works, lehigh-acres, first-hour-checklist,
appliance-leak) + header: FAILURES: none.

## 4. Wave 2A — 4 re-crops (this commit)

Child agent a5a766d9 staged all 4; coordinator verified every staged file at
100% first-hand, dims exact, EXIF clean, md5 vs public/images clean, reuse
net re-run by the coordinator (below). Manifest
`qa/images/stage-people-fix-wave2/recrops/manifest-recrops.json` (note: lives
in the recrops/ dir, not the stage root). Install script
`qa/images/install-people-fix-wave2.py` was edited to accept repo-root-relative
staged paths (that edit is committed here). Shoot script
`qa/shoot-wave2-recrops.py` + element/full-page/mobile screenshots in
`qa/images/stage-people-fix-wave2/recrops/`.

| Slot | Dims | Re-crop box | Upscale | Old person part | New pixels (viewed 100%) |
|---|---|---|---|---|---|
| ac-leak-hero | 909x682 | (0,0,740,555) | 1.23x | Two fingertips, bottom-right corner (top measured y≈570) | Rust-stained condensate drain pan + ceiling air handler intact, no fingertips, no distortion, acceptable sharpness. |
| cape-coral-hero | 940x705 | (124,0,816,519) | 1.36x | Photographer's two feet, bottom edge centre-right (top measured y≈532) | Square hole + muddy water + tile intact, no feet. Disclosure: a faint grey photographer shadow remains on the bottom-left tiles — a diffuse grey wash, no person form, reads as floor shading. |
| floors-types | 1351x760 | (0,0,784,441) | 1.72x | One grey sneaker, right edge (leftmost x≈855, cast shadow to x≈805) | No shoe, no shadow; puddle blobs at the plank seams clearly visible (largest blob sliced at right/bottom edges by the crop, still reads as water pooling at seams); wood grain still crisp. |
| how-it-works-steps | 1351x760 | (359,202,1351,760) | 1.36x | Legs + brown boots + clasped hands, left edge (boot toe rightmost x≈335) | No legs/boots/hands; teal machine (left part out of frame, body/handle/label/hose clearly visible), yellow hoses, all 3 drying mats intact. Disclosure: an extremely faint diffuse boot-shadow smudge may remain at the extreme left edge mid-height; it does not resemble a person part and is not visible at display size. Pixel scans confirmed hose top y=178, machine top y=513, so the y=202 top cut only clips ~24px of the hose arc. |

Video checks before re-cropping (each child-verified, coordinator accepts):
- cape-coral: video gF-M9Kx5ojA (117 frames) — every hole frame shows feet
  except f012, a tight close-up whose 4:3 crop is only 480px wide (1.96x
  upscale to 940 — too soft) and shows almost no tile flooring, so re-crop
  used.
- floors-types: video zpZH6OFPBFA (40 frames) — no clean puddle frame
  (f001/f006 fingers, f010 is the installed shoe shot, f011 a pointing finger).
- how-it-works-steps: video ANsiGdDGyT8 (15 frames) — only machine frame is
  f010, the same shot with legs.

Reuse net (coordinator's own re-run, fresh disk reads, 99-image PHP corpus):
0 exact md5 on all 4; nearest 8x8 aHash distances 18 (ac-leak) / 17
(cape-coral) / 16 (floors-types) / 14 (how-it-works-steps) — all >10, no
adjudication needed.

Alts: only ac-leak-hero changes — old "A hand touching a rust stained
condensate drain pan under a ceiling air handler" → new "A rust stained
condensate drain pan under a ceiling air handler" (applied in ac-leak.astro,
old alt found exactly once). The other 3 alts are unchanged (scenes unchanged).

## 5. Verification (whole wave 2)

- `npm run build`: exit 0, 34 pages, after every batch.
- Page verifiers: 2B — 21 affected pages + header, FAILURES: none. Crew-work
  — verify-homepage, FAILURES: none. Newframes — 9 affected pages + header,
  FAILURES: none. Recrops — verify-ac-leak, verify-cape-coral, verify-floors,
  verify-how-it-works, verify-header, FAILURES: none.
- Overflow sweep (sitewide, :8901 preview, 102 checks): 40 failures — ALL
  TABLE/THEAD/TR/TBODY inside swipeable wrappers, scrollW == viewport on every
  check; exact pre-existing profile (identical to the links-merge baseline of
  40). 0 new page overflow.
- Screenshots viewed by the coordinator: recrop slots at 1440 element size
  (all 4 render with no person visible; the "Answered 24/7" floating badge
  overlaps hero bottoms — site chrome, not image content) + mobile tops @390
  (header one clean row, breadcrumb → H1 → lede → Call button, heroes below
  the fold as designed). Newframes + crew-work staged files viewed at 100%
  before install.

## 6. Still-open slots

NONE. 57/57 audit slots replaced (41 wave 1 + 16 wave 2). No slot was left
empty at any point; every old file stayed until its replacement was installed.

## 7. Disclosures carried forward (for the parent / owner)

- cape-coral-hero: faint grey photographer shadow on bottom-left tiles (no
  person form — see §4).
- how-it-works-steps: extremely faint diffuse smudge at extreme left edge
  mid-height (not a person part, invisible at display size — see §4).
- commercial-hero: partial "DEWALT" tool-bag branding at the right edge
  (physical object in the real scene).
- first-hour-checklist-hero: slightly soft at 100% (1.96x upscale), fine at
  display size.
- first-hour-checklist-shutoff: tank's physical labels in frame (red "FLAME
  GUARD" sticker + French instruction label).
- ac-leak-hero re-crop: the pan's right edge is cut by the crop; the scene
  still reads clearly as a rust-stained drain pan under a ceiling handler.
- floors-types re-crop: 1.72x upscale, largest puddle blob sliced at the
  right/bottom edges; wood grain still crisp, pooling still reads.
