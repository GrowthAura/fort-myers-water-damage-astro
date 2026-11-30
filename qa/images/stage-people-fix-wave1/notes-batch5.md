# People-fix Wave 1 — Mixed Set 2 (batch 5) notes

Batch coordinator: subagent, 2026-11-30. Staged only; NOT installed. No .astro, CSS, Layout or ledger file touched.

## Per-slot notes

### 1. privacy-policy-choices.jpg — 1200x866 — STAGED
- Source: flat-3D illustration generated 2026-11-30, 1920x1280.
  `qa/images/illustrations/media-generation-privacy-policy-choices-peoplef-0-eab2c05f-fa45-4da2-b79b-1115ca10389e.webp`
- Crop: centre-crop 1774x1280, LANCZOS to 1200x866, JPG q85 (155,566 bytes).
- QA: viewed at 100%. Flooded home, sandbags at door, flooded ground-floor rooms visible through cutaway. No people, no text/logos/phone/watermark. Staged crop re-viewed: house, sandbags and flooded interior all survive.
- Reuse: `reuse_check.py` — 0 exact md5; nearest aHash dist 14 (hero-sewage-cleanup.jpg). PASS. md5 not a duplicate of any other installed public/images file.
- Old alt: "A couple in waders standing in floodwater surveying their flooded home"
- New alt: "A flooded home surrounded by floodwater with sandbags at the front door and water inside the ground floor rooms"

### 2. privacy-policy-sharing.jpg — 1280x720 — STAGED
- Source: flat-3D illustration generated 2026-11-30, 1920x1280.
  `qa/images/illustrations/media-generation-privacy-policy-sharing-peoplef-0-3d242463-60c0-462b-bb8e-8458c35b7359.webp`
- Crop: centre-crop 1920x1080, LANCZOS to 1280x720, JPG q85 (120,819 bytes).
- QA: viewed at 100%. Open electrical panel with breakers/wiring, toolbox with pliers/screwdrivers/tester on workbench. No people, no text/logos/phone/watermark.
- Reuse: 0 exact md5; nearest aHash dist 21. PASS. No installed-file md5 duplicate.
- Old alt: "Two technicians working together at an electrical panel in an apartment building"
- New alt: "An open electrical panel in an apartment building utility room with a toolbox and tools on a workbench beside it"

### 3. sewage-cleanup-safety.jpg — 1200x486 — STAGED
- Source: flat-3D illustration generated 2026-11-30, 1920x1280 (replaces a real photo).
  `qa/images/illustrations/media-generation-sewage-cleanup-safety-peoplefi-0-86945f1c-b049-4f01-a238-fe90427efc45.webp`
- Crop: centre-crop 1920x778, LANCZOS to 1200x486, JPG q85 (75,158 bytes).
- QA: viewed at 100%, plus staged crop re-viewed. Mold-stained walls, yellow caution tape crossed over doorway, bucket/cleaning supplies, dehumidifier. No person, no text/logos/phone/watermark. The wide crop keeps the tape X, bucket and dehumidifier.
- Reuse: 0 exact md5; nearest aHash dist 15 (kinds-floors-cabinets.jpg). PASS. No installed-file md5 duplicate.
- Old alt: "A technician in a white protective suit and respirator behind yellow caution tape in a room with mold stained walls"
- New alt: "A room with mold stained walls and yellow caution tape across the doorway with cleaning supplies and a dehumidifier"

### 4. vacant-home-drying.jpg — 1200x650 — STAGED
- Source: flat-3D illustration generated 2026-11-30, 1920x1280.
  `qa/images/illustrations/media-generation-vacant-home-drying-peoplefix-0-e669f9d7-5500-4990-98dd-5adf603e96a5.webp`
- Crop: centre-crop 1920x1040, LANCZOS to 1200x650, JPG q85 (57,744 bytes).
- QA: viewed at 100%. Flood-cut room, exposed studs, wet vacuum, dehumidifier, air mover fan. No worker, no text/logos/phone/watermark.
- Reuse: 0 exact md5; nearest aHash dist 10 vs hero-how-it-works.jpg / hero-how-it-works-960w.jpg — CLOSE flag adjudicated by full-size viewed pixels: the corpus file is a REAL PHOTO of a man crouching by sliding doors with fans and a dehumidifier; mine is a flat-3D illustration of flood-cut studs with a wet vacuum, dehumidifier and air mover. Different scene, different medium. False positive from the coarse 8x8 hash (both have light upper walls over a darker lower band). CLEAR. No installed-file md5 duplicate.
- Old alt: "A flood cut room with exposed studs, a worker crouching and a wet vacuum and a dehumidifier"
- New alt: "A flood cut room with exposed wall studs, a wet vacuum, a dehumidifier and an air mover fan"

### 5. water-removal-equipment.jpg — 1280x720 — STAGED
- Source: flat-3D illustration generated 2026-11-30, 1920x1280.
  `qa/images/illustrations/media-generation-water-removal-equipment-people-0-39cdff44-5ff5-484e-975a-762b08856733.webp`
- Crop: centre-crop 1920x1080, LANCZOS to 1280x720, JPG q85 (88,510 bytes).
- QA: viewed at 100%. Portable carpet extractor with hose and wand on a flooded red carpet in a hallway. No technician, no text/logos/phone/watermark.
- Reuse: 0 exact md5; nearest aHash dist 8 vs kinds-sewage-backup.jpg — CLOSE flag adjudicated by full-size viewed pixels: the corpus file is a REAL PHOTO of a sewage-flooded bathroom (toilet, bathtub, drain); mine is a flat-3D illustration of a carpet extractor on a red-carpet hallway. Different scene, different medium. False positive. CLEAR. No installed-file md5 duplicate.
- Old alt: "A portable carpet extractor working on a flooded red carpet in a hallway"
- New alt: same as old alt (the old alt describes only the extractor, and the new pixels show exactly that).

### 6. water-removal-surge.jpg — 1280x720 — STAGED
- Source: flat-3D illustration generated 2026-11-30, 1920x1280.
  `qa/images/illustrations/media-generation-water-removal-surge-peoplefix-0-b78c4d13-02e7-4713-b45d-4012709c003f.webp`
- Crop: centre-crop 1920x1080, LANCZOS to 1280x720, JPG q85 (109,708 bytes).
- QA: viewed at 100%. Flooded street, brown floodwater, submerged cars, sandbags, mailboxes. No people wading, no text/logos/phone/watermark.
- Reuse: 0 exact md5; nearest aHash dist 24. PASS. No installed-file md5 duplicate.
- Old alt: "Two people wading knee deep in brown floodwater on a flooded street"
- New alt: "A flooded street with brown floodwater covering the road and submerged cars"

### 7. sewage-cleanup-containment.jpg — 640x360 — STAGED (illustration fallback)
- Real-frame attempt: BA4J1O0wsA8 downloaded format 18 (640x360) via yt-dlp android client, 60.14s. All 60 frames extracted at 1fps and viewed as 6 labelled contact sheets (`sheet-BA4J1O0wsA8-1..6.jpg` in the stage dir). NO no-people frame of the sheeting scene exists:
  - t=0-9: flooded basement room, no people, but NOT the sheeting scene.
  - t=10-16: sewage water on floor/baseboard, no people, but NOT the sheeting scene.
  - t=17-24: man, woman and dog in hallway, people present.
  - t=25-33: the sheeting scene (technician taping clear plastic over the doorway) — the technician is in EVERY frame, t=25 through t=33.
  - t=34-42: technicians vacuuming/cleaning, people present.
  - t=43-49: man and woman talking, people present.
  - t=50-59: PuroClean of East Cobb logo + phone (770) 627-0900 end card — unusable.
  - The mp4 was deleted after extraction; the per-second frames dir was removed, contact sheets kept as evidence.
- Fallback (per task rule): flat-3D illustration of the same scene, generated 2026-11-30, 1920x1280.
  `qa/images/illustrations/media-generation-sewage-cleanup-containment-peo-0-2f47dfc8-b1f9-4435-991c-cd08a21ff78c.webp`
- Crop: centre-crop 1920x1080, LANCZOS to 640x360, JPG q85 (34,988 bytes).
- QA: viewed at 100%. Clear plastic sheeting taped over a doorway, dehumidifier and bucket beside it, water-damaged walls. No technician, no text/logos/phone/watermark.
- Reuse: 0 exact md5; nearest aHash dist 13. PASS. No installed-file md5 duplicate.
- Old alt: "A technician in a protective suit taping clear plastic sheeting over a doorway"
- New alt: "Clear plastic sheeting taped over a doorway in a water damaged room with a dehumidifier and a bucket beside it"

## Still-open slots
None. All 7 slots staged.

## Manifest
`qa/images/stage-people-fix-wave1/manifest-batch5.json` — 7 jobs, ready for `qa/images/install-people-fix-wave1.py`.
