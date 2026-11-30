# FINDINGS — Image integration, all 34 pages (round 1 + round 2) — LOCAL ONLY

Date: 2026-11-30. Integrator: subagent 8b7d4fff. Nothing pushed or deployed; all work local.

## Verdict

**103 of 104 image slots installed and verified. 1 slot empty (slot 24, vacant-home-rooms) after
exhaustive hunting — see below. All 34 page verifiers exit 0 after the install. All 34 desktop
full-page + 34 mobile-top screenshots viewed with own eyes: every installed image renders in its
slot, undistorted; overflow 0 at 1440/390/320 on all 34 pages; FAQs all open; footers 4-column clean.**

## Scope and counts

- Sitewide slots: **104** (homepage 5 + 33 inner pages x 3).
- Installed: **103** (4 round-1 homepage frames + 99 round-2 files).
- Empty: **1** — slot 24 `vacant-home-rooms.jpg` ("Room-by-Room Return Check"). The figure is gated
  by existsSync, so the section renders with its table only and NO broken-image placeholder appears
  (verified in the vacant-home desktop screenshot and by `grep -rl vacant-home-rooms dist/` = 0).
- Geo-tags: **5/5, all on the homepage** — the budget is COMPLETE. Zero geo-tags on any inner page.
- Alt texts: **0 em/en dashes in dist** (verified by grep; the 0-dashes gate in all 34 verifiers passes).
- All dist img files exist (`missing: NONE`); 103 unique img refs in dist + 3 @2x srcset-only files.

## Homepage — round 1 (4 frames, installed earlier this session)

| file | installed px | source | geo-tag |
| --- | --- | --- | --- |
| hero.jpg (+ hero@2x.jpg 990x742) | 495x371 | Armstrong video jUabFiLsg-M t=0:08 | YES |
| crew-work.jpg (+ crew-work@2x.jpg 1400x780) | 1132x631 | Flood & Fire video J6plwSo-KGw t=0:28 | YES |
| leak-damage.jpg (+ leak-damage@2x.jpg 1920x1080) | 1132x637 | Armstrong video jUabFiLsg-M t=0:03 | YES |
| flood-storm.jpg (1x only, native 1280x610) | 1132x540 | FOX 4 video X1bZJ9VbJRM t=0:30 | YES |

Coordinates (real, geocoded 2026-11-30): **3560 Work Dr, Fort Myers, FL 33916 → lat 26.62038,
lon -81.84318** (map.geocode FULL_ADDRESS match, relevance 100; reverse-geocode round-trip confirmed
the same address). All 4 files re-read after tagging: GPS decodes to 26.62038, -81.84318 on all 4.
ImageDescription "fortmyerswaterdamagerestoration.us" on all 7 homepage files (incl. @2x, which carry
the name only, NO GPS). No XMP bytes anywhere.

Caveats, all disclosed: hero shows no extractor; crew-work is a Michigan job per narration (no place
markers visible in the pixels); leak-damage is the same Armstrong walkthrough as the hero (different
room, no shared landmarks); flood-storm is aftermath, no standing water. Alt texts verified against
the pixels (hero alt corrected from "being extracted", which the pixels contradict).

## Homepage drying frame — the 5th geo-tag (round 2, slot 1)

- `drying.jpg` — 640x360, source `8R7hLGBumgU` @ t=20 — "Two blue air movers and a dehumidifier
  running in a room with flood cut walls and floor drying mats". GPS tagged 26.62038, -81.84318
  (verified by re-read; the ONLY round-2 file with GPS). ImageDescription on all 99 round-2 files.
- This completes the geo-tag budget: **5/5**. No further geo-tagging anywhere without the owner's word.

## Round 2 — the 99 files (slots 1–100 minus slot 24)

- Sourced by hunter subagent 7e5babf2 (`qa/images/IMAGE-REPORT-2.md`, 419 lines): real YouTube
  job-video frames, every finalist viewed full-size, every crop re-viewed clean, all free of captions,
  watermarks, logos and phone numbers. No frame delivered twice.
- Viewed full-size personally by the integrator (16 batches, slots 1–100) and recorded in
  `qa/images/INSTALL-VERDICTS.md`: **90 INSTALL as-is; 5 INSTALL with CORRECTED alt; 4 INSTALL with
  EXTRA CROP at install; 0 whole-frame rejections; 1 EMPTY (slot 24).**
- Corrected alts (hunter draft contradicted by the pixels): slot 2 water-removal-hero (no extraction
  wand visible; commercial space, not a home); slot 20 cast-iron-pipe-hero (no brick house in the tight
  trench crop); slot 81 fort-myers-beach-reentry (man wears a WHITE SHIRT, not a white Tyvek suit);
  slot 89 about-hero (no blue dehumidifier visible, orange air mover only); slot 96 terms-use (report
  description was copied from another moment of the same video; alt corrected to the delivered pixels).
- Extra crops at install, all re-viewed clean after install: slot 23 vacant-home-hero (bottom +5%,
  caption-letter tops cleared); slot 33 slab-leak-signs (bottom +4%, caption-bar strip cleared);
  slot 36 flood-cleanup-reentry (16:9 box crop y=140–342 of the vertical 360x640 frame; respirator +
  eyes preserved, top of head slightly clipped — disclosed); slot 79 bonita-springs-services
  (bottom +2%, caption-bar strip cleared).
- Install: `qa/images/install-round2.py` (Arizona venv python). Byte-copy except the 4 cropped files
  (PIL crop + q85 save); no upscaling anywhere; EXIF via piexif (ImageDescription on all 99, GPS only
  on drying.jpg); every img tag's alt + width/height set from the installed file's REAL pixel size;
  dirty-page guard (refuses to edit any page file dirty in git except index.astro, which was mine).
  Two bugs caught and fixed in the script before the successful run: a `global`/`nonlocal` scoping bug
  in the img-replacement closure, and a ROOT path that went up two levels instead of three (first run
  failed on the first file's existence check, before any edit — nothing was half-installed).

## FALLBACK disclosure — read this first

**All 99 round-2 files are FALLBACK resolution. 0 are spec-filled.** The YouTube web client is blocked
for full-resolution downloads (SABR-only streaming / "Only images are available for download" even with
a valid PO token). The Android client works but serves only format 18 (640x360). A web-client retry test
on 2026-11-30 (~04:0x PKT, video 8R7hLGBumgU) was STILL BLOCKED — the block has not rotated.

What that means in practice:
- Figures: mostly 640x360 sources in 1132px-wide slots = ~1.77x CSS upscale; soft on desktop, fine on
  mobile (342px @390). Heroes: mostly 480x360 in 495x371 slots = ~1.03x, imperceptible.
- Softest heroes: cabinets-hero.jpg (202x151, 2.45x upscale — visibly soft at desktop size, disclosed);
  flood-cleanup-hero.jpg (345x259, 1.43x).
- The install decision (mine, to disclose to the parent): install the fallbacks as-is at native
  resolution, NO upscaling, because the owner's no-empty order is explicit ("koi khali na chorna") and
  every slot carries exact replacement coordinates (video ID + timestamp in the ledger below) for a
  full-res re-download the moment the web client unlocks. Nothing goes live without his word anyway
  (local only).
- Replacement: re-run `qa/images/dl2/ytweb.sh` (wrapper ready) against the ledger's video ID +
  timestamp per slot, then re-crop with `qa/images/dl2/assemble.py` and re-run the install script.
  Do NOT re-hunt: the picks are already judged; only the resolution changes.

## Slot 24 EMPTY — full hunt log (summary; full log in INSTALL-VERDICTS.md)

`vacant-home-rooms.jpg` — "Room-by-Room Return Check" — NO usable frame after 8 videos + 2 searches.
Hunter's 4: (see IMAGE-REPORT-2.md). Integrator's 4: hBVIO1EFaOg (ServiceMaster SRQ — illustrative 3D
graphics + floor-plan diagrams + burnt-in captions, not real job footage); bFaja-I9yFc (Mr Dry Out,
Clearwater snowbird condo return — real walkthrough but dark/shaky old .wmv; 5 -ss candidates + 2
exact-frame candidates all rejected: dark, captioned, watermarked, blurry); ycKJUi069n0 (Safe Home
Management, Boca Raton home watch — polished stock-photo promo, captions + watermark on every frame,
no water damage); e7nGhQxy9a4 (Anytime Plumbing vacation-home maintenance — talking-head + stock
images, huge burnt-in yellow captions, no room inspection). It needs a NEW video (a real room-by-room
inspection walkthrough of a vacant/seasonal home); a re-download cannot fix it because no frame exists.

## Reuse check (fresh disk reads, on the installed set)

`qa/images/reuse_check.py public/images/*.jpg` (106 files: 99 round-2 + 7 homepage):
- **0 exact md5 matches** vs the 99 images under `fort-myers-php/out/`.
- 8 CLOSE flags (aHash <= 10), ALL adjudicated false positives by full-size viewed pixels — same 8 the
  hunter found, re-confirmed by the integrator's own viewing (e.g. cabinets-drying vs
  hero-water-heater-leak, dist 4: a bathroom vanity vs a water heater in a garage — different images;
  the aHash collision is two mostly-white images). 98 files "no match" (nearest dist > 10).
- Self-net: one REAL near-duplicate caught pre-install (cost-sizes vs slab-leak-drying, same video 10s
  apart) and fixed by replacing slot 34 with a frame from a different video (0INQhLXmkCs f004).
- Note: installed md5s differ from the hunter's file table for the 4 cropped files and for all files
  (piexif EXIF insert changes bytes); aHash values are unchanged, confirming the pixels are identical.

## Verifiers (after rebuild)

- `npm run build`: 34 pages built, exit 0.
- All **34 verifiers exit 0** (verify-homepage.py + verify-<slug>.py for all 33 inner pages).
  (Correction: earlier follow-ups said "35 verifiers" — there are 34 pages and 34 verifiers.)
- Dist-wide: **0 em/en dashes** in dist/; all dist img files exist; vacant-home-rooms 0 refs in dist.

## Layout probe (Playwright, preview :8901, identity verified by title + drying.jpg 200)

- **Overflow: NONE** — scrollWidth == innerWidth at 1440/390/320 on all 34 pages.
- **Images: 103/103 loaded** (naturalWidth > 0) after the v2 fix (see below); 0 unloaded.
- **Ratio: 1 flag, explained, not a defect** — vacant-home-hero.jpg natural 421x300 (1.403:1) vs
  displayed 495x371 (4:3). The hero CSS is `aspect-ratio:4/3; object-fit:cover`, so the image is
  CROPPED to 4:3, not distorted. Confirmed visually: the man + futon are fully visible, nothing
  important cut.
- v1 shoot artifact (caught by the integrator, fixed, re-shot): the first shoot measured 36 lazy
  figures as nw=0 and the full-page screenshots showed blank figure slots — the lazy images had not
  loaded when the shutter fired. v2 resizes the viewport to the full page height and waits 2s before
  measuring/shooting; all 103 then loaded and rendered. A single 404 during a parallel rebuild means
  re-check after a minute (verification-race lesson), never report the page missing.
- Tooling bug caught in-round: the v2 shoot script and the slicer both computed the project root with
  three dirnames (correct for qa/images/ scripts, wrong for qa/ scripts) and wrote to
  ~/workspace/qa/shots/round2/ instead of the project dir. Caught by the file counts, all 120 v2 files
  moved into the project dir, stray dir removed, both scripts fixed (two dirnames). The v1 screenshots
  (blank lazy figures) were overwritten by v2.

## Screenshot review (viewed with own eyes)

- Desktop full-page: 34/34 viewed (720-wide downscales of the v2 shots; tall pages in slices).
  Every installed image renders in its slot, undistorted. FAQs all open. Footers 4-column clean.
  Footer NAP identical on every page viewed (Fort Myers Water Damage Restoration Pros /
  239-356-3708 / 3560 Work Dr, Fort Myers, FL 33916, USA).
- Mobile top @390: 34/34 viewed. H1 + lede + Call button render, no overflow. Hero images sit below
  the fold on mobile (stacked layout) — verified on desktop + individually at full size.
- Per-page desktop verdicts: home PASS 5/5; water-removal PASS 3/3; drying PASS 3/3; sewage-cleanup
  PASS 3/3; ac-leak PASS 3/3; ceiling-leak PASS 3/3; condo-leak PASS 3/3; cast-iron-pipe PASS 3/3;
  vacant-home PASS 2/3 + slot 24 correctly absent; burst-pipe PASS 3/3; mobile-home PASS 3/3;
  slab-leak PASS 3/3; flood-cleanup PASS 3/3; water-heater-leak PASS 3/3; appliance-leak PASS 3/3;
  floors PASS 3/3; cabinets PASS 3/3; commercial PASS 3/3; first-hour-checklist PASS 3/3 (step 10
  renders "10", not "010" — the shared step-counter fix holds); insurance PASS 3/3; cost PASS 3/3;
  cape-coral PASS 3/3; north-fort-myers PASS 3/3; lehigh-acres PASS 3/3; areas PASS 3/3 (see weakest
  pick below); estero PASS 3/3; bonita-springs PASS 3/3; fort-myers-beach PASS 3/3; contact PASS 3/3
  (images only — see timing note); how-it-works PASS 3/3; about PASS 3/3; privacy-policy PASS 3/3;
  terms PASS 3/3; disclaimer PASS 3/3.
- Timing note: these screenshots are from the 23:34 build (my images). The contact-map coordinator
  edited contact.astro at 23:51 (map embed after the Contact Details table) — the map is NOT in these
  screenshots; that coordinator verified it separately (verifier exit 0, 83 PASS). The breadcrumb
  retrofit had not landed when these were shot (no /areas/ links in the 6 area pages yet); the sweep
  coordinator re-verifies after it lands.
- Pre-existing, not image defects (noted, not fixed — out of scope): the fixed floating call pill
  overlaps whatever sits under it in full-page screenshots (footer headings, hero CTA) — that is its
  designed fixed-position behaviour; the homepage Google Maps iframe renders as a dark box in VM
  headless Chromium (tunnel blocked; loads live).

## Weakest picks and disclosures (for the owner's call)

- **areas-permits.jpg (slot 72) — weakest installed frame**: caught mid-dissolve; translucent ghosting
  in the top third (houses overlaid on the street scene). Main subject (street + truck) is clear.
  Replacement coordinates in the ledger; a re-pick from the same video at a non-dissolve timestamp
  would fix it.
- **cabinets-hero.jpg (slot 47) — softest hero**: 202x151 source, 2.45x upscale to the 495px slot.
  Recognizable, not distorted, but visibly soft on desktop.
- **Same-video concentration (disclosed, last-resort rule)**: ANsiGdDGyT8 across 6 generic slots,
  GUecuymrTVM across 5, COvfTSpnWrU across 5 — concentrated in the hub/legal slots (71–73, 83–85, 87,
  89–90, 92–100). No frame used twice; different moments/rooms where possible.
- **Place disclosures (video-proven, alt does not claim otherwise except where noted)**: crew-work
  Michigan (narration); estero-hero Brooklyn, NYC; estero-pays Charlotte, NC; cape-coral-water Texas
  (no place marker in the frame); bonita-springs-hero Imperial River (video-proven, alt claims it on
  the same precedent as flood-storm.jpg); flood-storm Fort Myers Shores (video-proven).
- **Branding visible**: burst-pipe-drying.jpg shows "DRI-EAZ" branding on the mat (staged demo,
  uncroppable, disclosed); about-work.jpg shows a RIDGID wet-vac logo; lehigh-acres-services.jpg shows
  RIDGID air movers (equipment branding in-scene, not a watermark).
- **Corner slivers** (unreadable fragments, installed as-is): slots 12, 19, 40, 56, 58 (tiny
  black/white slivers at the bottom-right corner).
- **cabinets-drying.jpg (slot 49)**: black letterbox bars left/right are part of the file (vertical
  video); cropping them would leave a ~360px square, worse for a 16:9 slot — delivered as-is.
- **insurance-adjuster.jpg (slot 58)** is a near-duplicate of slot 56 (same video, adjacent timestamp,
  same meter and wall) — disclosed.
- **appliance-leak-drying.jpg (slot 43)**: shows a box fan being set up on a wet carpet. The drying
  page's point is that box fans ALONE are not enough; the frame shows a fan in use during cleanup —
  real and relevant, alt is honest about it.

## Ledger (99 round-2 files)

| slot file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| about-guides.jpg | 640x360 | GUecuymrTVM @ f015 (t≈140) | A technician holding a phone showing a photo of a moisture meter reading | INSTALL as-is |
| about-hero.jpg | 336x252 | 0INQhLXmkCs @ f006 (t≈25) | An orange air mover on a concrete slab floor | INSTALL, alt corrected: no blue dehumidifier visible, orange air mover only (see INSTALL-VERDICTS.md) |
| about-work.jpg | 480x260 | 5Vl67YD38fQ @ f005 (t≈20) | Two workers in a basement room with an orange wet vacuum and a green dehumidifier and flood cut baseboards | INSTALL as-is |
| ac-leak-ceiling.jpg | 640x360 | qAxJb0J1HH0 @ f002 (t≈10) | A long water stain streak on a white ceiling | INSTALL as-is |
| ac-leak-hero.jpg | 480x360 | UhdEyTKozII @ f003 (t≈20) | A hand touching a rust stained condensate drain pan under a ceiling air handler | INSTALL as-is |
| ac-leak-mapping.jpg | 640x284 | 6LHEO6giT2A @ f001 (t=0) | A hand holding a thermal camera showing a thermal image of a wall | INSTALL as-is |
| appliance-leak-drying.jpg | 640x360 | zpZH6OFPBFA @ f028 (t≈270) | A hand carrying a white box fan onto a carpeted floor next to a wood vinyl plank floor | INSTALL as-is |
| appliance-leak-hero.jpg | 432x324 | hAdoGHGpYjY @ t=115 (corrected from t=8, a blurry mess) | A green tub full of murky water on a wet concrete floor with a black hose and a white washer at the edge | INSTALL as-is |
| appliance-leak-shutoff.jpg | 640x360 | B1qNLj2Ovbk @ t=25 | A washer supply valve box with red and blue valves, black hoses and a white drain pan below | INSTALL as-is |
| areas-areas.jpg | 640x360 | jr-2j699XF8 @ t=55 | A woman standing on a flooded porch with floodwater and damaged palms behind her in Lee County, Florida | INSTALL as-is |
| areas-hero.jpg | 480x360 | ANsiGdDGyT8 @ f008 (t≈35) | A gutted room with flood cut walls and a bathtub in Fort Myers | INSTALL as-is |
| areas-permits.jpg | 640x360 | ANsiGdDGyT8 @ f006 (t≈25) | A SERVPRO truck on a flooded residential street in Fort Myers | INSTALL as-is |
| bonita-springs-hero.jpg | 480x360 | h-YUmmO8ZFs @ f002 (t≈10) | A Bonita Springs home surrounded by floodwater with water reaching the walls and boarded windows | INSTALL as-is |
| bonita-springs-river.jpg | 499x360 | h-YUmmO8ZFs @ f007 (t≈60) | A woman in waders photographing a flooded street with blue dumpsters floating | INSTALL as-is |
| bonita-springs-services.jpg | 550x282 | 22nuvW5z1tQ @ f006 (t≈25) | A living room being dried with furniture in plastic sheeting, a worker with a blue air mover and a stained ceiling above | INSTALL, extra crop at install: bottom +2% to clear caption-bar strip; re-viewed clean (see INSTALL-VERDICTS.md) |
| burst-pipe-drying.jpg | 640x360 | 7sjMewv3wJg @ t=20 | A man laying out black floor drying mats with a yellow hose in a kitchen | INSTALL as-is |
| burst-pipe-hero.jpg | 480x360 | OP30okjpCko @ f009 (t≈80) | A person bent over under a bathroom sink cabinet with water spraying out | INSTALL as-is |
| burst-pipe-pipes.jpg | 640x360 | A5ADFInxg4s @ t=120 | White PVC drain pipes with red PEX pipe behind them in an opened ceiling | INSTALL as-is |
| cabinets-box.jpg | 640x360 | -epwO5ZawjM @ t=10 (corrected from t=8, a blurry hand on a countertop) | A swollen brown particleboard edge under a vanity countertop with water droplets on the cabinet door below | INSTALL as-is |
| cabinets-drying.jpg | 640x360 | vZlz3D_gt3Y @ f006 (t≈25) | A bathroom vanity with cabinet doors open and a black air mover on the floor in front | INSTALL as-is |
| cabinets-hero.jpg | 202x151 | 3GpzCWyD4Yw @ t=2 (corrected from t=10, blurry and washed) | A white kitchen cabinet with a swollen brown MDF core exposed at the bottom edge of a door | INSTALL as-is |
| cape-coral-hero.jpg | 480x360 | gF-M9Kx5ojA @ f011 (t≈100) | A square hole cut through tile flooring into a concrete slab with muddy water at the bottom | INSTALL as-is |
| cape-coral-water.jpg | 640x320 | cOkqhYAlu4U @ f021 (t≈200) | A flooded drinking water meter box in grass with brown water and the meter visible | INSTALL as-is |
| cape-coral-zip.jpg | 640x360 | MJW2b4WY6Bo @ f006 (t≈50) | A Cape Coral canal with slab homes, screened lanais, docks and boat lifts | INSTALL as-is |
| cast-iron-pipe-camera.jpg | 640x295 | LFIcRlAOFw0 @ f003 (t≈20) | A sewer camera view looking down a dark scaled and corroded cast iron drain pipe | INSTALL as-is |
| cast-iron-pipe-cleanup.jpg | 480x260 | 5Vl67YD38fQ @ t=60 | A technician carrying flood cut drywall past exposed studs with a dehumidifier and a wet vacuum | INSTALL as-is |
| cast-iron-pipe-hero.jpg | 360x270 | 9x3THMb7bfI @ t=35 | A trench with a new white PVC elbow and an old dark cast iron pipe stub | INSTALL, alt corrected: no brick house visible in the tight trench crop (see INSTALL-VERDICTS.md) |
| ceiling-leak-drying.jpg | 640x360 | jg45cIRuBHM @ t=25 | A blue air mover on a tile floor against a wall with a black floor drying mat | INSTALL as-is |
| ceiling-leak-hero.jpg | 480x360 | kMcbTJaVPuU @ t=230 | A white ceiling with a dark square hole and brown water stains around it | INSTALL as-is |
| ceiling-leak-sagging.jpg | 544x360 | UerSWuet54Y @ t=570 | A ceiling panel sagging down with a large brown water stain | INSTALL as-is |
| commercial-arrival.jpg | 638x360 | CtNsrCV_R3k @ t=28 | A crew member cutting drywall in an office hallway with plastic containment and a grey air mover in the foreground | INSTALL as-is |
| commercial-buildings.jpg | 638x360 | CtNsrCV_R3k @ t=5 (corrected from t=15, a caption bar and building icons mid frame) | An office room with a plastic containment barrier taped over a doorway, a dark wet floor and debris at the left | INSTALL as-is |
| commercial-hero.jpg | 354x266 | CtNsrCV_R3k @ t=10 | An office with plastic containment taped over a doorway and a person at the right | INSTALL as-is |
| condo-leak-drying.jpg | 640x331 | uSr-cdld2Sc @ f013 (t≈120) | A blue dehumidifier in a bathroom with a toilet and bathtub behind it | INSTALL as-is |
| condo-leak-hero.jpg | 480x360 | A5ADFInxg4s @ t=12 | A wet ceiling bulge with a water droplet forming and running down | INSTALL as-is |
| condo-leak-units.jpg | 640x360 | kMcbTJaVPuU @ t=210 | An opened wall cavity with a black cast iron drain pipe and wet stained studs | INSTALL as-is |
| contact-areas.jpg | 480x273 | x2cECG1pOBg @ f006 (t≈25) | A flooded deck and lounge chair at a home in North Fort Myers | INSTALL as-is |
| contact-hero.jpg | 480x360 | ANsiGdDGyT8 @ f007 (t≈30) | A SERVPRO technician holding a tablet beside a Sunbelt Rentals truck and a SERVPRO wrapped truck at a Fort Myers home | INSTALL as-is |
| contact-ready.jpg | 640x360 | GUecuymrTVM @ f009 (t≈80) | An empty apartment being dried with a technician, dehumidifiers and air movers | INSTALL as-is |
| cost-hero.jpg | 480x360 | jg45cIRuBHM @ t=5 | Three blue air movers and a blue dehumidifier on a tile floor in an office with black floor drying mats | INSTALL as-is |
| cost-questions.jpg | 640x360 | HE9aVU_9D-A @ f010 (t≈90) | A man adjusting a yellow air mover on a hardwood floor with a blue dehumidifier behind him | INSTALL as-is |
| cost-sizes.jpg | 576x280 | 6r1Rs6TcLAQ @ t=30 | Two blue air movers and a blue dehumidifier on a tile floor with plastic sheeting on furniture | INSTALL as-is |
| disclaimer-hero.jpg | 480x360 | COvfTSpnWrU @ f013 (t≈120) | A gutted room with exposed studs and piles of insulation after a flood | INSTALL as-is |
| disclaimer-questions.jpg | 640x360 | ANsiGdDGyT8 @ f013 (t≈60) | A man on the phone at a desk and a woman on the phone with a tablet | INSTALL as-is |
| disclaimer-safety.jpg | 640x360 | BA4J1O0wsA8 @ f006 (t≈25) | A technician in a white protective suit, a respirator and yellow gloves working on a wall in a basement | INSTALL as-is |
| drying-equipment.jpg | 640x360 | 9kcCq0y3evw @ t=40 | A dehumidifier and a yellow hose beside a flood cut wall in a room being dried | INSTALL as-is |
| drying-hero.jpg | 480x360 | 8R7hLGBumgU @ t=35 | A blue air mover and a blue dehumidifier drying a room with flood cut walls | INSTALL as-is |
| drying-moisture.jpg | 640x360 | HE9aVU_9D-A @ f020 (t≈190) | A hand holding a moisture meter against a wall at the baseboard | INSTALL as-is |
| drying.jpg | 640x360 | 8R7hLGBumgU @ t=20 | Two blue air movers and a dehumidifier running in a room with flood cut walls and floor drying mats | INSTALL as-is |
| estero-hero.jpg | 360x270 | 22nuvW5z1tQ @ f001 (t≈0) | A damaged apartment ceiling with a hole, water stains, peeling paint and a bucket hanging to catch drips | INSTALL as-is |
| estero-pays.jpg | 640x360 | GUecuymrTVM @ f003 (t≈20) | An opened wall with a blue riser pipe and a technician pointing at it | INSTALL as-is |
| estero-season.jpg | 640x360 | XEG6wl3htec @ f003 (t≈20) | A man pointing at a stained ceiling in a home | INSTALL as-is |
| first-hour-checklist-checklist.jpg | 640x360 | jg45cIRuBHM @ t=30 | A blue dehumidifier on a tile office floor with a desk chair beside it | INSTALL as-is |
| first-hour-checklist-hero.jpg | 480x360 | 4fD6fy2PNM0 @ t=8 | A hand turning a blue washer supply valve on a green wall with a second blue valve beside it | INSTALL as-is |
| first-hour-checklist-shutoff.jpg | 640x360 | 7-cCcYviJqQ @ f014 (t≈65) | Two hands working on the brass drain valve at the bottom of a water heater tank with blue PEX pipe beside it | INSTALL as-is |
| flood-cleanup-drying.jpg | 480x260 | 5Vl67YD38fQ @ t=80 | Two workers in a flood cut room with a hose, a wet vacuum and a dehumidifier | INSTALL as-is |
| flood-cleanup-hero.jpg | 345x259 | DZI6TnF-fK4 @ f004 (t≈30) | A blue submersible pump being lowered into a hole in a wood floor | INSTALL as-is |
| flood-cleanup-reentry.jpg | 360x202 | U6lEVpn-SzQ @ f002 (t≈10) | A man in a blue protective suit and a full face respirator entering a home | INSTALL, extra crop at install: 16:9 box crop y=140-342 of the vertical frame; respirator + eyes preserved, top of head slightly clipped, disclosed (see INSTALL-VERDICTS.md) |
| floors-drying.jpg | 640x360 | HE9aVU_9D-A @ f009 (t≈80) | A man kneeling beside a yellow air mover on a hardwood floor with a blue dehumidifier behind him | INSTALL as-is |
| floors-hero.jpg | 480x360 | lX8-FL29btU @ t=55 (corrected from t=35, a dry floor) | Vinyl planks with a section removed, black underlayment exposed with water beading on it and a lifted plank | INSTALL as-is |
| floors-types.jpg | 640x360 | zpZH6OFPBFA @ f010 (t≈90) | Water pooling at vinyl plank seams on a floor | INSTALL as-is |
| fort-myers-beach-enclosures.jpg | 640x360 | COvfTSpnWrU @ f026 (t≈250) | A man sweeping the concrete slab floor of the ground level enclosure under an elevated home with stilt columns | INSTALL as-is |
| fort-myers-beach-hero.jpg | 480x360 | COvfTSpnWrU @ f009 (t≈80) | An elevated home on white stilts with a white exterior staircase, a worker on the stairs and a ground level enclosure below | INSTALL as-is |
| fort-myers-beach-reentry.jpg | 640x360 | COvfTSpnWrU @ f007 (t≈60) | A man in a white shirt, a respirator and red ear protection with storm debris and a damaged home behind him | INSTALL, alt corrected: the man wears a WHITE SHIRT, not a white Tyvek suit (see INSTALL-VERDICTS.md) |
| how-it-works-hero.jpg | 480x360 | GUecuymrTVM @ f018 (t≈170) | A technician crouching at a hallway wall taking a moisture reading with a dehumidifier at the right | INSTALL as-is |
| how-it-works-readings.jpg | 640x360 | XEG6wl3htec @ f007 (t≈60) | A hand holding a yellow and black pin moisture meter against a wall at the baseboard, the screen reading 8.0 | INSTALL as-is |
| how-it-works-steps.jpg | 640x360 | ANsiGdDGyT8 @ f010 (t≈45) | A teal injection drying machine with yellow hoses connected to floor drying mats on a wet floor | INSTALL as-is |
| insurance-adjuster.jpg | 640x331 | uSr-cdld2Sc @ f011 (t≈100) | A hand holding an analog moisture meter against a wall, the meter held horizontal | INSTALL as-is |
| insurance-coverage.jpg | 640x360 | A5ADFInxg4s @ t=115 (corrected from t=30, a blurry out of focus wet ceiling) | The inside of an opened ceiling with a black pipe, white PVC pipe and standing brown water below | INSTALL as-is |
| insurance-hero.jpg | 441x331 | uSr-cdld2Sc @ t=90 | A hand holding a black analog moisture meter against a wall with a needle gauge visible | INSTALL as-is |
| lehigh-acres-hero.jpg | 384x288 | 9fTzXVIQDBY @ f008 (t≈70) | A blue well pressure tank and a water heater against a block wall with a presenter gesturing | INSTALL as-is |
| lehigh-acres-services.jpg | 640x306 | 0INQhLXmkCs @ f007 (t≈30) | Two orange air movers and a blue dehumidifier on a concrete slab floor with flood cut baseboards | INSTALL as-is |
| lehigh-acres-well.jpg | 640x288 | 9fTzXVIQDBY @ f013 (t≈120) | A pressure gauge, brass valves and blue PEX pipe with a hand turning a valve | INSTALL as-is |
| mobile-home-drying.jpg | 640x360 | lu1JR4I_9xg @ f013 (t≈120) | The underbelly of a manufactured home with black vapor barrier, a white drain pipe and a concrete pier block | INSTALL as-is |
| mobile-home-hero.jpg | 480x360 | 67ANuMRcjJo @ f003 (t≈20) | A water stained rotten mobile home floor with a hole and pink insulation, seen through a doorway | INSTALL as-is |
| mobile-home-layers.jpg | 640x360 | GfT_viEHN7M @ f010 (t≈100) | Floor joists and pink insulation with decking removed under a manufactured home floor | INSTALL as-is |
| north-fort-myers-floor.jpg | 640x360 | iCNdHRoCags @ f010 (t≈90) | An opened manufactured home floor with soaked yellow insulation, rotten decking and a new joist being fitted | INSTALL as-is |
| north-fort-myers-hero.jpg | 480x360 | iCNdHRoCags @ f002 (t≈10) | A man kneeling beside an opened rotten floor section in a manufactured home | INSTALL as-is |
| north-fort-myers-river.jpg | 480x273 | x2cECG1pOBg @ f004 (t≈15) | A man wading knee deep in floodwater on a street between mobile homes in North Fort Myers | INSTALL as-is |
| privacy-policy-choices.jpg | 499x360 | h-YUmmO8ZFs @ f011 (t≈100) | A couple in waders standing in floodwater surveying their flooded home in Bonita Springs | INSTALL as-is |
| privacy-policy-hero.jpg | 480x360 | COvfTSpnWrU @ f002 (t≈10) | A worker in a white protective suit tearing out a bathroom wall in a flooded home | INSTALL as-is |
| privacy-policy-sharing.jpg | 640x360 | GUecuymrTVM @ f007 (t≈60) | Two technicians working together at an electrical panel in an apartment building | INSTALL as-is |
| sewage-cleanup-containment.jpg | 640x360 | BA4J1O0wsA8 @ t=28 | A technician in a protective suit taping clear plastic sheeting over a doorway | INSTALL as-is |
| sewage-cleanup-hero.jpg | 480x360 | BA4J1O0wsA8 @ t=35 | Two technicians in white protective suits and respirators removing sewage water from a flooded basement | INSTALL as-is |
| sewage-cleanup-safety.jpg | 640x259 | MgHNyl5Emjo @ t=55 | A technician in a white protective suit and respirator behind yellow caution tape in a room with mold stained walls | INSTALL as-is |
| slab-leak-drying.jpg | 640x299 | 0INQhLXmkCs @ f004 (t≈15) | A flood cut wall with exposed studs and insulation and a blue dehumidifier drying a tile floor | INSTALL as-is |
| slab-leak-hero.jpg | 480x360 | NJWss4WGBHA @ f018 (t≈170) | A hole cut in a concrete slab with muddy water at the bottom and a pipe fitting visible | INSTALL as-is |
| slab-leak-signs.jpg | 588x283 | 6r1Rs6TcLAQ @ t=5 | A gloved hand holding an infrared thermometer against a tile floor at the baseboard | INSTALL, extra crop at install: bottom +4% to clear caption-bar strip; re-viewed clean (see INSTALL-VERDICTS.md) |
| terms-contact.jpg | 640x224 | 0INQhLXmkCs @ f002 (t≈5) | Wet wood floors with black underlayment exposed and a section of planks removed | INSTALL as-is |
| terms-hero.jpg | 480x360 | ANsiGdDGyT8 @ f001 (t≈0) | A red building standing in floodwater in Fort Myers | INSTALL as-is |
| terms-use.jpg | 640x360 | DZI6TnF-fK4 @ f003 (t≈20) | A man standing in a doorway holding a tool with a blue pump at his feet and water on the floor | INSTALL, alt corrected: report description was copied from another moment; alt matches the delivered pixels (see INSTALL-VERDICTS.md) |
| vacant-home-drying.jpg | 480x260 | 5Vl67YD38fQ @ t=100 | A flood cut room with exposed studs, a worker crouching and a wet vacuum and dehumidifier | INSTALL as-is |
| vacant-home-hero.jpg | 421x300 | DZI6TnF-fK4 @ f005 (t≈40) | A man standing in a muddy living room with a futon, a dresser and debris on the floor after a flood | INSTALL, extra crop at install: bottom +5% to clear caption-letter tops; re-viewed clean (see INSTALL-VERDICTS.md) |
| water-heater-leak-drying.jpg | 640x331 | uSr-cdld2Sc @ f015 (t≈140) | A white home dehumidifier on a carpeted bedroom floor plugged into the wall | INSTALL as-is |
| water-heater-leak-hero.jpg | 480x360 | 7-cCcYviJqQ @ t=12 | A grey water heater with a rusty brown puddle spreading across a concrete floor around the tank base in a utility room | INSTALL as-is |
| water-heater-leak-locations.jpg | 640x360 | wxrlIFlKaIk @ t=18 | A water heater in a utility room with a laundry sink beside it and a furnace on the right | INSTALL as-is |
| water-removal-equipment.jpg | 640x360 | OP30okjpCko @ t=150 | A portable carpet extractor working on a flooded red carpet in a hallway | INSTALL as-is |
| water-removal-hero.jpg | 393x295 | Ti0BuZ354is @ t=30 (NOT t=20, no technician; NOT t=25, dark silhouette) | A flooded commercial space with a red wall, debris and standing water | INSTALL, alt corrected: no extraction wand visible in the pixels (see INSTALL-VERDICTS.md) |
| water-removal-surge.jpg | 640x360 | jr-2j699XF8 @ t=65 | Two people wading knee deep in brown floodwater on a flooded street in Lee County, Florida, after Hurricane Ian | INSTALL as-is |
