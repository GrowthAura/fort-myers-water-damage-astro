# People-fix Wave 1, Set 2 (Batch 4) notes

Batch: WAVE 1 ILLUSTRATIONS, SET 2. 8/8 slots staged. Nothing installed into public/images/ (parent installs centrally). No .astro, CSS, Layout or ledger file touched. All generations are flat-3D illustrations, honestly labelled as illustrations in the new alts, NOT photos. Generation sources kept in qa/images/illustrations/ (untracked). All generations were 1920x1280 as generated. Centre-crop to the slot ratio + LANCZOS resize to the exact installed dims, JPG q85, via the Arizona venv python (PIL fresh save, strips all source metadata). Installed dims were verified against public/images/ before cropping and all 8 match the task exactly.

## Per-slot

### 1. bonita-springs-river.jpg — 1200x866 — STAGED
- Generation: media-generation-bonita-springs-river-illustrat-0-f81973db-b5c1-4501-bea6-fcc2349ddd35.webp, first attempt PASS.
- Visual QA (100%): no person, flooded residential street, two blue dumpsters floating in brown floodwater, houses and palms. No text, logo, phone or watermark.
- Crop: centre (73,0,1847,1280) to 1200x866. Staged crop re-viewed: both dumpsters intact, no person.
- Reuse: md5 0f71a8596829aeeb344cb52cdf5c11ac, 0 exact md5. Nearest aHash dist 5 vs hero-commercial.jpg and dist 8 vs area-lehigh-acres.jpg (both flagged CLOSE). Visually adjudicated: hero-commercial is a real photo of an office interior with a man and air movers; area-lehigh-acres is a real photo of a dry street with no floodwater and no dumpsters. Both are completely different scenes and media from this generated illustration, so NOT reuse. The 8x8 aHash flags are false positives (bright-sky-top / darker-bottom layout).
- New alt: "Illustration of a flooded residential street with two blue dumpsters floating in brown floodwater"
- Old alt: "A woman in waders photographing a flooded street with blue dumpsters floating"

### 2. bonita-springs-services.jpg — 917x470 — STAGED
- Generation: media-generation-bonita-springs-services-illust-0-6f34e53a-6e76-419c-aa65-18a09556ae64.webp, first attempt PASS.
- Visual QA (100%): no person, living room, blue air mover, white dehumidifier, sofa and armchair in clear plastic sheeting, damp floor. No text, logo, phone or watermark.
- Crop: centre (0,148,1920,1132) to 917x470. Staged crop re-viewed: air mover, dehumidifier and sheeted furniture intact, no person.
- Reuse: md5 172cc51fc199ab8421df9e4314eeea9d, 0 exact md5, nearest aHash dist 13 (help-sewage-cleanup.jpg). PASS, nearest > 10.
- New alt: "Illustration of a living room being dried with a blue air mover and furniture covered in plastic sheeting"
- Old alt: "A living room being dried with a worker and a blue air mover, furniture in plastic sheeting"

### 3. cast-iron-pipe-cleanup.jpg — 1200x650 — STAGED
- Generation v1: media-generation-cast-iron-pipe-cleanup-illustr-0-ac3cc04c-da47-4ccd-baa4-175bfee5d651.webp — FAIL on visual QA: the generator drew a technician in a hi-vis vest carrying a drywall sheet (the word "carrying" in the prompt pulled a person in). NOT staged.
- Generation v2: media-generation-cast-iron-pipe-cleanup-illustr-0-75f94ce4-3c65-4aa2-b822-fbdcb284993c.webp, reworded prompt (drywall stacked on the floor, "nobody in the room", "no worker, no hands") — PASS.
- Visual QA v2 (100%): no person, exposed wooden studs, drywall pieces stacked on the floor leaning against the wall, white dehumidifier, yellow wet vacuum. No text, logo, phone or watermark.
- Crop: centre (0,120,1920,1160) to 1200x650. Staged crop re-viewed: studs, stacked drywall, dehumidifier and wet vacuum intact, no person.
- Reuse: md5 bd27767b460be087552a9614c95a2c9f, 0 exact md5, nearest aHash dist 13. PASS, nearest > 10.
- New alt: "Illustration of a flood cut room with exposed studs, stacked drywall, a dehumidifier and a wet vacuum"
- Old alt: "A technician carrying flood cut drywall past exposed studs with a dehumidifier and a wet vacuum"

### 4. commercial-arrival.jpg — 1453x820 — STAGED
- Generation: media-generation-commercial-arrival-illustratio-0-155c53ea-0fc1-40a1-ba52-5c7de78831d2.webp, first attempt PASS.
- Visual QA (100%): no person, office hallway, plastic containment sheeting taped with blue tape, stacked cut drywall, grey air mover in the foreground. No text, logo, phone or watermark.
- Crop: centre (0,98,1920,1182) to 1453x820.
- Reuse: md5 c1b8cb2a2e26dc620691cec837f5f1a8, 0 exact md5, nearest aHash dist 11 (hero-condo-leak). PASS, nearest > 10.
- New alt: "Illustration of an office hallway with plastic containment, stacked cut drywall and a grey air mover"
- Old alt: "A crew member cutting drywall in an office hallway with plastic containment and a grey air mover in the foreground"

### 5. cost-questions.jpg — 1351x760 — STAGED
- Generation: media-generation-cost-questions-illustration-0-577b5d73-f220-442a-a168-7999ba0cdf02.webp, first attempt PASS.
- Visual QA (100%): no person, hardwood floor, yellow air mover in the foreground, blue dehumidifier behind it, damp patches. No text, logo, phone or watermark.
- Crop: centre (0,100,1920,1180) to 1351x760.
- Reuse: md5 d77cb8c1de2c9f36991183fafaf3fbcc, 0 exact md5. Nearest aHash dist 10 vs help-sewage-cleanup.jpg (flagged CLOSE). Visually adjudicated: help-sewage-cleanup is a real photo of a person in a white hazmat suit vacuuming sewage in a bathroom, a completely different scene and medium from this generated illustration, so NOT reuse. The 8x8 aHash flag is a false positive.
- New alt: "Illustration of a hardwood floor with a yellow air mover and a blue dehumidifier"
- Old alt: "A man adjusting a yellow air mover on a hardwood floor with a blue dehumidifier behind him"

### 6. flood-cleanup-drying.jpg — 1200x650 — STAGED
- Generation: media-generation-flood-cleanup-drying-illustrat-0-366b868b-a4a4-4e49-853c-b3b764724200.webp, first attempt PASS.
- Visual QA (100%): no person, flood-cut room with exposed studs, coiled yellow hose, grey wet vacuum, blue-grey dehumidifier, standing water. No text, logo, phone or watermark.
- Crop: centre (0,120,1920,1160) to 1200x650.
- Reuse: md5 2efae9bfc78474a0dc467cf272ad9d24, 0 exact md5, nearest aHash dist 15. PASS, nearest > 10.
- New alt: "Illustration of a flood cut room with a coiled hose, a wet vacuum and a dehumidifier"
- Old alt: "Two workers in a flood cut room with a hose, a wet vacuum and a dehumidifier"

### 7. fort-myers-beach-enclosures.jpg — 950x534 — STAGED
- Generation: media-generation-fort-myers-beach-enclosures-il-0-872121c0-2d5e-4fca-92b7-2a03e55a4bf4.webp, first attempt PASS.
- Visual QA (100%): no person, elevated beach home on tall stilt columns, ground-level enclosure with wooden walls, concrete slab floor, broom leaning against a column, storage boxes. No text, logo, phone or watermark.
- Crop: centre (0,100,1920,1179) to 950x534. Staged crop re-viewed: house, stilts, slab, broom and boxes intact, no person.
- Reuse: md5 8cb39bf97dea658e4904330879d4be7f, 0 exact md5, nearest aHash dist 19. PASS, nearest > 10.
- New alt: "Illustration of the ground level enclosure under an elevated beach home with stilt columns and a concrete slab floor"
- Old alt: "A man sweeping the concrete slab floor of the ground level enclosure under an elevated home with stilt columns"

### 8. north-fort-myers-river.jpg — 1180x671 — STAGED
- Generation: media-generation-north-fort-myers-river-illustr-0-4dc4bf17-40c3-4d54-9aee-08f4ca7e0959.webp, first attempt PASS.
- Visual QA (100%): no person, flooded street between mobile homes, palm trees, brown floodwater. No text, logo, phone or watermark.
- Crop: centre (0,94,1920,1186) to 1180x671.
- Reuse: md5 1a6f6e92e8a53e49bb8fa7777145fa6b, 0 exact md5. Nearest aHash dist 10 vs hero-flood-cleanup.jpg (flagged CLOSE). Visually adjudicated: hero-flood-cleanup is a real photo of a living room interior with a man mopping a wet tile floor, a completely different scene and medium from this generated illustration, so NOT reuse. The 8x8 aHash flag is a false positive.
- New alt: "Illustration of a flooded street between mobile homes in North Fort Myers"
- Old alt: "A man wading knee deep in floodwater on a street between mobile homes in North Fort Myers"

## Reuse summary
- `python3 qa/images/reuse_check.py` run on all 8 staged files against the 99-image PHP corpus (fresh reads): 0 exact md5 matches on all 8.
- 5 slots have nearest aHash > 10 (clean pass). 3 slots have a nearest aHash at or under 10 (bonita-springs-river dist 5/8, cost-questions dist 10, north-fort-myers-river dist 10). Each flagged pair was adjudicated by full-size viewed pixels against the corpus file: all three are completely different scenes and media (generated illustration vs real photo), so none is reuse. All 8 are fresh generations, which cannot be a reuse of a corpus photo by construction.
- md5 duplicate check against every installed file in public/images/: NONE. No staged file duplicates any installed file.

## Still-open slots
- None. 8/8 staged. The only failed generation (cast-iron-pipe-cleanup v1, technician drawn) was regenerated and the v2 passed; the v1 file was not staged.
