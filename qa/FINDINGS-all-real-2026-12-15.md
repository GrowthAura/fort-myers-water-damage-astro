# FINDINGS — All-real round + owner page pastes (2026-12-15, local only, NOT pushed)

Owner order: "bhi sab real krna hey" — replace all 33 remaining flat-3D illustrations.
Result: **27/33 replaced with real photos, installed + verified. 6 kept illustrations**
(all drying-room/equipment scenes) pending full-res YouTube recapture via the cloud
browser — generic subagents cannot operate the live browser, and the exact people-free
job frames exist locally only at 640px (upscale to slot size rejected). Nothing forced,
no slot emptied, no people/hands in any installed image (coordinator viewed contact
sheets + crops; hunters viewed 100% incl. corners).

## Installed 27 (exact dims, EXIF ImageDescription, no GPS/XMP, alt = real pixels)
Pass 1 exact/place: estero-season (Wikimedia Ceiling_water_damage, CC BY), areas-areas
(FEMA 37590 PD), bonita-springs-hero (FEMA 37613 PD), bonita-springs-river (FEMA 37615
PD), north-fort-myers-river (Ian North Port 10, CC BY-SA, mandatory crop excludes 2
people), privacy-policy-choices (FEMA 37558 PD), water-removal-surge (Flood102405
CC BY), vacant-home-rooms (Pexels 10827192).
Pass 2 section-relevant: about-guides (FEMA 44501 PD), drying-moisture (Achim Hering
CC BY), insurance-adjuster (Karen Apricot CC BY-SA), slab-leak-signs (Gerardolagunes
CC BY-SA), burst-pipe-hero (Wesagor CC BY-SA), ceiling-leak-sagging (Ed! CC BY-SA),
disclaimer-safety (FEMA 44505 PD), estero-pays (Ribax CC BY), terms-use (FEMA 39111
PD, crop excludes woman), areas-permits (Ian North Port 01 CC BY-SA), contact-hero
(Florida house CC BY-SA), fort-myers-beach-enclosures (Vilano Beach CC BY-SA),
lehigh-acres-hero (pressure tank CC BY-SA), lehigh-acres-well (Dwight Sipler CC BY),
north-fort-myers-hero (NOAA PD Iona manufactured home).
Pass 3: insurance-hero (Infrogmation CC BY — pass2a Dublin pick killed: live Tulsa+Texas
reuse), flood-cleanup-hero (Bart Everson CC BY), sewage-cleanup-safety (Karen Apricot
CC BY-SA), water-removal-equipment (Petr Jilecek CC BY-SA).
Install script: qa/images/install-all-real-pass1.py. Manifests: qa/images/all-real-2026-12-15/
(GROUP1-6, PASS2A/B/C, PASS3). CC attribution: public/photo-credits.txt + footer
"Photo credits" link (footer sha updated in verify-header; route set updated all verifiers).
Reuse nets: hunters' ID/filename greps + md5; coordinator scoped aHash16 vs public/images
nearest 46-90/256 for all 27 (different-photo band). Full-corpus aHash not relaunched
(known stall); scoped + ID nets + visual adjudication used, as briefed.

## Kept 6 — browser recapture list (exact moments, GROUP2-MANIFEST.md)
1. about-work 1200x650 — video 0INQhLXmkCs f004 t≈15 (1080p), crop (255,165,1920,1068);
   same scene as slab-leak-drying (alt vZlz3D_gt3Y f021 if duplication rejected).
2. bonita-springs-services 917x470 — 22nuvW5z1tQ f006 t≈25 (1080p), crop (0,255,1095,816).
3. burst-pipe-drying 1156x650 — 7sjMewv3wJg f013 (1080p), crop (45,0,1911,1050).
4. commercial-arrival 1453x820 — CtNsrCV_R3k f007 (4K), crop (240,0,2820,1452); no air
   mover in frame — fresh hunt if mover required.
5. cost-questions 1351x760 — 8R7hLGBumgU f006 (720p max, 1.055x upscale flagged).
6. flood-cleanup-drying 1200x650 — 8R7hLGBumgU f004 (720p; same room as drying.jpg).
Method: cloud browser, captions OFF, sign out first, max res, verify no people/branding/
captions at 100% before install. Pexels/Wikimedia have NO air-mover/dehumidifier room
photos (proven this round) — stock cannot fill these honestly.

## Geo-tags
Homepage used images = 4 (hero, leak-damage, flood-storm, drying). drying.jpg geo-tagged
this round (26.62038,-81.84318, piexif read-back exact) → 4/4 homepage images tagged,
0 GPS on inner pages. A 5th distinct homepage image does not exist (crew-work slot was
removed in consolidation; its file still carries GPS but is unreferenced). Restoring a
5th requires adding a homepage figure — pass3 home-drying candidate rejected (basement-
like concrete room, wrong for Florida slab). Owner/parent call.

## Owner page pastes folded in (same round)
- /burst-pipe/ new paste verbatim, then cost H2 + cost FAQ deleted (FAQ 6). Word-diff exact.
- /flood-cleanup/ new paste verbatim (6 FAQs, 3 links). /drying/ new paste minus cost H2
  (6 FAQs, 3 links). /ac-leak/ new paste verbatim (6 FAQs, 3 links).
- /sewage-cleanup/: no cost H2/FAQ existed — nothing deleted (FAQ 14 unchanged).
- Price audit: only $ figures were burst-pipe $1,000-$4,000 (deleted) + drying paste
  $3-$7.50/sq ft (deleted section, never rendered). /cost/ guide untouched per owner
  confirmation (it contains no $ figures). After: zero $[0-9] in src+llms+dist.
- "Free estimate" gate: 0 occurrences (estimate/assessment/quote/inspection/evaluation).

## Verification
Build exit 0, 28 pages. Verifiers 29/29 PASS. Schema audit exit 0, faq_not_visible=0
all pages. Screenshots qa/all-real-shots/ (home/burst/flood/drying/ac/bonita desktop+
mobile) viewed — clean, real heroes, intro+button first paint, mobile menu on-screen.
Remaining illustration alts in src: exactly the 6 kept slots above.
