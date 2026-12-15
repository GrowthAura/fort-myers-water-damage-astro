# GROUP 2 MANIFEST — Drying rooms/equipment (hunt+stage only, 2026-12-15)

NO install, NO public/ or src/ writes, NO commit. Rejected IDs from
qa/FINDINGS-illustrations-to-real.md were NOT re-staged (28447774, 8488031,
4092030, 40440114, 8624464, 12478164, 20780451, 6000678, 29003660,
10451132, 3615721, 15798784, 28447755).

## Verdict up front

**No install-ready Pexels/Wikimedia photo exists for any of the 6 slots.**
Pexels "dehumidifier" search (opened 2026-12-15) returns air purifiers, AC
units, humidifiers and kettles — no dehumidifier, no air mover (site search
for "air mover"/"carpet dryer"/"drying fan" = 0 results), no wet vacuum in a
drying room (vacuum results are robot/domestic vacuums and people cleaning).
Wikimedia: Category:Drying of houses = 6 files, all Prague reconstruction
(European); the Cologne museum series (Raimond Spekking, CC BY-SA 4.0,
e.g. Wasserschaden Kölnisches Stadtmuseum Juni 2017-5565.jpg, viewed 100%)
shows a person walking past, a domestic floor fan (not an air mover) and a
museum interior — rejected. Commons wet-vacuum files are product shots
(Craftsman/Numatic, legible branding, no room).

**What IS staged: one people-free local job frame per slot (plus 2
alternates), each viewed at 100% incl. corners, with a crop preview.**
These are 640x360 (638x360 commercial) source frames — NOT installable at
slot size without upscale. They are staged as **full-res recapture
candidates**: provenance (video ID + frame) is in qa/images/ledger-round2.md,
and the parent browser can recapture the same moment at the video's max
resolution (noted per slot), then apply the crop box scaled proportionally.
Do NOT install the staged 640px files as-is.

Reuse: md5 of every staged frame vs all public/images files = no exact
match (run 2026-12-15). No Pexels photo is staged. Precise Pexels-ID grep
('photos/<id>' / '-<id>/', text logs, ~/workspace excl. fort-myers-astro)
for IDs considered: 7414955 = 0 files; 2123430 = appears in other sites'
scout files (Lancaster/Elyria/Apopka) — another reason it was not staged. Same-video/same-room overlap with already-installed
images is flagged per slot — that, not md5, is the real reuse risk here.

---

## 1. about-work — 1200x650 (room flood-cut, wet vacuum/dehumidifier)

- Staged: `group2/about-work/0INQhLXmkCs-f004.jpg` (640x360, md5
  1cb5ead66cf002b4b371478e000dc85f) + `crop-preview-0INQhLXmkCs-f004.jpg`
- Source: local frame, video 0INQhLXmkCs f004 (t≈15, ledger-round2;
  1080p max). License: existing site job-frame provenance (same pool as
  installed about-hero/slab-leak-drying/lehigh-acres-services).
- Pixels (100%, corners): flood-cut wall with exposed studs + insulation
  along a tiled slab floor, blue low-profile drying unit at the far end,
  dark equipment edge at right. NO people/hands/feet/reflections. No wet
  vacuum visible — alt must not claim one. Burned-in phone (top) and logo
  (top-right) are cropped out by the plan below; faint insulation print is
  small/unreadable in the crop.
- Crop plan: (85,55,640,356) in 640px coords = 555x301 (1.844 ≈ 1200/650);
  at 1080p recapture scale x3 → ~(255,165,1920,1068), resize 1200x650
  (downscale). Verify phone/logo rows again on the recapture.
- Proposed alt: "A flood-cut wall with exposed studs and insulation along a
  tiled floor, with a blue drying unit at the far end of the room"
- Reuse flag: **same scene as installed slab-leak-drying.jpg** (same video,
  t≈14). Different crop/moment, same room — coordinator must decide if that
  duplication is acceptable; if not, use the alternate or keep hunting.
- Alternate staged: `group2/about-work-alt-vzlz/vZlz3D_gt3Y-f021.jpg`
  (640x360, md5 0316331874f5bed03b12ae28ac165645; video vZlz3D_gt3Y,
  vertical source with black bars; cabinets-drying came from this video).
  Pixels: opened wall section with pipes, red dehumidifier/scrubber and a
  black air mover on carpet, no people. Crop (145,55,505,250)=360x195.
  Weaker: access hole, not a flood cut; no wet vacuum. Alt if used: "An
  opened wall section with exposed pipes beside a red dehumidifier and a
  black air mover on carpet".

## 2. bonita-springs-services — 917x470 (living room drying, air mover, covered furniture)

- Staged: `group2/bonita-springs-services/22nuvW5z1tQ-f006.jpg` (640x360,
  md5 b339c00f7726c735090c6ddde2ee8db8) + crop preview
- Source: local frame, video 22nuvW5z1tQ f006 (t≈25, ledger-round2;
  1080p max; this slot's original full-res frame came from this moment).
- Pixels: tiled living room, sofa and tall item covered in plastic
  sheeting, two small blue air movers, bucket, sheer-curtained window.
  The worker, blue caption banner and top-right logo in the full frame are
  all outside the crop. Crop corners checked: no person, hand, foot or
  reflection; no legible branding.
- Crop plan: (0,85,365,272) = 365x187 (1.952 ≈ 917/470); at 1080p scale
  x3 → (0,255,1095,816), resize 917x470 (downscale). Re-verify the right
  edge on recapture (worker/fan handle sit just outside x=365 in 640px
  coords).
- Proposed alt: "A tiled living room being dried with blue air movers,
  furniture covered in plastic sheeting and a bucket by the window"
- Reuse flag: same video as installed estero-hero.jpg (different scene:
  ceiling vs living room). No same-scene duplication.
- Alternate staged: `group2/bonita-springs-services-alt-6r1r/
  6r1Rs6TcLAQ-f011.jpg` (640x360, md5 b74b381e17f09d51fa421eed17ba1152;
  1080p). Pixels: two blue air movers + blue dehumidifier on tile,
  plastic-covered furniture at left, no people in full frame; caption
  banner (bottom) and logo (top-right) cropped out by (0,0,556,285)=
  556x285. Reuse flag: **same scene as installed cost-sizes.jpg** (same
  video t≈30). Alt if used: "Two blue air movers and a blue dehumidifier
  drying a tiled room with furniture covered in plastic sheeting".

## 3. burst-pipe-drying — 1156x650 (kitchen floor drying mats/air movers/dehumidifier)

- Staged: `group2/burst-pipe-drying/7sjMewv3wJg-f013.jpg` (640x360, md5
  304d696fe061ecebac71ff771092fb7f) + crop preview
- Source: local frame, video 7sjMewv3wJg f013 (Dri-Eaz Rescue Mat setup
  video; 1080p max; this slot's original frame was t≈20-25 of this video —
  f013 is a later, people-free moment; exact second to confirm on
  recapture by matching the staged frame).
- Pixels: four clear floor drying mats with yellow hoses on a wood floor,
  blue drying unit centre, blue air mover at right, kitchen cabinets/fridge
  at the top edge. NO people anywhere incl. corners. No legible branding
  (unit labels unreadable at 100%). Centre unit is the mat vacuum/drying
  unit, not a dehumidifier — alt must not claim a dehumidifier.
- Crop plan: (15,0,637,350) = 622x350 (1.777 ≈ 1156/650); at 1080p scale
  x3 → (45,0,1911,1050), resize 1156x650 (downscale).
- Proposed alt: "Clear floor drying mats with yellow hoses laid out on a
  kitchen wood floor, connected to a blue drying unit with a blue air
  mover beside them"
- Reuse flag: same video as the slot's own previous photo; no other
  installed slot uses this scene.

## 4. commercial-arrival — 1453x820 (office hallway containment/air mover)

- Staged: `group2/commercial-arrival/CtNsrCV_R3k-f007.jpg` (638x360, md5
  409c927b0fc02077510ecc80a3943e84) + crop preview
- Source: local frame, video CtNsrCV_R3k f007 (2160p 4K max; commercial
  hero/buildings/arrival all came from this video).
- Pixels: office hallway with clear plastic containment sheeting taped over
  doorways on both sides, tiled floor, work bin at right edge. NO people.
  **No air mover in frame** — alt must not claim one. Dim/handheld look.
- Crop plan: (40,0,470,242) = 430x242 (1.777 ≈ 1453/820); at 4K scale
  ~x6 → (240,0,2820,1452), resize 1453x820 (downscale). Crop keeps the
  bin's partial lettering out of frame.
- Proposed alt: "An office hallway with clear plastic containment sheeting
  taped over the doorways during water damage work"
- Reuse flag: same video as commercial-hero/buildings; different scene
  (hallway vs office room). Rejected alternate in
  `group2/rejected/commercial-arrival-alt-guec/` (GUecuymrTVM f012 crop
  shows only ceiling/hallway, equipment below the crop — useless).
- Honest note: this is the weakest slot. No people-free frame with
  containment AND an air mover exists in the local pool (CtNsrCV_R3k f004
  has containment + caption/icons, no mover; GUecuymrTVM hallway movers
  all have the presenter). A fresh browser hunt for a commercial hallway
  drying moment is the better fix if the coordinator wants the mover.

## 5. cost-questions — 1351x760 (hardwood floor air mover+dehumidifier)

- Staged: `group2/cost-questions/8R7hLGBumgU-f006.jpg` (640x360, md5
  bfdfc38c0d07d48829e453e1e37f3943) + crop preview (full frame)
- Source: local frame, video 8R7hLGBumgU f006 (720p max per ledger).
- Pixels: hardwood floor, large blue dehumidifier at left, black/blue air
  mover centre, blue air mover at right on a black drying mat with yellow
  hose, flood-cut wall edge at right. NO people incl. corners. Equipment
  labels small/unreadable. Air movers are blue/black, not yellow — alt
  must not claim yellow.
- Crop plan: full frame (0,0,640,360) = 1.778 = 1351/760. At 720p
  recapture 1280x720 → resize 1351x760 is a 1.055x upscale (flagged;
  coordinator call). No larger source exists for this video.
- Proposed alt: "A blue dehumidifier and air movers drying a hardwood
  floor, with a black floor drying mat and yellow hose"
- Reuse flag: **same room/video as installed drying.jpg and drying-hero.jpg
  and as slot 6 below** — three other images of this room. Different
  framing (equipment close view vs room wide), but the duplication is real
  and must be a conscious coordinator decision. HE9aVU_9D-A (yellow mover
  + blue dehumidifier on hardwood, this slot's original video) has NO
  people-free crop: f009/f010/f011 all put the man's hands/legs over the
  equipment in every 16:9 crop that keeps both machines — checked at 100%.

## 6. flood-cleanup-drying — 1200x650 (flood-cut room hose/wet vacuum/dehumidifier)

- Staged: `group2/flood-cleanup-drying/8R7hLGBumgU-f004.jpg` (640x360, md5
  6bc6b42b11ec90bde5d9a4aa2c5ffbd4) + crop preview
- Source: local frame, video 8R7hLGBumgU f004 (720p max).
- Pixels: flood-cut room (studs exposed under the window and along the
  right wall), hardwood floor, blue dehumidifier at left, grey drying unit
  centre with yellow/grey hoses, blue air movers, black drying mats. NO
  people incl. corners, no legible branding. No wet vacuum — the grey unit
  is a drying machine; alt must not claim a wet vacuum.
- Crop plan: (0,13,640,360) = 640x347 (1.844 ≈ 1200/650); at 720p scale
  x2 → (0,26,1280,720), resize 1200x650 (downscale).
- Proposed alt: "A flood-cut room being dried with a blue dehumidifier,
  air movers, floor drying mats and hoses on a hardwood floor"
- Reuse flag: same room/video as slot 5 and installed drying.jpg/
  drying-hero.jpg (see slot 5 flag). 5Vl67YD38fQ f010 (orange wet vacuum +
  green dehumidifier + flood cut, no people) was REJECTED: windowless
  soffited room reads as a basement — wrong for Florida slab homes.
  9kcCq0y3evw f009 (dehumidifier + yellow hose + opened wall) duplicates
  installed drying-equipment.jpg exactly — rejected on reuse.

---

## Evidence — Pexels/Wikimedia hunt (2026-12-15)

- Pexels search "dehumidifier" opened: results are AC panels, air
  purifiers (e.g. 2123430), humidifiers with people, kettles, HVAC
  exteriors. No dehumidifier, no air mover, no drying room.
- Pexels site search "air mover" OR "carpet dryer" OR "drying fan": 0
  results. Wet/shop vacuum search: robot vacuums, domestic vacuums, people
  cleaning (6197037, 6195955, 9462149 etc. — people/wrong equipment).
- Pexels plastic-sheeting/furniture search: 7414955 (dining table/chairs
  wrapped, no air mover, dining room not living room drying), 3616695
  (bubble-wrapped couch close-up, moving), 5691696 (already installed as
  sewage-cleanup-containment), 3615721/15798784 (previously rejected,
  not re-staged). None shows drying equipment.
- Wikimedia Category:Drying → Drying of houses (6 files, Prague, European)
  rejected. Cologne museum dehumidifier series (CC BY-SA 4.0) viewed:
  person in frame, domestic floor fan, museum — rejected. Commons
  wet-vacuum files are branded product shots — rejected.
- Local sheets viewed: 22nuvW5z1tQ, 7sjMewv3wJg, CtNsrCV_R3k,
  HE9aVU_9D-A, 5Vl67YD38fQ, 9kcCq0y3evw, jg45cIRuBHM, 6r1Rs6TcLAQ,
  GUecuymrTVM, ANsiGdDGyT8, uSr-cdld2Sc, 8R7hLGBumgU, 0INQhLXmkCs,
  vZlz3D_gt3Y, BA4J1O0wsA8, J6plwSo-KGw, jUabFiLsg-M. Every staged frame
  and crop preview was then viewed individually at 100% incl. corners.

## What the coordinator still needs

1. Full-res recapture of the 6 moments (browser; timestamps/frame-match
   per slot above) — staged 640px files are reference only.
2. Decisions on the flagged same-room duplications (slots 1, 5, 6 and the
   bonita alternate) vs keeping illustrations / fresh hunts.
3. Commercial-arrival: accept containment-without-mover, or fresh hunt.
