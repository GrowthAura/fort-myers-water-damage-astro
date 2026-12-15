# GROUP 6 MANIFEST — remaining 3 (hunt + stage only, 2026-12-15)

No install, no public/src writes, no commit. Rejected IDs from
qa/FINDINGS-illustrations-to-real.md were not re-staged
(28447774, 8488031, 4092030, 40440114, 8624464, 12478164, 20780451,
6000678, 29003660, 10451132, 3615721, 15798784, 28447755).

## 1. vacant-home-rooms.jpg (1120x640) — STAGED, install-ready candidate

- Source: Pexels photo 10827192 by Curtis Adams, "Empty Living Room in
  Apartment", https://www.pexels.com/photo/empty-living-room-in-apartment-10827192/
  — Pexels free license.
- Staged file: `vacant-home-rooms/pexels-10827192.jpg`
  (4000x2668 JPEG, 723,128 bytes, md5 5da730de8af4415baf20f398fa1b9b60).
- Viewed at 100% (full frame + install crop): REAL photo; NO people,
  hands or reflections anywhere incl. edges/corners (stainless fridge
  shows only vague room reflection, no person); empty open-plan living
  room with dark wood floor, grey-cabinet kitchen with island, sink,
  microwave, stove and fridge, hallway with doors to further rooms,
  US outlets, blind-striped sunlight on the floor. Genuinely a vacant
  home interior for the room-by-room return check; not a cutaway.
  Florida-plausible (generic US new-build interior, no basement, no
  European cues, no winter view).
- Crop plan: crop (0,134,4000,2419) -> LANCZOS resize to 1120x640
  (3.57x downscale, no upscale). Crop preview viewed: kitchen, island,
  hallway doors and empty floor all retained.
- Proposed alt (must replace current cutaway alt at install):
  "An empty open-plan living room and kitchen with dark wood floors
  and a hallway to the other rooms in a vacant home"
- Reuse: Pexels-ID 10827192 precise grep (`photos/10827192` /
  `-10827192/`, text logs, ~/workspace excl. fort-myers-astro) = 0 hits
  — CLEAR. md5 vs public/images (107 files) = no match. aHash16 of
  install crop vs public/images nearest = 44 (water-removal-equipment),
  next 49/50/52 — different band, CLEAR.
- Other vacant options viewed and not staged: 3935349 (empty bedroom
  but bare winter trees outside, dresser left in room — Florida
  implausible), 34764080 (empty kitchen, Twin Cities MN, fire
  extinguisher + dated oak cabinets; weaker than 10827192).

## 2. estero-pays.jpg (1351x760) — NO CANDIDATE (honest, not forced)

Scene needed: opened wall, riser pipe, pink insulation, studs
("Who Pays When Water Damages an Estero Condo or Coach Home?" section).
`estero-pays/` staged empty. Hunt evidence:

- Pexels 8488035 (Kindel Media, exposed plumbing pipes + valves in an
  opened wall, viewed 100%: real, no people, on-topic) — REJECTED
  REUSE: live on Broken Arrow site (burst-pipe body + guide pipe-burst
  hero, installed 2026-10-31; ID in chesterfield/Broken Arrow logs and
  qa-images-real raw file burst-pipe-water-damage-body2-8488035.jpg).
  Do not re-stage.
- Pexels 6124239 (Erik Mclean, pink fiberglass insulation between
  studs) — worker with gloved hands fills right half; the only
  people-free crop (left 47.5%, aspect-matched, previewed) is a soft
  pink insulation close-up with one barely visible stud and NO pipe.
  Fails 101% relevance (riser pipe is the section subject). ID itself
  is reuse-clean (only Elyria search-result dumps), but pixels fail.
  6124242 (same series) is a gloved hand + branded sealant tube.
- Pexels insulation/plumbing/water-damage search pages + site searches
  (pink fiberglass, exposed studs, copper pipes studs, vertical pipe
  valves, Kindel Media plumbing): rest is industrial/exterior pipes,
  radiators (European), hands/workers, or rejected/live IDs
  (8488031 demolished room, 3615721 painting room).
- Wikimedia Commons (insulation batts/studs, pink insulation, glass
  wool categories): no opened-wall riser+insulation photo; finds are
  attic insulation, rockwool, Hull Venue (UK) pink insulation, or
  people installing batts.
- Existing provenance frames: dl2/GUecuymrTVM-frames + candidates2/
  estero-pays.jpg are 640x360 with the technician in frame — too small
  for 1351x760 (>2x upscale) and people present. Not usable.
- Verdict: keep illustration until a real opened-riser-wall photo is
  sourced (e.g. owner/browser job frame); do not install 6124239 crop.

## 3. terms-use.jpg (1476x830) — NO CANDIDATE (honest, not forced)

Scene needed: doorway, pump, water on floor, open crawlspace
("Acceptable use" section). `terms-use/` staged empty. Hunt evidence:

- Pexels has no submersible/sump pump in a flooded interior (confirms
  FINDINGS §3.4): sump/submersible searches return rural hand pumps,
  people, and 32489252 (industrial fire-service pump, branded, already
  rejected in findings). Crawl-space search returns basements
  (4092030 rejected/live Plano, Akron OH basement utility rooms —
  Florida-implausible), a home inspector (person), industrial pipes.
- Pexels flooded-interior pool: abandoned/European rooms or reuse —
  18302377, 10631759, 18644891 all live on Broken Arrow; 28447774/
  28447776/28447780 Czech flooded house (banned/rejected); Malaysia/
  Pakistan aerials wrong place; 16863840 destroyed abandoned interior.
  None shows a pump in a doorway with water on the floor.
- Wikimedia Commons: "Pumping out a basement" by Alec Perkins
  (Hoboken, CC BY 2.0) and Canandaigua NY cellar-door flash flooding
  (CC0) are basement/cellar scenes — Florida-implausible per brief and
  no crawlspace doorway; Hurricane Ian Commons files are exterior
  damage, no interior pump shot; crawl-space category has no flooded
  pump photo.
- Existing provenance frames: dl2/DZI6TnF-fK4-frames are 640x360 and
  the doorway/pump moment has the man standing in it — too small for
  1476x830 and people present. Not usable.
- Verdict: keep illustration until a real pump-in-doorway frame is
  sourced; no Pexels/Wikimedia photo matches without forcing.

## Tally

3 slots -> 1 staged install-ready real (vacant-home-rooms 10827192),
2 no-candidate with evidence (estero-pays, terms-use). Nothing
installed; public/images and src untouched by this group.
