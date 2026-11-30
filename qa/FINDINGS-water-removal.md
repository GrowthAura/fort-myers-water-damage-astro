# FINDINGS — /water-removal/ (page 2)

Build record: `qa/PROGRESS.md` (homepage + /water-removal/ built 2026-11-30 ~01:33 PKT,
verifier `qa/verify-water-removal.py` exit 0). This file was created during the round-2 image
integration to hold the page's image section; no separate build-findings file existed for it.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install.
Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts:
`qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`.
All files FALLBACK resolution (YouTube web client blocked full-res downloads; see
`qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates).
No geo-tags on this page (sitewide budget is 5, homepage only).
Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| water-removal-equipment.jpg | 640x360 | OP30okjpCko @ t=150 | A portable carpet extractor working on a flooded red carpet in a hallway | INSTALL as-is |
| water-removal-hero.jpg | 393x295 | Ti0BuZ354is @ t=30 (NOT t=20, no technician; NOT t=25, dark silhouette) | A flooded commercial space with a red wall, debris and standing water | INSTALL, alt corrected: no extraction wand visible in the pixels (see INSTALL-VERDICTS.md) |
| water-removal-surge.jpg | 640x360 | jr-2j699XF8 @ t=65 | Two people wading knee deep in brown floodwater on a flooded street in Lee County, Florida, after Hurricane Ian | INSTALL as-is |

## Images (full-res batch 1) — hero installed (logo + controls cropped out), 2026-11-30 <!-- images-fullres-batch1 -->

`water-removal-hero.jpg` replaced 393x295 with a 907x680 full-res frame
(Ti0BuZ354is @ 0:30, 1080p, cloud-browser batch 1). Crop (16,68,923,748): the
SERVPRO logo (leftmost x=1116) is cleared by the right edge; the progress bar
(rows y=759-762) is cleared by the bottom edge. Alt unchanged. Disclosed: the
worker's head is out of frame in the SOURCE at 0:30 (low camera angle) — the
video's own framing, not a crop artifact; no crop of this moment can include
his head. `width`/`height` on the img tag set from the real size. Crop viewed
at 100%: no logo, no progress bar, no controls. Verifier exit 0. Full batch-1
report: `qa/FINDINGS-fullres-batch1.md`.

## Images (full-res batch 10) — equipment + surge held (no usable frame), 2026-11-30 <!-- images-fullres-batch10 -->

`water-removal-equipment.jpg` HELD (640x360 stays). The browser found
the scene at 150-161s of OP30okjpCko (a portable carpet extractor on a
flooded red carpet in a hallway) but NO GOOD FRAME: every frame in the
segment is dark, shaky and motion-blurred (old low-light phone video).
No sharp, well-lit frame exists near 150s - do NOT re-capture at t=150;
this slot needs a DIFFERENT video.

`water-removal-surge.jpg` HELD (640x360 stays). The browser checked 10s,
30s and 65-79s of jr-2j699XF8 (a 98s Reuters clip): Sanibel aerial, Lee
County Sheriff aerial, and storm debris/damaged homes with people on dry
ground. NO two people wading knee-deep in brown floodwater on a flooded
street. The round-2 ledger timestamp was WRONG - do NOT re-capture at
t=65; this slot needs a DIFFERENT video.

Verifier exit 0. Full batch-10 report: `qa/FINDINGS-fullres-batch10.md`.

## Images (illustration round 4) — 2026-11-30
- water-removal-surge (640x360 round-2 frame replaced) — **1280x720 flat-3D ILLUSTRATION installed**. Honestly labelled as an illustration, NOT a photo. Hunt round 3's browser capture found NO good real frame: primary VcsWETLR4ag (vertical, boat/debris, no two people wading), alternate tJe1XL9aWdA (press conference/aerials, single wader only, burned yellow banners, Guardian watermark). Per the owner's standing order, a 3D illustration was generated instead (two people from behind, wading knee deep in brown floodwater on a flooded Florida street, single-story homes, palm trees, overcast sky). The first generation's water was only shin-deep, so a second generation was made with the water reaching up to the knees; the v2 frame was installed (v1 kept as an untracked source in `qa/images/illustrations/`). Viewed at 100%: faces not visible (hood + bucket hat, from behind), hands natural, no text, no logos, no phone; the right palm tree is slightly cut at the frame edge (acceptable framing, same class as areas-permits' cut palm). Disclosed: the v2 figures read slightly younger (shorts, backpacks, bucket hat) than v1's hooded adults, and the waterline is just below the knee on the right figure, shin on the left, mid-stride — it reads as knee-deep wading at display size. ALT CORRECTED (explicit, areas-permits precedent): OLD "Two people wading knee deep in brown floodwater on a flooded street in Lee County, Florida, after Hurricane Ian" → NEW "Two people wading knee deep in brown floodwater on a flooded street" — an illustration cannot show a specific place/event. EXIF ImageDescription only, no GPS/XMP, no AI metadata (fresh PIL save). Probe FAILURES: none (overflow 0 at 1440/390/320; figure loads at 1280x720, displays 1130x636 @1440, exact 16:9; desktop + mobile screenshots viewed, subjects whole and legible). Full report: `qa/FINDINGS-illustration-round4.md`.

## Hunt round 3 — install adjudication (2026-11-30)

Candidate p1Q8YrlQB1A @1:04 (browser-reported only, NOT pixel-verified):
portable HydroX Extreme Extractor working on brown carpet in a basement room;
browser-reported caveats: 360p max (blurry), red "R" channel watermark
bottom-right, man talking to camera. NOT ADJUDICATED — the browser task's
screenshot i144 was never saved to disk and is not in this coordinator's
context, and the video is bot-blocked for download on every client tried
(android, ios, tv_embedded, web_safari, default format 18, android_creator —
all "Sign in to confirm you're not a bot"). No install, no HOLD verdict on the
candidate's quality. Baseline viewed at 100% this round: the installed 640x360
file (round 2, OP30okjpCko @150) DOES show a portable carpet extractor on a
flooded red carpet in a hallway — the alt matches exactly; dark and somewhat
soft, but the scene, red carpet and hallway are all correct. A brown-carpet
basement candidate would need an alt correction even if installed. Next step
(parent's call): adjudicate from trajectory screenshot i144, re-run the capture
with the frame delivered as a file, or hunt a different video. Alt corrections:
0. Full round-3 report: `qa/FINDINGS-hunt-round3-install.md`.

## Illustration round 5 (2026-11-30)

- water-removal-equipment (640x360 round-2 frame replaced) — **1280x720 flat-3D ILLUSTRATION installed**. Honestly labelled as an illustration, NOT a photo. Hunt round 4's browser capture (browser-task:fa93badb, 2026-11-30 11:39-11:43 PKT) found NO usable real frame: primary Dv4dXqIhqnI (0:30, 1080p) contains NO live footage of any extractor working on flooded carpet — only graphic slides + a burned-in third-party phone "Helpline: (651) 304-6190" at the end; alternate oPgED8gk2X4 DOES have sharp extractor footage (~1:55, close-up on carpet/pad) but EVERY frame carries a legible third-party phone "(425) 279-7097" and a "HelpMeNow.com" banner, so no frame qualifies. Per the owner's standing order, a 3D illustration was generated instead (a technician seen from behind guiding a portable carpet extractor with a wide cleaning head across a flooded red carpet in a hallway, standing water glistening around the machine). Viewed at 100%: face not visible (from behind, cap on), hand on the handle natural, no text, no logos, no phone, no legible markings (the machine's dials/buttons are tiny and illegible). Alt UNCHANGED — the illustration shows exactly what it claims. EXIF ImageDescription only, no GPS/XMP, no AI metadata (fresh PIL save). Probe FAILURES: none (overflow 0 at 1440/390/320; figure loads at 1280x720, displays 1130x636 @1440, exact 16:9; desktop + mobile screenshots viewed, subjects whole and legible at mobile size). Full report: `qa/FINDINGS-illustration-water-removal-equipment.md`.
