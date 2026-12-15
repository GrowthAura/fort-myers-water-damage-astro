# GROUP 1 — METERS hunt+stage manifest (2026-12-15)

Hunt+stage only. No install, no public/ or src/ writes, no commit. Rejection/kill lists in
qa/FINDINGS-illustrations-to-real.md read first; none of the banned IDs (28447774, 8488031,
4092030, 40440114, 8624464, 12478164, 20780451, 6000678, 29003660, 10451132, 3615721,
15798784, 28447755) was re-staged. No live browser/YouTube used. Every candidate below was
viewed at 100% (muse.read), edges/corners included.

Result: **1 staged (estero-season, with caveat), 5 no-candidate.**

## Searches tried (all slots)

- Pexels via web search: "Pexels moisture meter wall photo", `"moisture meter" site:pexels.com`
  (no results), "Pexels hygrometer humidity meter wall", "Pexels damp wall mold water damage",
  "Pexels home inspection moisture/inspector device", RDNE inspection series.
- Wikimedia Commons via web search: "moisture meter", Feuchtemesser, Holzfeuchtemessung /
  Baufeuchtemessung, vochtmeter, Wasserschaden Wand/Decke, "water damage" wall/ceiling/mold,
  ceiling water stain.
- Local: qa/images/candidates, candidates2 (all meter-slot files 360–640px wide — below every
  target except drying-moisture), dl2 frame sheets uSr-cdld2Sc, 6r1Rs6TcLAQ, XEG6wl3htec
  (all 640x360 frames), ledger-round2.md meter lines.

## Candidates viewed and rejected (why)

- **Wikimedia File:Feuchtemesser.jpg** (Ralf Pfeifer, CC BY 4.0, 1562x2010): two yellow digital
  wall-moisture meters on a white background — product shot, no wall/baseboard/damp surface.
  Wrong scene for every slot. REJECT.
- **Wikimedia File:Holzfeuchtemessung.jpg** (HansESchmidt, CC0, 2400x1600): real digital meter
  reading 96.6 with probe in a moldy green window sill, no people. Surface is a rotten sill,
  not a damp wall/baseboard/tile. Wrong place. REJECT.
- **Pexels 32497162** (Kathleen Austin Kuhn, 5472x3648): senior man kneeling, hand holding meter
  to bathroom tile floor — people/hand, fingers flank the meter so no clean crop. ALSO reuse:
  live on Plano 3 as moisture-meter-floor-32497162.webp (your_files/plano3-combined-round-
  image-audit-log.txt:139,239; fort-myers-next8-fixes.md:112). REJECT (people + reuse).
- **Pexels hygrometers** (12282727 Sofia Guzeva wall hygrometer; Doğan Alpaslan Demir analog
  hygrometer): air-humidity dials, NOT material moisture meters. Wrong instrument for
  insurance-hero/adjuster (analog moisture meter). REJECT.
- **Local frames**: drying-moisture candidate (hand + REL meter at baseboard/pipe), uSr-cdld2Sc
  analog Tramex (hand in every meter frame), 6r1Rs6TcLAQ slab meter (gloved hand in every
  frame, burned-in captions/phone), XEG6wl3htec ceiling (man + hand), candidates2
  about-guides/insurance/estero/slab files all ≤640px. People + below target dims. REJECT.
- **Wikimedia File:Water_Damage.JPG** (Ed!, 3072x2304): faint stain on textured ceiling, grainy,
  half the frame blank wall — stain barely readable. REJECT for estero-season (quality).
- **Wikimedia File:Ceiling_sheetrock_damaged_by_water_so_paint_was_peeling.jpg** (Tomwsulcer,
  CC0, 931x678): below 1351x760 target, no upscale allowed. REJECT.

## Per slot

### about-guides 1458x820 (moisture meter vs damp wall) — NO CANDIDATE
No free-licensed no-people photo of a meter against a damp wall exists in Pexels/Wikimedia
results; local frames show a technician/hand and are 640px. Illustration stays unless a
browser/YouTube hunt finds a meter-alone frame.

### drying-moisture 640x360 (meter at baseboard) — NO CANDIDATE
Only exact scene is the local hand-held frame (people). No no-people baseboard meter photo found.

### insurance-hero 933x700 (analog moisture meter) — NO CANDIDATE
No analog material-moisture-meter photo without a hand; Pexels analog finds are hygrometers
(wrong instrument). Local Tramex frames: hand + 640px.

### insurance-adjuster 1372x710 (moisture meter horizontal) — NO CANDIDATE
Same pool as insurance-hero; nothing horizontal, hand-free, and ≥1372px wide.

### slab-leak-signs 1100x529 (digital meter at baseboard/tile) — NO CANDIDATE
Pexels 32497162 is the scene but has a man/hand and is live on Plano 3 (reuse). Local
6r1Rs6TcLAQ frames: gloved hand + captions + 640px.

### estero-season 1351x760 (stained ceiling / meter on stain) — STAGED (caveat)
- Source: Wikimedia Commons File:Ceiling_water_damage.jpg by Atomicdragon136,
  https://commons.wikimedia.org/wiki/File:Ceiling_water_damage.jpg — CC BY (attribution;
  Denver credits list it as CC BY 3.0). Original 3264x2448.
- Staged: qa/images/all-real-2026-12-15/group1/estero-season/wikimedia-Ceiling_water_damage-Atomicdragon136.jpg
  (1920x1440 JPEG, 589,286 bytes, md5 f2a4290037c441810f24c1b87add3a4f, downloaded from
  thumb.wikimedia.org CDN URL returned by browser.open).
- Pixels (viewed 100% incl. corners): real photo, NO people; large brown water stain spread
  across a white acoustic ceiling tile, metal grid, cream tiled walls below/right.
  **CAVEAT for adjudicator: drop-tile (commercial-style) ceiling, no meter in frame** — the
  stain itself is exact, the ceiling type differs from the illustration's smooth ceiling.
- Proposed alt: "A large brown water stain spread across a white acoustic ceiling tile above
  cream tiled walls"
- Crop plan: crop (0,0,1920,1080) → resize 1351x760 (downscale only). Crop preview viewed:
  stain fully in frame, no people at edges.
- Reuse: text-log grep (md/txt/json/html, excl. fort-myers-astro) for Ceiling_water_damage /
  Atomicdragon136 — no site-log hits (only agent transcript files; your_files grep clean).
  md5 vs public/images/*.jpg: no duplicate. CLEAR.

## Reuse summary
Precise ID/filename grep across ~/workspace text logs (excluding fort-myers-astro) for
32497162, Feuchtemesser, Holzfeuchtemessung, Ceiling_water_damage, Atomicdragon136:
32497162 = Plano 3 reuse (killed); others no site-log hits. Staged file md5 unique vs
public/images.
