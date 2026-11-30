# Hunt round 3 — install adjudication (2026-11-30)

Capture task browser-task:647999b5 (11:13–11:31 PKT, Env 1, signed out throughout,
captions OFF) returned 2 candidates with caveats and 3 no-match slots. This round
adjudicated the 2 candidates. The 3 no-match slots (burst-pipe-hero,
privacy-policy-choices, water-removal-surge) went to illustrations in a separate,
parallel coordinator — NOT this round's work.

## Method note — where the frames came from

The browser task's screenshots (i142 for sewage-cleanup-containment, i144 for
water-removal-equipment) were never saved to disk: a filesystem search found no
image files created anywhere in ~/workspace or /tmp during the capture window
(11:13–11:32 PKT), and they are not in this coordinator's context.

- Slot 3 (sewage-cleanup-containment): the actual video was downloaded with
  yt-dlp (installed 2026-11-30 via pip; android client, format 18, 360p) and the
  frames extracted with ffmpeg — so the adjudication below is by viewed pixels
  at 100% of the real video frames.
- Slot 4 (water-removal-equipment): the video is bot-blocked for download on
  every client tried (android, ios, tv_embedded, web_safari, default format 18,
  android_creator — all "Sign in to confirm you're not a bot"; ios/web_safari
  report only storyboard images available). Its candidate could NOT be
  adjudicated by pixels here; it exists only in the parent's trajectory
  screenshot i144.

## Slot 1 — sewage-cleanup-containment — HELD (installed file wins, pixel-verified)

Candidate: Rn91_Rujiyw @0:04 (taping also at 0:14), "How Do You Fix Mold in a
School That's Still Open?" — downloaded (360x640 vertical source, 25s), frames
extracted at 0:04 and 0:14, viewed at 100%.

What the candidate frames show:
- @0:04: two men taping clear plastic sheeting over a doorway under a red EXIT
  sign — the taping moment IS there.
- @0:14: the sheet is up with a green tape border; the men are no longer taping
  (one holds a black hose/zipper) — not the taping moment.
- Both frames carry burned-in "Damage Log Ep. 28" text at the top (orange/black,
  legible) and a burned-in caption at bottom-center ("A WALL" at 0:04, "INSIDE A
  MACHINE" at 0:14).
- The men are NOT in protective suits — grey shirt + khaki pants, black t-shirt
  + khaki pants; no suits, no respirators, no gloves.
- Vertical 360x640 source: a 16:9 crop is a 360x202 band (1.78x upscale to
  640x360). The only band avoiding both burned texts (y approx 230–432) cuts
  the doorway top, the EXIT sign and the floor — a thin slice of torsos/arms
  taping plastic, with no doorway context.

Why HELD — the installed file wins on every count:
- The installed 640x360 file (round 2, BA4J1O0wsA8 @28), viewed at 100% this
  round, IS a technician in a white protective suit + respirator + yellow gloves
  taping clear plastic sheeting — close-up, sharp, well-lit, no burned text, no
  watermark. It matches its alt exactly.
- Ledger correction: batch 10's note ("the moment is NOT in this video")
  records the browser's sampling at 10s, 28–38s and 45s, but the installed
  round-2 file — extracted from the downloaded BA4J1O0wsA8 mp4 at t=28 — shows
  the suited technician taping plastic sheeting. The installed photo is the good
  view; this slot needs NO different video and NO re-capture. It joins the
  no-recapture held set.
- The candidate fails the alt's central claim ("in a protective suit") — an alt
  correction would have to drop it — and fails on burned text + vertical-source
  geometry.

Alt corrections: 0.

## Slot 2 — water-removal-equipment — NOT ADJUDICATED (no pixel access)

Candidate (browser-reported only, NOT verified by this coordinator):
p1Q8YrlQB1A @1:04 (extractor also working approx 1:00–1:30), "How Remove Water
From Flooded Basement" — portable HydroX Extreme Extractor working on brown
carpet in a basement room. Browser-reported caveats: 360p max (blurry /
low-resolution), red "R" channel watermark bottom-right, man talking to camera.
Alternate sWKeTurBCIw was rejected by the browser (product walkthrough, no
extractor working on carpet in 3:30–5:00).

Why not adjudicated:
- The browser task's screenshot i144 was never saved to disk and is not in this
  coordinator's context.
- Download blocked: yt-dlp tried 6 clients (android, ios, tv_embedded,
  web_safari, default format 18, android_creator) — all failed with YouTube's
  "Sign in to confirm you're not a bot" (ios/web_safari: only storyboard images
  available). No video file, no frame to view at 100%.
- Per the standing rule, browser watermark/quality claims are never acted on
  without pixel verification — so no install and no HOLD verdict on the
  candidate's quality.

Baseline (viewed at 100% this round): the installed 640x360 file (round 2,
OP30okjpCko @150) DOES show a portable carpet extractor on a flooded red carpet
in a hallway — the alt matches exactly. It is dark and somewhat soft (old
low-light phone video, per batch 10), but the scene, the red carpet and the
hallway are all correct. A candidate on brown carpet in a basement would need an
alt correction (red → brown, hallway → basement) even if installed.

Next step for this slot (parent's call): adjudicate from the trajectory
screenshot i144 (the parent holds it), or re-run the capture with the frame
delivered as a file, or hunt a different video. The slot is NOT ruled out and
NOT resolved — it stays in the "needs different video" set until pixels decide.

Alt corrections: 0 (nothing installed).

## Verification

- No src/ or public/ files changed (0 installs) — no build, no page verifiers,
  no probe, no screenshots (hunt-round-1 precedent: qa-only commit, no changed
  pages to render).
- Reuse net: not run — no new image files installed.
- Staged (untracked): qa/images/stage-hunt-round3/ — Rn91_Rujiyw.mp4 (360x640,
  25s, format 18), Rn91-004.jpg, Rn91-014.jpg (extracted frames viewed at 100%).

## Remaining (ledger-verified, as of this round)

100 rows: 83 done (73 full-res photos + 10 illustrations) + 17 held. The 17 held
= 1 excluded (contact-areas) + 11 no-recapture (installed photo is the good view
— now includes sewage-cleanup-containment) + 5 still needing different
videos/illustrations: burst-pipe-hero, privacy-policy-choices,
water-removal-equipment (unadjudicated candidate), water-removal-surge,
condo-leak-hero (its real photo stays unless the owner orders an illustration).

Note: a parallel illustration coordinator is working on burst-pipe-hero,
privacy-policy-choices and water-removal-surge at the same time as this round;
its commit may move those 3 slots from "needing" to "done" after this file was
written.
