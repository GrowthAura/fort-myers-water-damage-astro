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
