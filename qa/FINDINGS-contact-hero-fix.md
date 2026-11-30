# Contact-hero fix — ghosted frame replaced (2026-11-30)

## The defect

The installed `public/images/contact-hero.jpg` (480x360, round-2 install) WAS
the dissolve-ghosted frame from video ANsiGdDGyT8: the technician's face is
doubled and the truck scene shows through him. A real defect, live since the
round-2 install. Found by the batch-3 coordinator (2026-11-30), verified by
viewing the installed file. The video has NO clean frame of the intended
scene (tech + tablet + Sunbelt Rentals truck + SERVPRO wrapped truck at a
Fort Myers home): 30s loads black, ~32s is the ghosted dissolve.

## The fix (parent's decision, option i)

Install the phone-free tight crop of the clean 28s frame from the same
video — a real photo, not an illustration (the slot holds a real photo; the
owner's illustration order covers slots with NO good real frame).

- Source: `20261130T022807.792553202Z/look.0.jpg` player frame
  (1348x705), cloud browser batch 3, ANsiGdDGyT8 @ 28s, 1080p.
- Crop: (0,0,850,638) of the player frame — truck front + technician
  walking. The third-party phone number "480-503-2090" sits at x~880 in the
  player frame and is excluded by measured rows (30px margin). The bottom
  cut at y=638 also excludes the progress bar and the "Pause K" tooltip.
- Installed: 850x638, JPG q85, no upscaling. EXIF ImageDescription
  "fortmyerswaterdamagerestoration.us" only; no GPS; no XMP.
- Alt corrected (from the pixels, hyphens only): "A SERVPRO wrapped truck
  with a technician walking beside it". The old alt ("A SERVPRO technician
  holding a tablet beside a Sunbelt Rentals truck and a SERVPRO wrapped
  truck at a Fort Myers home") named elements the new scene does not show —
  no tablet, no Sunbelt truck, no Fort Myers home claim.
- width/height updated to 850/638 in `src/pages/contact.astro`.

## Verification by viewed pixels

- Staged crop viewed at 100%: clean, sharp, well-lit. NO phone digits
  anywhere, no player chrome, no cursor, no watermark, no banner.
- Installed file re-viewed at 100% after install: same, clean.
- Composition note: the technician's lower legs are cut at the bottom edge
  (mid-stride, cut around the shins) — acceptable for a 4:3 hero crop.
- Disclosure: the SERVPRO logo on the truck hood is visible — vehicle
  branding inherent to the photo, same class as the batch-2 TRAMEX and
  batch-3 Dri-Eaz equipment labels (disclosed, not a channel watermark).
- A thin green vertical sliver at the far left edge is the edge of the
  neighbouring vehicle in the scene — part of the photo, not a defect.

## Reuse net (fresh disk reads)

- md5 + 8x8 aHash vs the 99 PHP images: 0 exact matches; nearest aHash
  distance 20 (kinds-ceiling-leak.jpg).
- md5 + aHash vs the 106 installed Astro images: 0 exact matches; nearest
  distance 15 (water-heater-leak-hero.jpg). No close flags.

## Verification

- `npm run build` exit 0 (34 pages).
- `qa/verify-contact.py` exit 0, FAILURES: none.
- Playwright probe `qa/images/probe-contact-hero-fix.py` (throwaway server
  :8934, killed by PID): overflow 0 at 1440/390/320; hero loads complete
  with natural size 850x638.
- Screenshots viewed: desktop hero-zone (`qa/shots/contact-hero-fix/
  contact-desktop-hero.png`) + mobile-390 top
  (`qa/shots/contact-hero-fix/contact-mobile390.png`) — hero renders sharp
  in place, no ghosting, no defects; H1 has no digits; Call button and
  "Answered 24/7" badge clean.

## Commit

Local only, on top of batch-3 `e6e254e`. NOT pushed (goes in a later push
with the batch-2 + batch-3 commits).
