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
