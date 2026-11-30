# IMAGE REPORT — Fort Myers Astro homepage (YouTube job frames)

Date: 2026-11-30. Sourcing only — candidates delivered, NOT installed into
`src/assets`, NOT geo-tagged, no site files touched. All candidate pixels were
viewed full-size before judging (contact sheets used only for triage; every
finalist re-checked at full size). No stock photos, no AI images.

## Verdicts at a glance

| Slot | File | Status |
|---|---|---|
| 1. HERO | `hero.jpg` (+ `hero-alt.jpg`) | FILLED, with caveat: flooded interior, wet floor sheen, but NO extractor visible |
| 2. CREW-WORK | `crew-work.jpg` (+ `crew-work-alt.jpg`) | FILLED, with caveat: bottom caption band cropped off (disclosed); Michigan job, not Florida |
| 3. DRYING | `drying.jpg` (+ `drying-alt.jpg`) | **HONESTLY EMPTY (no genuine fit)** — below-spec 640px fallbacks only, see §3 |
| 4. LEAK-DAMAGE | `leak-damage.jpg` | FILLED, with caveat: same shoot/house as HERO (disclosed) |
| 5. FLOOD-STORM | `flood-storm.jpg` (+ `flood-storm-alt.jpg`) | FILLED, with caveat: Ian AFTERMATH (debris), no standing water visible |

Reuse check (fresh disk reads, run at delivery time): **0 exact md5 matches**
against the 99 images under `~/workspace/fort-myers-php/out/`. One aHash
near-flag — `hero.jpg` distance 6 vs `help-sewage-cleanup.jpg` — adjudicated
by full-size viewed pixels: NOT a reuse. That file shows a hazmat-suited
worker vacuuming dark sewage in a bathroom; `hero.jpg` is an empty furnished
living room with a sectional and wet wood floor. Different photo, different
room, different subject; the 8×8 hash is just coarse. md5 differs.

## 1. HERO — `hero.jpg` (1920×1080, 81 KB)

- **Source:** https://www.youtube.com/watch?v=jUabFiLsg-M
- **Title:** "Water Damage Restoration Structural Drying Equipment House Flood (FLOODED HOUSE)"
- **Channel:** Armstrong Water Mold Cleanup & Restorations — **Timestamp:** 0:08
- **What the pixels show:** Wide living/dining room of a furnished US home.
  Dark sectional sofa with patterned cushions, round ottoman, dining table with
  beige chairs, shell/nautilus prints on a grey wall (coastal-Florida decor
  cue), white blinds, bright daylight. The wood floor at bottom-left is visibly
  wet with standing-water sheen and reflections. No people, no text, no
  watermark, sharp.
- **Why it fits:** A real flooded home interior with standing water on the
  floor — the most prominent slot. 1920px wide, clean frame, no treatment.
- **Caveat (plain):** No extractor/vacuum or crew is visible in the frame —
  the slot asked for water "being extracted". The only frame found with a
  technician actively extracting (DFW Restoration t=100) carried a burnt-in
  caption across the bottom 35% and was rejected, not cropped (the crop would
  have left a 2.7:1 sliver).
- **Alt `hero-alt.jpg`** (1920×1080, same video, 0:13): same house, closer
  view of the wet floor, kitchen island, bar stools and dining table. Same
  shoot as the pick — alt for this slot only.

## 2. CREW-WORK — `crew-work.jpg` (1400×780, 77 KB)

- **Source:** https://www.youtube.com/watch?v=J6plwSo-KGw
- **Title:** "Basement Flood Remediation Redo Done Right | Case Study"
- **Channel:** Flood & Fire Solutions — **Timestamp:** 0:28
- **What the pixels show:** Close-up of a gloved hand pressing a Delmhorst
  BD-2000 pin moisture meter against a wood wall stud; the display reads
  **19.8 % MC / WOOD**. Behind it a gutted basement: exposed framing,
  insulation, concrete. No face, no text in the delivered file.
- **Why it fits:** Exactly the slot's second option — a moisture-meter reading
  on a wet wall, mid-job, real equipment, legible reading.
- **Treatment disclosed:** The source frame carries burnt-in subtitles across
  the bottom ~27%. The delivered file is a crop of the real frame
  (x 260–1660, y 0–780 of 1920×1080) that removes the entire caption band;
  nothing was added, cloned or reworded, and the delivered pixels were
  re-viewed full-size to confirm zero text remains.
- **Place note:** The video's own narration says "One Michigan homeowner" —
  this is a real US restoration job, not Florida. The task allows real US jobs
  when no Florida frame fits; no Florida crew-work frame survived the
  caption/text screen.
- **AI check:** Pixels show no AI artefacts — correct hand/glove anatomy,
  legible brand/model text on the meter, coherent wood grain and dust. It is a
  company case-study video built from job photos.
- **Alt `crew-work-alt.jpg`** (1920×800, same video, 0:12): technician
  wheeling a cart with a Dri-Eaz dehumidifier and yellow air movers through a
  wet, water-stained basement. Bottom caption band cropped off (y 0–800),
  re-viewed clean. Same shoot as the pick — alt for this slot only. (The
  "DriEaz" badge and small shirt logo are real equipment/clothing branding in
  the scene, not overlays.)

## 3. DRYING — HONESTLY EMPTY (no genuine fit)

No candidate meets the slot: "air movers + dehumidifier running in a room
being dried", at ≥1120px wide, with no text overlay. Two below-spec fallbacks
are delivered ONLY so the coordinator can judge them — do not treat either as
a filled slot:

- **Fallback `drying.jpg`** (640×360, 29 KB) — https://www.youtube.com/watch?v=URHh_OfdIMk
  "Water Drying Equipment: How We Use Air Movers", United Water Restoration
  Long Island, 0:25. Pixels: one blue air mover on checkered vinyl floor in a
  gutted room (studs exposed, baseboard removed), no person, no text. But:
  native 640px only (below the 1120px requirement), a single air mover, and NO
  dehumidifier in frame.
- **Fallback `drying-alt.jpg`** (640×360, 21 KB) — https://www.youtube.com/watch?v=yvLKqAEMp2w
  "Emergency Water Extraction and Removal by The Flood Company", The Flood Co.,
  0:04. Pixels: two blue air movers + work lights in a dark crawlspace under a
  house, black poly sheeting, joists and pipes. Dark, 640px, crawlspace not a
  room, no dehumidifier visible.
- Why nothing better exists in this round: the only full-HD drying scenes
  (DFW t=120, tech placing air movers; Flood & Fire t=12) were either
  caption-barred across 35% of the frame or belong to the same shoot already
  used for CREW-WORK (rule: one shoot per slot). The "Learn To Restore" drying
  video turned out to be a cartoon animation, not footage.

## 4. LEAK-DAMAGE — `leak-damage.jpg` (1920×1080, 50 KB)

- **Source:** https://www.youtube.com/watch?v=jUabFiLsg-M (same video as HERO)
- **Title/channel:** as §1 — **Timestamp:** 0:03
- **What the pixels show:** A water-damaged ceiling shot from below: grey
  water-stain lines and a sagging seam across the drywall, a small smoke
  detector, white stair balustrade and steps, teal stairwell wall, a large wall
  clock at the bottom. No people, no text, no watermark. The stains and sag
  read unmistakably as leak damage.
- **Why it fits:** Genuine wet/swollen ceiling damage in a home, full-HD,
  clean frame, no treatment.
- **Caveat (plain) — same-shoot overlap:** This frame and `hero.jpg` come from
  the same 34-second walkthrough of the same house (Armstrong video). They
  show different rooms with no shared landmarks (living room vs stairwell
  ceiling), but under a strict reading of "no two slots from the same shoot"
  this is an overlap. The next-best distinct-shoot options were all unusable:
  Flood & Fire t=20 (mold on wall) shares its shoot with CREW-WORK, and DFW
  t=25 (wet floor, stripped baseboard) carries a caption bar plus a mirrored
  "Rainbow International" watermark. If the coordinator enforces the rule
  strictly, treat this slot as empty and re-source the ceiling; otherwise this
  frame is the best leak-damage image found.

## 5. FLOOD-STORM — `flood-storm.jpg` (1280×610, 58 KB)

- **Source:** https://www.youtube.com/watch?v=X1bZJ9VbJRM
- **Title:** "Fort Myers Shores area after Hurricane Ian, flooding damage to homes"
- **Channel:** FOX 4 Now — **Timestamp:** 0:30
- **What the pixels show:** A single-story Florida home (white metal roof,
  oak tree, green lawn) with its flood-ruined contents piled on the front lawn:
  a tan sofa, a white refrigerator, a mailbox. A pickup sits in the driveway.
  Bright daylight, palms and Florida housing stock throughout. No people, no
  text in the delivered file.
- **Why it fits:** Real Hurricane Ian flood damage to a real Fort Myers home —
  place-correct (Fort Myers Shores, the site's own service area), storm
  context unmistakable.
- **Treatment disclosed:** The source frame carries a small "LIVE" bug
  top-left. The delivered file crops the top 110px (1280×720 → 1280×610),
  removing the bug; re-viewed full-size, no bug or text remains.
- **Caveat (plain):** This is AFTERMATH, not surge: no standing floodwater is
  visible in the frame — the water has receded and the ruined contents are
  curbside. No downloadable Ian video in this round showed actual surge water
  around a home without also being bot-blocked (see below).
- **Alt `flood-storm-alt.jpg`** (1280×610, same video, 2:30): a residential
  street lined with debris piles (drywall, furniture, appliances), palm trees,
  damaged homes. Same top-crop treatment, re-viewed clean. Same shoot as the
  pick — alt for this slot only.

## Reuse check (detail)

Script: `qa/images/reuse_check.py` (md5 + 8×8 aHash, corpus re-read from disk
at run time — no stale manifest). Corpus: 99 images under
`~/workspace/fort-myers-php/out/` (read-only, untouched).

| File | md5 | aHash (8×8) | Nearest corpus distance |
|---|---|---|---|
| hero.jpg | ecaffd7aa57d5be911dcf782e61dc31e | fbffffe0e0c04040 | 6 — help-sewage-cleanup.jpg (visual adjudication: NOT a reuse, see top) |
| hero-alt.jpg | c82f7b9b8eeb8471e14a0b2e35f6dd1e | bfbe393032363222 | 14 |
| crew-work.jpg | 07efc541a838ceb78f02ba7ec0b97b14 | 8486436373736363 | 20 |
| crew-work-alt.jpg | ce9223cbb0e3b6717975b98056ec9833 | e0e0ecf0e2e25040 | 17 |
| drying.jpg | 35c760c07c57c0b88e7d1861f5d806d1 | c0840e0307337bff | 16 |
| drying-alt.jpg | 6ab61321e4dc6f000af692fe9aebf60a | 81f0000060e3e3e3 | 23 |
| leak-damage.jpg | c4937fdb815c5bf1da2c9ecf543fd252 | 3f3f3f1f1f206c68 | 13 |
| flood-storm.jpg | d6207ccddeb92830b50c6b1a2ab5e720 | 8740c0f0c8db5f30 | 22 |
| flood-storm-alt.jpg | 681c82dcb439ab7def32d8e5a788500b | 00003e7efc3cfeff | 20 |

0 exact md5 matches. No candidate matches any past-site photo.

## Videos downloaded and judged (10)

| Video | Result |
|---|---|
| jUabFiLsg-M — Armstrong, flooded house (1920×1080, 34s) | USED — hero + leak-damage |
| J6plwSo-KGw — Flood & Fire Solutions, basement redo (1920×1080, 94s) | USED — crew-work (+alt), captions cropped |
| X1bZJ9VbJRM — FOX 4, Fort Myers Shores after Ian (1280×720, 294s) | USED — flood-storm (+alt), LIVE bug cropped |
| URHh_OfdIMk — United Water, air movers (640×360, 87s) | FALLBACK only — drying (below spec) |
| yvLKqAEMp2w — The Flood Co., extraction ad (640×360, 38s) | FALLBACK only — drying-alt (dark crawlspace); rest of video is promo/text |
| 3tO5XoF-fJo — DFW Restoration, Dallas extraction (1280×720, 148s) | REJECTED — burnt-in captions on every usable frame (t=100 extraction, t=120 drying, t=40 demo); t=25 has caption + mirrored watermark; t=5 is a split-screen with text |
| YkmHOeQuQps — SERVPRO of N. Ft. Myers, water/mold home (1280×720, 48s) | REJECTED — big burnt-in text on every content frame + SERVPRO end cards with phone number |
| JMl0y-AlV54 — SERVPRO Blackwood NJ, pipe burst (648×480, 31s) | REJECTED — staged training-facility promo (indoor mock house), not a real job; ends with logo + phone card |
| GSRwglmFs5c — SERVPRO Montrose/Telluride, air movers (640×360, 66s) | REJECTED — talking-head equipment demo in a warehouse, not a job |
| 7O2ss4BC6D8 — Learn To Restore, balanced drying (640×360, 111s) | REJECTED — animated cartoon, no real footage at all |

## Download blockers (for the record)

YouTube's "Sign in to confirm you're not a bot" check blocked downloads
intermittently from this VM's IP — per-video, not per-account; some videos
passed while others failed in the same minute, and the block came and went
across rounds. Installed `yt-dlp` 2026.11.23 + Deno 2.9.8 (PO-token/JS
challenge support); tried web, android, tv, ios, mweb and web_embedded
clients, `--remote-components ejs:github`, and Invidious/Piped mirrors
(all 403/empty from this VM). Blocked despite retries:
ANsiGdDGyT8 (SERVPRO Fort Myers flash-flooding cleanup — the most on-brief
hero source), KNMiwSZpL3U (flood pump-out/extraction job), jr-2j699XF8
(Reuters, Ian flooded homes), BZ9UC10TXG8 (CBS, Ian Fort Myers),
647iEyKZIDE (Limitless Media, Ian storm damage Fort Myers),
ozqGvyTWeAg (CNBC, Ian surge timelapse), PAfydypzDHw (basement water
removal). A retry later — or `--cookies-from-browser` (NOT used here: no
authorisation in this task to use the user's logged-in browser session) —
may unlock them, especially ANsiGdDGyT8 for a stronger hero and jr-2j699XF8
for real surge water. A VM replacement mid-task also wiped the first
`yt-dlp` install (reinstalled; Deno survived in `~/.deno`).

## Files delivered

- `qa/images/candidates/hero.jpg`, `hero-alt.jpg`, `crew-work.jpg`,
  `crew-work-alt.jpg`, `drying.jpg`, `drying-alt.jpg`, `leak-damage.jpg`,
  `flood-storm.jpg`, `flood-storm-alt.jpg` — JPG quality ~85 (ffmpeg `-q:v 4`).
- `qa/images/IMAGE-REPORT.md` — this file.
- `qa/images/reuse_check.py` — reuse-check script.
- Working evidence kept in `qa/images/dl/` (frames + contact sheets only).
  All downloaded video files (`.mp4`) were deleted after frame extraction.
- Nothing was installed into `src/assets`, nothing geo-tagged, no site files
  edited, `~/workspace/fort-myers-php/` only read (hash corpus).
