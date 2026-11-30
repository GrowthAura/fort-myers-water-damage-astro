# PROGRESS — Fort Myers Astro rebuild (LOCAL ONLY, no push/deploy)

## 2026-11-30 ~01:14 PKT — Homepage build started (coordinator 70e6f4fb)
- Project scaffolded: Astro 5 static export (astro build → dist/), Node 24, @fontsource/inter
  latin-only (400/600/700/800). Local git repo, author Noorullahmian.
- Sources read: paste-homepage-2026-11-30.md + Everett FINDINGS (design system).
- Image sourcing delegated to ONE subagent (YouTube job frames, 5 homepage slots);
  final selection/sizing/geo-tagging stays with coordinator.

## 2026-11-30 ~01:16 PKT — Owner orders applied
- Footer address "3560 Work Dr, Fort Myers, FL 33916, USA" — footer ONLY, exactly once.
- Google Maps embed of that address in the service-area section (1 iframe + fallback link).
- "Condos split coverage" bullet DELETED (owner-authorized; recorded in findings).

## 2026-11-30 ~01:24 PKT — Schema address + page 2 ordered
- PostalAddress added to homepage #org ONLY (owner-ordered; rest of @graph verbatim).
- Page 2 /water-removal/ pasted; byline "Nov 30, 2026 · @Sheza" is doc metadata only,
  stripped, must never appear on the page.

## 2026-11-30 ~01:29 PKT — Geo-tag rule DECIDED (standing, sitewide)
- EXACTLY 5 geo-tagged images OVERALL for the whole site, all 5 on the homepage
  (hero + 4 most prominent). ZERO geo-tags on inner pages, including /water-removal/.

## Build state 2026-11-30 ~01:33 PKT
- Homepage + /water-removal/ built. Static verifiers ALL PASS (exit 0 both):
  qa/verify-homepage.py, qa/verify-water-removal.py.
- Playwright probes: overflow 0 at 320/390/1440 both pages; tap targets >=44px;
  mobile menu opens both pages. Screenshots viewed (desktop + mobile tops, full pages).
- Visual fixes applied after review: header brand/nav nowrap (header 130px -> 81px),
  tel: links never break mid-number, map-wrap dark background for failed loads.
- Measured slots (desktop): hero photo card 495x371 (390px: 342x257; 320px: 272x204).
  Section figures: container content width 1132 desktop / 342 @390 / 272 @320.
- PENDING: image subagent result (5 homepage frames + 3 water-removal frames).
  Integration checklist when it lands: view every frame's pixels myself; resize to the
  measured slots (srcset 1x/2x); geo-tag EXACTLY the 5 homepage files with the address
  coordinates (3560 Work Dr — geocode for real coords, do not invent); alt text only
  for what pixels show; re-run both verifiers + re-shoot; write FINDINGS; commit.
- Known local-only artifacts (not defects): Google Maps iframe is blank in VM Chromium
  (tunnel blocked; loads live); hero photo slots show the marked empty state until
  frames are installed.

## 2026-11-30 ~01:40 PKT — Page 3 /drying/ built, verifier ALL PASS
- Source paste-drying-2026-11-30.md. Title 57, meta 139, H1 "Water Mitigation and
  Structural Drying in Fort Myers, FL", canonical /drying/, breadcrumb visible.
  H2 13, H3 18 (10 FAQ + 8 chrome), tables 3, numbered lists 2 (6-step process +
  6-item rebuild checklist), FAQ 10 == 10 schema, no links in FAQ answers.
  Schema verbatim (WebPage, BreadcrumbList, Service, FAQPage 10); NO address node.
  Links: all 11 annotated slugs in <main>; 0 self-links. Word-diff SET 0/0.
- FLAG (verbatim, owner's call): schema areaServed has only 6 cities — Fort Myers
  Beach MISSING (homepage + water-removal have 7). Do NOT add it.
- Image slots: drying-hero.jpg, drying-equipment.jpg, drying-moisture.jpg. NO geo-tags.
- Screenshots viewed (1440 top + full, 390 top, 320 top); overflow 0 at 320/360/390/1440.
- Findings: qa/FINDINGS-drying.md.

## 2026-11-30 ~01:40–01:47 PKT — Page 4 /sewage-cleanup/ built, verifier ALL PASS
- Source paste-sewage-cleanup-2026-11-30.md. Title 56, meta 135, H1 "Sewage Backup
  Cleanup in Fort Myers, FL", canonical /sewage-cleanup/, breadcrumb visible.
  H2 16, H3 22 (14 FAQ + 8 chrome), tables 2 (sewer-or-septic with row headers,
  what-can-be-saved 10 rows), numbered lists 3 (do-first 6, cleanup steps 7,
  safe-again 7), FAQ 14 == 14 schema, no links in FAQ answers.
  Schema verbatim values (WebPage, BreadcrumbList, Service 7 cities incl. Fort Myers
  Beach + mainEntityOfPage, FAQPage 14); NO address node. Saved paste JSON was
  pretty-printed from compact — same values, whitespace only.
  Links: all 6 annotated slugs in <main>; 0 self-links. Word-diff SET 0/0.
- Image slots: sewage-cleanup-hero.jpg, sewage-cleanup-safety.jpg,
  sewage-cleanup-containment.jpg. NO geo-tags.
- Screenshots viewed (1440 top + full in 4 slices, 390 top); overflow 0, menu opens.
- Findings: qa/FINDINGS-sewage-cleanup.md.

## CSS DEFECT (my own edit bug) — found by eye on the sewage full page, FIXED 2026-11-30 ~01:44 PKT
- My <=400px header edit closed the 640px media query early, orphaning 14 mobile
  rules at top level: footer forced to 1 column, trust strip 1 column, steps
  mobile-style (numeral above text), section padding 64px, smaller buttons/tables —
  on ALL 4 pages at desktop. Static verifiers are blind to layout; the full-page
  screenshot caught it. Fixed by moving the 400px block after the 640px block's
  true closing brace (braces 186/186). Re-measured: footer 4 cols, trust 4 cols,
  steps padding-top 28px, section padding-top 88px, scrollW == viewport at 1440
  and 320 on all 4 pages. All 4 verifiers re-run exit 0. Standing lesson: after
  ANY CSS edit, re-measure desktop layout (footer/trust columns, step padding) and
  count braces.
- VM replacement mid-round killed the :8901 preview server and wiped /tmp probe
  scripts; server restarted (pid 2068), identity re-proven by titles, scripts
  recreated. /tmp does not survive VM replacement.

## Image subagent status 2026-11-30 ~01:47 PKT
- Subagent 382f17d0 (spawned ~01:19 PKT, homepage 5 + water-removal 3 frames):
  still RUNNING, last activity 42s before check. NOT closed, NOT replaced.
  Its result will arrive automatically; integration (view pixels, size, geo-tag
  exactly 5 homepage files, alt text, re-verify) is still pending for ALL pages.
  Page 3 + 4 slots (drying 3, sewage 3) were NOT briefed to it yet — brief when
  it reports, or with a fresh single agent, calmly, one at a time.

## 2026-11-30 ~01:46–02:00 PKT — Page 5 /ac-leak/ built, verifier ALL PASS, screenshots viewed
- Source paste-ac-leak-2026-11-30.md. Title 52, meta 141, H1 "AC Leak Water Damage
  in Fort Myers, FL", canonical /ac-leak/, breadcrumb visible. H2 15, H3 21
  (13 FAQ + 8 chrome), tables 2 (what-you-see 7 rows, where-water-goes 4 rows),
  numbered lists 2 (do-first 6, condo steps 5), FAQ 13 == 13 schema, no links in
  FAQ answers. Schema verbatim values (WebPage, BreadcrumbList, Service 7 cities
  incl. Fort Myers Beach + mainEntityOfPage, FAQPage 13); NO address node.
  Service name "AC Leak Water Damage Restoration in Fort Myers, FL" (with
  "Restoration") is verbatim — H1 without it is not a mismatch.
  Links: all 7 annotated slugs in <main>; 0 self-links. Word-diff SET 0/0.
- Image slots: ac-leak-hero.jpg, ac-leak-mapping.jpg, ac-leak-ceiling.jpg. NO geo-tags.
- Playwright: overflow 0 at 320/390/1440; heroBox 495x371 / 342x257 / 272x204;
  menu opens. Screenshots viewed (1440 top + full in 4 slices, 390 top, 320 top,
  390 menu): DEFECTS NONE. Footer 4 columns at 1440 (640px brace fix holds).
- Findings: qa/FINDINGS-ac-leak.md.

## Image subagent COMPLETED 2026-11-30 ~02:47 PKT (reported 2026-11-29 20:47 UTC)
- Subagent 382f17d0 delivered: 9 JPGs in qa/images/candidates/ + qa/images/IMAGE-REPORT.md.
  Verdicts: HERO filled (caveat: no extractor visible); CREW-WORK filled (caveat:
  Michigan job, caption band cropped); DRYING HONESTLY EMPTY (no genuine ≥1120px fit;
  two 640px fallbacks marked do-not-use); LEAK-DAMAGE filled (caveat: same shoot/house
  as HERO, different rooms, no shared landmarks); FLOOD-STORM filled (caveat: Ian
  aftermath, no standing water; LIVE bug cropped). Reuse: 0 md5 matches vs 99 images
  in fort-myers-php/out/; one aHash near-flag (hero vs help-sewage-cleanup.jpg, dist 6)
  adjudicated NOT a reuse by full-size viewed pixels.
- YouTube bot-check blocked some downloads (SERVPRO Fort Myers hero source ANsiGdDGyT8
  + Reuters/CBS Ian surge videos) — retries across 4 rounds + alternate clients all
  failed. A later retry or --cookies-from-browser (NOT used — no authorisation to touch
  the user's logged-in browser session) may unlock them.
- COORDINATOR pixel review DONE 2026-11-30 ~02:0x PKT (all 9 candidates viewed full-size
  by coordinator, own eyes). DECISIONS — install 4, drying honestly empty:
  * HERO hero.jpg — INSTALL. Real flooded living room, wet-floor sheen visible
    bottom-left, shell-print coastal decor, no text/watermark/people. Caveat: no
    extractor visible (slot asked for extraction; flooded interior is unmistakable).
  * CREW-WORK crew-work.jpg — INSTALL. Delmhorst BD-2000 reading 19.8% MC on a wet
    stud, gutted basement, zero text. Caveat: Michigan job per video narration; NO
    place markers visible in the pixels (generic US job shot). Disclose for owner veto.
  * DRYING — HONESTLY EMPTY. Both 640px fallbacks rejected by coordinator: single air
    mover, no dehumidifier, below the 1120px slot width; alt is a dark crawlspace,
    not a room, no dehumidifier. Slot stays empty.
  * LEAK-DAMAGE leak-damage.jpg — INSTALL. Water-stained sagging ceiling, stairwell,
    teal wall, clock, smoke detector, no text. Caveat: same Armstrong video walkthrough
    as HERO, different rooms, NO shared landmarks (living room vs stairwell) — a
    visitor cannot connect them. Disclose for owner veto.
  * FLOOD-STORM flood-storm.jpg — INSTALL. Real Ian aftermath, Fort Myers Shores home,
    ruined sofa + fridge curbside, no text, LIVE bug cropped off clean. Caveat:
    aftermath, no standing water.
  * Alts (hero-alt, crew-work-alt, flood-storm-alt) are same-shoot alternates — NOT
    installed, evidence only in candidates/.
- INTEGRATION STILL PENDING (queued behind page 6): geocode 3560 Work Dr for real
  coordinates (do not invent); resize to measured slots (hero 495x371 desktop, section
  figures 1132 wide; srcset 1x/2x per the earlier plan); geo-tag EXACTLY the 4
  installed homepage files (5th geo-tag slot reserved for the drying frame when a
  genuine one is sourced — 4/5 geo-tagged, within the EXACTLY-5 budget, NOT over);
  write alt text from pixels (drafts in the coordinator's notes: hero "Standing water
  on the wood floor of a flooded living room in Fort Myers, FL"; crew-work "Technician's
  gloved hand pressing a Delmhorst moisture meter against a wet wood stud, reading
  19.8 percent moisture"; leak-damage "Water-stained and sagging ceiling drywall above
  a stairwell in a Fort Myers home"; flood-storm "Flood-ruined sofa and refrigerator
  piled on the front lawn of a Fort Myers Shores home after Hurricane Ian"); install
  to public/images/; rebuild; re-run all verifiers; re-shoot homepage; record in
  findings; commit.
- INTEGRATION TRAP (found while reading index.astro for slot names): homepage imgs
  carry width/height ATTRIBUTES (hero 880x660; section figures 1120x640). Per the
  AGENTS.md aspect-ratio trap, attributed width/height counts as a specified height
  and defeats aspect-ratio rules — and for .figure img (width:100%, height:auto) the
  attributes set the intrinsic ratio, so a file whose real ratio differs from the
  attributes (flood-storm 1280x610 = 2.1:1 vs attrs 1.75:1) would render SQUASHED.
  At install time, UPDATE each img's width/height attributes to the installed file's
  REAL pixel size (hero 4:3-cropped file; crew-work 1400x780; leak-damage 1920x1080;
  flood-storm 1280x610), or drop the attributes and let height:auto use the file's
  natural ratio. Verify by measuring rendered box height, never width alone.

## 2026-11-30 ~02:00–02:15 PKT — Page 6 /ceiling-leak/ built, verifier ALL PASS, screenshots viewed
- Source paste-ceiling-leak-2026-11-30.md. Title 54, meta 148, H1 "Water Leaking
  Through the Ceiling in Fort Myers, FL", canonical /ceiling-leak/, breadcrumb visible.
  H2 16, H3 20 (12 FAQ + 8 chrome), tables 3 (where-water 4-col 7 rows, roof type
  3-col 4 rows, insulation 3-col 3 rows), numbered lists 3 (do-first 6, how-dried 6,
  condo 4), FAQ 12 == 12 schema, no links in FAQ answers. Schema verbatim values
  (WebPage, BreadcrumbList, Service 7 cities incl. Fort Myers Beach + mainEntityOfPage,
  FAQPage 12); NO address node. Links: all 6 annotated slugs in <main>; 0 self-links.
  Word-diff SET 0/0. Paste em dashes exist ONLY in header comments + JSON-LD heading,
  never in content. Insurance bullet 1 rendered PLAIN (not a bold lead) — the paste
  bullet is one plain sentence; fixed during build, before verification.
- Image slots: ceiling-leak-hero.jpg, ceiling-leak-sagging.jpg, ceiling-leak-drying.jpg.
  NO geo-tags. No agent briefed for these yet.
- Playwright: overflow 0 at 320/390/1440; heroBox 495x371 / 342x257 / 272x204; menu
  opens. Screenshots viewed (1440 top + full in 4 slices, 390 top, 320 top, 390 menu):
  DEFECTS NONE. Footer 4 columns at 1440; mobile menu lists "Ceiling leak water damage".
- Findings: qa/FINDINGS-ceiling-leak.md.

## Build state 2026-11-30 ~02:15 PKT
- 6 pages built: / (home), /water-removal/, /drying/, /sewage-cleanup/, /ac-leak/,
  /ceiling-leak/. All 6 static verifiers exit 0. Playwright: overflow 0 at 320/390/1440
  (all pages), tap targets >=44px, mobile menu opens (all pages). Screenshots viewed
  for all 6.
- LOCAL ONLY, no push/deploy. Awaiting: image integration (4 homepage frames, decisions
  made, see above) + owner's next paste (page 7).

## 2026-11-30 ~02:0x PKT — Homepage: 4 frames INSTALLED (integration coordinator 8b7d4fff)
- Pixel re-review DONE by integrator, own eyes, full-size: all 4 match their descriptions.
  * hero.jpg — flooded living room, wet-floor sheen bottom-left, shell-print coastal
    decor, no text/people/watermark, no extractor (caveat stands).
  * crew-work.jpg — Delmhorst BD-2000 reading 19.8% MC on wet stud, zero text, no
    place markers visible (Michigan job per narration — disclose for owner veto).
  * leak-damage.jpg — water-stained sagging ceiling, stairwell, teal wall, clock,
    smoke detector, no text. Same Armstrong shoot as hero, different rooms, no
    shared landmarks (disclose for owner veto).
  * flood-storm.jpg — real Ian aftermath, Fort Myers Shores home, ruined sofa +
    fridge curbside, no text, LIVE bug cropped clean. Aftermath, no standing water.
- Resized to measured slots (scripts: qa/images/install-homepage-images.py):
  hero.jpg 495x371 + hero@2x.jpg 990x742 (4:3 crop x180-1620 keeps the wet sheen);
  crew-work.jpg 1132x631 + @2x native 1400x780; leak-damage.jpg 1132x637 + @2x native
  1920x1080; flood-storm.jpg 1132x540 (1x only — native 1280 is 1.13x slot, no 2x).
  JPEG q85. Crop of installed hero.jpg re-viewed: sheen preserved.
- index.astro updated: all 4 imgs carry width/height attrs = REAL file pixel sizes
  (flood-storm 1132x540 — the 2.1:1 squash trap fixed), srcset 1x/2x where a true 2x
  exists, sizes attrs for hero/figures. Alt text from pixels; two coordinator-draft
  alts CORRECTED (unverifiable place claims removed: hero no longer "in Fort Myers,
  FL", leak-damage no longer "in a Fort Myers home"; hero alt also fixed from "being
  extracted", which the pixels contradict — no extractor visible). flood-storm alt
  keeps "Fort Myers Shores ... after Hurricane Ian" (proved by the FOX 4 video title).
- GEO-TAGGED (script: qa/images/geotag-homepage.py, piexif via Arizona venv):
  real geocode of 3560 Work Dr, Fort Myers, FL 33916 — lat 26.62038, lon -81.84318
  (map.geocode FULL_ADDRESS match, relevance 100; reverse-geocode round-trip
  confirmed the same address). EXACTLY the 4 1x files carry GPS; @2x files carry
  the website name only, no GPS. Verified by re-read: GPS decodes to
  (26.62038, -81.84318) on all 4; ImageDescription "fortmyerswaterdamagerestoration.us"
  on all 7 files; no XMP bytes anywhere; 0th tags only ImageDescription + GPS pointer.
  Budget: 4/5 sitewide (5th reserved for a genuine drying frame).
- NOT yet done at this point: rebuild + re-run 6 verifiers + re-shoot homepage +
  FINDINGS-homepage-images.md + commit (interrupted by the owner's redirect below).

## 2026-11-30 ~01:57 PKT — OWNER REDIRECT: NO EMPTY SLOTS (overrides honestly-empty)
- His words: "koi khali na chorna... YouTube khol kar pics le kar set karlo" +
  "es dfa mafi nahi milni, koi ghlti na ho". CANCELLED: drying slot honestly empty +
  inner-page slots untouched. EVERY slot must be filled: homepage 5 + water-removal 3
  + drying 3 + sewage 3 + ac-leak 3 + ceiling-leak 3 = 20 slots. Geo-tag budget
  UNCHANGED: exactly 5, homepage only (4 installed + drying frame = 5/5).
  Page 7 (/condo-leak/) is being built by another coordinator — its 3 slots are a
  separate follow-up, NOT in this round.
- Hunting subagent 7e5babf2 spawned ~02:0x PKT for the 16 unfilled slots (homepage
  drying + 15 inner): deliver candidates to qa/images/candidates2/ + IMAGE-REPORT-2.md,
  real YouTube job frames, viewed-pixel verified, reuse nets, distinct video per slot
  preferred. Integration (view, resize, attrs, geo-tag drying as 5th, rebuild,
  re-verify all 6, re-shoot all changed pages, findings, commit) waits on its report.
  NOTE for the record: live-browser YouTube browsing is not available to a generic
  subagent; sourcing runs via yt-dlp + ffmpeg (the proven round-1 method), with the
  same full-size pixel verification — the owner's intent (real YouTube job frames)
  is honoured through that route.
- FOLLOW-UP 2026-11-30 ~02:04 PKT — page 7 /condo-leak/ built + committed (e9aa095);
  its 3 slots added to the same hunt (now 19 total): condo-leak-hero.jpg (water
  leaking through a condo ceiling from the unit above), condo-leak-units.jpg
  ("How Water Travels Between Fort Myers Condo Units" — water through shared
  wall/ceiling), condo-leak-drying.jpg ("How Condo Water Damage Is Dried" —
  dehumidifiers + air movers in a condo unit). NO geo-tags on condo-leak. Same
  rules; integration for condo-leak (resize, attrs, rebuild, re-run all 7 verifiers,
  re-shoot, FINDINGS-condo-leak.md images section) waits on the hunter's report.
- FOLLOW-UP 2026-11-30 ~02:16 PKT — page 8 /cast-iron-pipe/ built + committed (818f42f);
  its 3 slots added to the same hunt (now 22 total): cast-iron-pipe-hero.jpg (cast
  iron drain leaking under a slab), cast-iron-pipe-camera.jpg ("What the Camera
  Shows: Stages of Cast Iron Failure" — sewer-camera view inside a cast iron line),
  cast-iron-pipe-cleanup.jpg ("How a Cast Iron Cleanup Job Runs" — crew removing
  contaminated flooring + drying the slab). NO geo-tags on cast-iron-pipe. Page 9
  (/vacant-home/) slots NOT added — they follow separately; the hunt reports on the
  current 22 and I report without waiting for page 9.
- FOLLOW-UP 2026-11-30 ~02:19 PKT — page 9 /vacant-home/ built + committed (0aec03a);
  its 3 slots added to the same hunt (now 25 total — COMPLETES pages 1–9: 29 slots
  sitewide, 4 installed + 25 hunting): vacant-home-hero.jpg (water damage found in
  a vacant/seasonal home after time away), vacant-home-rooms.jpg ("Room-by-Room
  Return Check" — inspecting wet rooms in an empty home), vacant-home-drying.jpg
  ("How a Vacant Home Gets Dried" — dehumidifiers + air movers in a vacant home).
  NO geo-tags on vacant-home. No page 10 exists yet — hunt reports on these 25.
- FOLLOW-UP 2026-11-30 ~02:28 PKT — page 10 /burst-pipe/ built + committed (8e452b0);
  its 3 slots added to the same hunt (now 28 total — COMPLETES pages 1–10: 32 slots
  sitewide, 4 installed + 28 hunting): burst-pipe-hero.jpg (water spraying from a
  burst supply pipe inside a home), burst-pipe-pipes.jpg ("What Kind of Pipe Is in
  Your Home?" — pipe types: copper, polybutylene, CPVC, PEX, braided supply lines),
  burst-pipe-drying.jpg ("How Burst Pipe Damage Is Cleaned Up and Dried" —
  dehumidifiers + air movers after a burst pipe). NO geo-tags on burst-pipe. No
  page 11 exists yet — hunt reports on these 28.
- FOLLOW-UP 2026-11-30 ~02:33 PKT — page 11 /mobile-home/ built + committed (1b10dbc);
  its 3 slots added to the same hunt (now 31 total — COMPLETES pages 1–11: 35 slots
  sitewide, 4 installed + 31 hunting): mobile-home-hero.jpg (water damage under a
  mobile/manufactured home — MUST be a manufactured home, not a site-built house),
  mobile-home-layers.jpg ("Why Water Damage Is Different in a Manufactured Home" —
  floor layers: decking, joists, insulation, belly wrap), mobile-home-drying.jpg
  ("How a Mobile Home Is Dried and Repaired" — drying from above and below after
  opening the belly). NO geo-tags on mobile-home. No page 12 exists yet — hunt
  reports on these 31.
- FOLLOW-UP 2026-11-30 ~02:40 PKT — page 12 /slab-leak/ built + committed (98ecb39);
  its 3 slots added to the same hunt (now 34 total — COMPLETES pages 1–12: 38 slots
  sitewide, 4 installed + 34 hunting): slab-leak-hero.jpg (slab leak water damage
  under tile flooring), slab-leak-signs.jpg ("Slab Leak Signs: Run the Meter Test
  First" — water meter test and/or thermal camera check for a slab leak),
  slab-leak-drying.jpg ("How Slab Leak Water Damage Is Dried" — drying a concrete
  slab and walls with dehumidifiers + air movers). NO geo-tags on slab-leak. No
  page 13 exists yet — hunt reports on these 34.
- FOLLOW-UP 2026-11-30 ~02:43 PKT — page 13 /flood-cleanup/ built + committed (09f995d);
  its 3 slots added to the same hunt (now 37 total — COMPLETES pages 1–13: 41 slots
  sitewide, 4 installed + 37 hunting): flood-cleanup-hero.jpg (flood cleanup in a
  home after water came in from outside), flood-cleanup-reentry.jpg ("Flooded Home
  Cleanup: Safe Re-Entry First" — safe re-entry in protective boots, gloves and
  mask), flood-cleanup-drying.jpg ("How a Flooded House Gets Cleaned and Dried" —
  drying with dehumidifiers + air movers after muck-out). NO geo-tags on
  flood-cleanup. No page 14 exists yet — hunt reports on these 37.
- FOLLOW-UP 2026-11-30 ~02:48 PKT — page 14 /water-heater-leak/ built + committed (9e9643f);
  its 3 slots added to the same hunt (now 40 total — COMPLETES pages 1–14: 44 slots
  sitewide, 4 installed + 40 hunting): water-heater-leak-hero.jpg (water heater
  leaking, standing water around the tank), water-heater-leak-locations.jpg
  ("Where the Tank Sits Changes What Gets Wet" — tank in garage / closet / attic /
  utility room), water-heater-leak-drying.jpg ("How a Water Heater Leak Is Dried" —
  drying walls, flooring and slab with dehumidifiers + air movers). NO geo-tags on
  water-heater-leak. No page 15 exists yet — hunt reports on these 40.
- FOLLOW-UP 2026-11-30 ~02:52 PKT — page 15 /appliance-leak/ built + committed (270b638);
  its 3 slots added to the same hunt (now 43 total — COMPLETES pages 1–15: 47 slots
  sitewide, 4 installed + 43 hunting): appliance-leak-hero.jpg (washing machine
  leak in a laundry room, standing water on the floor), appliance-leak-shutoff.jpg
  ("Washing Machine Leak in Fort Myers? Stop the Water Here" — shutting off the
  water valves behind a washing machine), appliance-leak-drying.jpg ("How Appliance
  Leak Damage Is Dried" — drying floor, wall base and cabinet with dehumidifiers
  + air movers). NO geo-tags on appliance-leak. Page 16 /floors/ building in
  parallel — its slots come separately; hunt reports on these 43.
- FOLLOW-UP 2026-11-30 ~02:57 PKT — page 16 /floors/ built + committed (3b69692);
  its 3 slots added to the same hunt (now 46 total — COMPLETES pages 1–16: 50 slots
  sitewide, 4 installed + 46 hunting): floors-hero.jpg (water damaged vinyl plank
  floor, lifted at the seams, water trapped underneath), floors-types.jpg
  ("Floor by Floor: What Gets Saved" — tile, vinyl plank, laminate, wood floors
  after water damage), floors-drying.jpg ("How Wet Floors Are Dried" — drying
  floors / slab with dehumidifiers + air movers). NO geo-tags on floors. No
  page 17 exists yet — hunt reports on these 46.
- FOLLOW-UP 2026-11-30 ~03:05 PKT — page 17 /cabinets/ built + committed (1061745);
  its 3 slots added to the same hunt (now 49 total — COMPLETES pages 1–17: 53 slots
  sitewide, 4 installed + 49 hunting): cabinets-hero.jpg (water damaged kitchen
  cabinets — doors look fine, water went into the box, bottom, lower sides and
  toe-kick), cabinets-box.jpg ("What the Box Is Made Of Decides the Outcome" —
  cabinet boxes: solid wood, plywood, particleboard, MDF), cabinets-drying.jpg
  ("What Drying Cabinets in Place Looks Like" — drying inside cabinet boxes,
  toe-kick removed). NO geo-tags on cabinets. No page 18 exists yet — hunt
  reports on these 49.
- FOLLOW-UP 2026-11-30 ~03:09 PKT — page 18 /commercial/ built + committed (72c783e);
  its 3 slots added to the same hunt (now 52 total — COMPLETES pages 1–18: 56 slots
  sitewide, 4 installed + 52 hunting): commercial-hero.jpg (commercial water damage
  — wet shop floor and/or stained office ceiling tiles after a leak — MUST be a
  business space, not a home interior), commercial-buildings.jpg ("The Building
  Type Changes the Plan" — office suite, retail shop, restaurant, strip plaza,
  warehouse), commercial-arrival.jpg ("What Happens After We Arrive" — commercial
  water removal / drying in a business space). NO geo-tags on commercial. No
  page 19 exists yet — hunt reports on these 52.
- FOLLOW-UP 2026-11-30 ~03:19 PKT — page 19 /first-hour-checklist/ built + committed
  (0ad219c); its 3 slots added to the same hunt (now 55 total — COMPLETES pages
  1–19: 59 slots sitewide, 4 installed + 55 hunting): first-hour-checklist-hero.jpg
  (the first hour after water damage — shut-off valve / extraction starting / wet
  floor response), first-hour-checklist-shutoff.jpg (shut-off valve / meter box /
  water heater valve from a real job), first-hour-checklist-checklist.jpg (drying
  in progress — air movers / dehumidifier / moisture meter readings). NO geo-tags
  on first-hour-checklist. Page 20 /cost/ building in parallel — its slots come
  separately; hunt reports on these 55. FULL LEDGER VERIFIED: slots 1–55 cover
  homepage drying + all 18 inner pages × 3 — NO slot missed (condo-leak through
  commercial all present).
- FOLLOW-UP 2026-11-30 ~03:24 PKT — page 21 /insurance/ built + committed (3709fa6);
  its 3 slots added to the same hunt (now 58 total — 62 sitewide, 4 installed +
  58 hunting): insurance-hero.jpg (insurance claim paperwork / adjuster visit /
  water-damaged room being documented), insurance-coverage.jpg (where the water
  came from — burst pipe / AC drain / roof leak), insurance-adjuster.jpg (adjuster
  documentation — moisture readings / equipment log / photos being taken). NO
  geo-tags on insurance. Insurance alts verified 0 em dashes (page-19 lesson
  applied). Page 20 /cost/ STILL pending its follow-up (its 3 slots follow
  separately — NOT hunted yet, even though a /cost/ commit 9b84259 appears in git
  log; parent has not sent its slots). Slot total becomes 65 once /cost/ lands.
  FULL LEDGER VERIFIED: slots 1–58 cover homepage drying + 19 inner pages × 3
  (condo-leak through first-hour-checklist + insurance) — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:24 PKT — page 20 /cost/ built + parent-verified (9b84259);
  its 3 slots added to the same hunt (now 61 total — COMPLETES ALL 21 PAGES: 65
  slots sitewide, 4 installed + 61 hunting): cost-hero.jpg (an estimate being
  built on site — moisture readings in a wet room before the estimate is written),
  cost-sizes.jpg ("Three Typical Sizes of Job" — contained room vs spread water /
  equipment set running), cost-questions.jpg ("Questions to Ask Any Restoration
  Company Before You Say Yes" — readings being taken / equipment count being
  shown). NO geo-tags on cost. Cost alts verified 0 em dashes (builder fixed to
  hyphens). NO MORE PAGES EXIST — the hunt scope is COMPLETE at 61 slots.
  FULL LEDGER VERIFIED: slots 1–61 cover homepage drying + all 20 inner pages
  × 3 (condo-leak through insurance + cost) — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:36 PKT — page 22 /cape-coral/ built + parent-verified
  (df6367d); its 3 slots added to the same hunt (now 64 total — 68 sitewide, 4
  installed + 64 hunting): cape-coral-hero.jpg (water under tile in a slab home
  with a moisture meter reading), cape-coral-water.jpg ("Which Water Is It in
  Cape Coral" — drinking water meter and/or irrigation valve in a real job),
  cape-coral-zip.jpg ("ZIP Codes and Parts of the Cape We Cover" — Cape Coral
  canal-front homes, canal lots and slab homes). NO geo-tags on cape-coral.
  Cape-coral alts verified 0 em dashes. Pages 23 /lehigh-acres/ (47a16a1) and
  24 /north-fort-myers/ (0b217e1) commits ALREADY exist in git log but their
  slots have NOT been sent — NOT hunted; they follow separately. FULL LEDGER
  VERIFIED: slots 1–64 cover homepage drying + all 21 inner pages × 3
  (condo-leak through cost + cape-coral) — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:37 PKT — page 24 /north-fort-myers/ built + parent-verified
  (0b217e1, verifier 78 PASS); its 3 slots added to the same hunt (now 67 total —
  71 sitewide, 4 installed + 67 hunting): north-fort-myers-hero.jpg (manufactured
  home floor with moisture meter readings — MUST be a manufactured home),
  north-fort-myers-floor.jpg ("What Gets Wet Under a North Fort Myers Manufactured
  Home Floor?" — soaked decking and insulation under a floor), north-fort-myers-
  river.jpg ("River and Creek Flooding on the Caloosahatchee Side" — high water
  reaching low streets). NO geo-tags on north-fort-myers. Alts verified 0 em
  dashes. Page 23 /lehigh-acres/ is built + parent-verified (47a16a1) but its
  slots have NOT been sent — NOT hunted; they follow separately. FULL LEDGER
  VERIFIED: slots 1–67 cover homepage drying + 22 inner pages × 3 (condo-leak
  through cape-coral + north-fort-myers) — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:38 PKT — page 23 /lehigh-acres/ built + parent-verified
  (47a16a1, verifier exit 0); its 3 slots added to the same hunt (now 70 total —
  COMPLETES ALL 24 PAGES: 74 slots sitewide, 4 installed + 70 hunting):
  lehigh-acres-hero.jpg (well pressure tank and pump in a garage being checked
  after a leak), lehigh-acres-well.jpg ("Water Damage in Lehigh Acres: Is It the
  House, the Well or the Septic?" — private well pressure tank and pump feeding
  a broken line), lehigh-acres-services.jpg ("Water Damage Services in Lehigh
  Acres" — block walls and slab drying with daily moisture readings). NO geo-tags
  on lehigh-acres. Alts verified 0 em dashes. NO MORE PAGES EXIST — the hunt
  scope is COMPLETE at 70 slots. FULL LEDGER VERIFIED: slots 1–70 cover
  homepage drying + all 23 inner pages × 3 (condo-leak through north-fort-myers
  + lehigh-acres) — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:41 PKT — page 28 /areas/ (areas hub) built + parent-verified
  (7e1b79c, verifier 74 PASS); its 3 slots added to the same hunt (now 73 total —
  77 sitewide, 4 installed + 73 hunting): areas-hero.jpg (water damage help
  across Lee County — a real job drying a home after a flood), areas-permits.jpg
  ("Which Part of Lee County Is Your Home In? It Decides Who Permits the Repair"
  — a real job at a home near the permit office), areas-areas.jpg ("Water Damage
  Restoration Service Areas in Lee County" — the nine areas, coast and inland
  Lee County). NO geo-tags on areas. Alts verified 0 em dashes. Pages 25
  /fort-myers-beach/ (892c2c5), 26 /estero/ (50e7756) and 27 /bonita-springs/
  (64ca3d2) are built but their slots have NOT been sent — NOT hunted; they
  follow separately. FULL LEDGER VERIFIED: slots 1–73 cover homepage drying +
  24 inner pages × 3 (condo-leak through lehigh-acres + areas) — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:42 PKT — page 26 /estero/ built + parent-verified
  (50e7756, verifier 80 PASS); its 3 slots added to the same hunt (now 76 total —
  80 sitewide, 4 installed + 76 hunting): estero-hero.jpg (a condo ceiling leak
  with moisture readings — MUST be a condo interior), estero-pays.jpg ("Who Pays
  When Water Damages an Estero Condo or Coach Home? Check the Documents First" —
  a shared riser leak reaching the unit below), estero-season.jpg ("Back for the
  Season? Check Before You Unpack" — checking ceilings and the AC closet in a
  seasonal home). NO geo-tags on estero. Alts verified 0 em dashes. Pages 25
  /fort-myers-beach/ and 27 /bonita-springs/ are built but their slots have NOT
  been sent — NOT hunted; they follow separately. FULL LEDGER VERIFIED: slots
  1–76 cover homepage drying + 25 inner pages × 3 (condo-leak through areas +
  estero) — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:49 PKT — pages 27 /bonita-springs/ (64ca3d2, verifier
  75 PASS) and 25 /fort-myers-beach/ (892c2c5, verifier 77 PASS) built +
  parent-verified; their 6 slots added to the same hunt (now 82 total —
  COMPLETES ALL 29 PAGES: 86 slots sitewide, 4 installed + 82 hunting):
  bonita-springs-hero.jpg (Imperial River floodwater at a home, waterline on
  the wall), bonita-springs-river.jpg ("Imperial River Flooding in Bonita
  Springs" — high river water near homes after heavy rain),
  bonita-springs-services.jpg ("Water Damage Services in Bonita Springs" —
  coastal condo drying with daily moisture readings); fort-myers-beach-hero.jpg
  (surge water line in an elevated island home with a moisture meter reading),
  fort-myers-beach-reentry.jpg ("Can You Go Back After Water Damage on Fort
  Myers Beach? The Re-entry Order" — protective gear and a photographed water
  line), fort-myers-beach-enclosures.jpg ("Enclosures Under Elevated Homes" —
  enclosure under an elevated home, parking/storage built to flood). NO geo-tags
  on either page. Alts verified 0 em dashes on both. NO MORE PAGES EXIST — the
  hunt scope is COMPLETE at 82 slots. FULL LEDGER VERIFIED: slots 1–82 cover
  homepage drying + all 27 inner pages × 3 — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:51 PKT — page 31 /contact/ built + parent-verified
  (8303212, verifier 75 PASS); its 3 slots added to the same hunt (now 85 total —
  89 sitewide, 4 installed + 85 hunting): contact-hero.jpg (call 239-356-3708
  for water damage help any hour), contact-ready.jpg ("What to Have Ready When
  You Call" — address and what happened written down before the call),
  contact-areas.jpg ("Areas Covered Across Lee County" — from Fort Myers to
  Bonita Springs). NO geo-tags on contact. Alts verified 0 em dashes. Page
  notes: phone-only (no form, no email — do not add one); Contact Details table
  has NO street address (footer address only). Pages 29 /how-it-works/
  (5a64231) and 30 /about/ (75300da) are built but their slots have NOT been
  sent — NOT hunted; they follow separately. FULL LEDGER VERIFIED: slots 1–85
  cover homepage drying + 28 inner pages × 3 (condo-leak through
  fort-myers-beach + contact) — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:51 PKT — page 29 /how-it-works/ built + parent-verified
  (5a64231, verifier 76 PASS); its 3 slots added to the same hunt (now 88 total —
  92 sitewide, 4 installed + 88 hunting): how-it-works-hero.jpg (water damage
  restoration process — a real job mapping moisture with a meter),
  how-it-works-steps.jpg ("The Water Damage Drying Process in Fort Myers: What
  Happens After You Call, Step by Step" — a real job extracting standing water),
  how-it-works-readings.jpg ("What a Daily Reading Looks Like" — a real job
  checking readings at marked spots). NO geo-tags on how-it-works. Alts verified
  0 em dashes. Page notes: the 9 steps are a TABLE (not a numbered list). Page
  30 /about/ is built but its slots have NOT been sent — NOT hunted; they follow
  separately. FULL LEDGER VERIFIED: slots 1–88 cover homepage drying + 29 inner
  pages × 3 (condo-leak through contact + how-it-works) — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:51 PKT — page 30 /about/ built + parent-verified
  (75300da, verifier 75 PASS); its 3 slots added to the same hunt (now 91 total —
  COMPLETES ALL 32 PAGES: 95 slots sitewide, 4 installed + 91 hunting):
  about-hero.jpg (a real job drying a home to moisture readings),
  about-work.jpg ("Who Handles Water Damage in Fort Myers and Lee County? What
  We Do and What We Leave to Other Trades" — a real job removing water and
  drying the structure), about-guides.jpg ("How the Guides on This Site Are
  Written for Lee County Homeowners" — a real job with moisture readings logged).
  NO geo-tags on about. Alts verified 0 em dashes. Page notes: schema is
  AboutPage (no Service node) — not an image concern. NO MORE PAGES EXIST — the
  hunt scope is COMPLETE at 91 slots. FULL LEDGER VERIFIED: slots 1–91 cover
  homepage drying + all 30 inner pages × 3 — NO slot missed.
- FOLLOW-UP 2026-11-30 ~03:55 PKT — pages 32 /privacy-policy/ (7ab1c06, verifier
  69 PASS), 33 /terms/ (534eb66, verifier 70 PASS) and 34 /disclaimer/ (99af4ba,
  verifier 80 PASS) built + parent-verified; their 9 slots added to the same
  hunt (now 100 total — COMPLETES ALL 35 PAGES: 104 slots sitewide, 4 installed
  + 100 hunting): privacy-policy-hero.jpg (how the company handles information
  you share), privacy-policy-sharing.jpg ("When we share information" — only
  with the crew, service providers and others named in the policy),
  privacy-policy-choices.jpg ("Your choices" — ask what is held, correct it,
  delete it or opt out); terms-hero.jpg (water damage help in Fort Myers and
  Lee County), terms-use.jpg ("Acceptable use" — general information about
  water damage), terms-contact.jpg ("Contact us" — call 239-356-3708 answered
  24/7); disclaimer-hero.jpg (general information about water damage),
  disclaimer-safety.jpg ("Health and safety" — call 911 if anyone is in
  danger), disclaimer-questions.jpg ("Questions about this site" — call
  239-356-3708 answered 24 hours a day). NO geo-tags on any legal page. All
  three are legal pages (noindex, no schema) — generic real job frames are
  acceptable, but they must still be real jobs, no stock photos. Alts verified
  0 em dashes on all three. Page notes: only ONE btn-call in main on each (no
  closing CTA band); "Last updated: November 19, 2026" visible on privacy-policy
  and terms as paste content; NO "Last updated" line on disclaimer (do not add
  one). NO MORE PAGES EXIST — the hunt scope is COMPLETE at 100 slots. FULL
  LEDGER VERIFIED: slots 1–100 cover homepage drying + all 33 inner pages
  × 3 — NO slot missed.
- ALT-TEXT DASH FLAG (page-19 builder, 2026-11-30 ~03:19 PKT): 11 img alt attributes
  across 5 page files still contain em dashes (cabinets.astro, commercial.astro,
  cost.astro, floors.astro, water-heater-leak.astro — grep-verified). The 0-dashes
  gate would trip on install. INSTALL RULE: rewrite EVERY installed image's alt
  text WITHOUT any em/en dash (comma or hyphen) before building; hunter alt drafts
  must be dash-free too (told in the 03:19 follow-up). Page-19's own 3 alts are
  already dash-free.
- PARALLEL WORK NOTE — UPDATED 2026-11-30 ~03:19 PKT: the "Call-to-Action" heading
  removal retrofit (owner rule, coordinator 314fe2e8) is running on pages 12–18 in
  parallel (HEAD already 98ef505, appliance-leak). Standing rule stays: at install
  time, if any page file is dirty from another coordinator's in-flight edit, SKIP
  that page and note it — never overwrite another coordinator's uncommitted edit.
  Page 20 /cost/ pasted ~03:16 PKT, builder bb2e2cc8 running — its 3 slots follow
  separately.

## 2026-11-30 ~02:05–02:20 PKT — Page 7 /condo-leak/ built, verifier ALL PASS
- Source paste-condo-leak-2026-11-30.md. Title 54, meta 150, H1 "Condo Water Damage
  in Fort Myers, FL: Leak From the Unit Above", canonical /condo-leak/, breadcrumb visible.
  H2 12 (10 content + FAQ + closing), H3 20 (12 FAQ + 8 chrome), tables 3, numbered
  lists 2 (do-first 8, drying 5), FAQ 12 == 12 schema, no links in FAQ answers.
  Schema verbatim (WebPage, BreadcrumbList, Service, FAQPage); Service keeps url +
  description and has NO mainEntityOfPage — as pasted, nothing added; FAQPage keeps
  isPartOf #webpage. Word-diff SET 0/0. Verifier qa/verify-condo-leak.py exit 0.
- LINKS: ZERO body links — paste has NO [link ->] annotations; all 9 "See X" mentions
  left PLAIN TEXT per standing rule (flagged in FINDINGS-condo-leak.md, owner's call).
  Only internal href in <main> is "/" (breadcrumb Home). 0 self-links.
- NO trust strip: paste carries no trust line, nothing invented (flagged in findings).
- Image slots defined, UNFILLED: condo-leak-hero.jpg, condo-leak-units.jpg,
  condo-leak-drying.jpg — separate image coordinator fills sitewide afterward.
  NO geo-tags on this page (4/5 sitewide budget used by homepage integration).
- Playwright probe: overflow 0 at 320/390/1440 (320 tables swipe inside .table-wrap);
  tap targets >=44px; mobile menu opens at 390; screenshots viewed, defects none.
- Findings: qa/FINDINGS-condo-leak.md. LOCAL ONLY, no push/deploy.

## 2026-11-30 ~02:15–02:30 PKT — Page 9 /vacant-home/ built, verifier ALL PASS
- Source paste-vacant-home-2026-11-30.md. Title 59, meta 141, H1 "Vacant Home Water Damage in Fort Myers, FL", canonical /vacant-home/, breadcrumb visible.
  H2 13 (11 content + FAQ + closing), H3 17 (9 FAQ + 8 chrome), tables 3 (at-a-glance 2x5,
  room-by-room 2x9, smart devices 3x4), numbered lists 3 (do-first 6, musty 5, drying 5),
  FAQ 9 == 9 schema, no links in FAQ answers. Trust strip exactly 2 items as pasted
  ("Answered 24/7", "Moisture readings logged"); "At a glance" rendered as a bold label
  paragraph, not a heading, so H2 stays 13. Closing call line keeps the middle-dot
  separator as pasted. Byline + page-tags stripped (gates pass).
  Schema verbatim (WebPage, BreadcrumbList, Service, FAQPage); WebPage has NO name and
  NO description, Service has NO description — as pasted, nothing added; Service keeps
  url, no mainEntityOfPage; FAQPage keeps isPartOf #webpage. Word-diff SET 0/0.
  Verifier qa/verify-vacant-home.py exit 0 first run.
- LINKS: ZERO body links — paste has NO [link ->] annotations; all 11 "See X" mentions
  left PLAIN TEXT per standing rule (flagged in FINDINGS-vacant-home.md, owner's call).
  Only internal href in <main> is "/" (breadcrumb Home). 0 self-links.
- Image slots defined, UNFILLED: vacant-home-hero.jpg, vacant-home-rooms.jpg,
  vacant-home-drying.jpg — separate image coordinator fills sitewide afterward.
  NO geo-tags on this page. (Integrator note: page-9 slots follow separately; the
  current hunt covers 22 slots and reports without waiting for page 9.)
- Playwright probe (own server :8903): overflow 0 at 320/390/1440 (smart-devices table
  387px swipes inside .table-wrap); tap targets >=44px; mobile menu opens at 390;
  screenshots viewed, defects none.
- Findings: qa/FINDINGS-vacant-home.md. LOCAL ONLY, no push/deploy.
- NOTE: this PROGRESS.md entry is in the working tree but NOT committed with the page —
  the file carries the image integrator's in-flight edits (same as the page-8 precedent);
  fold it into the commit after the integrator lands.

## 2026-11-30 ~03:00 PKT — Call-button-after-intro retrofit DONE sitewide (coordinator 47415b80, parent-verified)
- Owner order 2026-11-30 ~02:54 PKT: after EVERY page's intro a real Call button MUST appear.
  9 pages got the button added + committed; 6 already had it; all later pages built it in.
  Intro button measures 277x56 at 1440, 258x56 at 390 (>= 44px). Standing rule: every future page
  builds the intro Call button in.

## 2026-11-30 ~03:13–04:0x PKT — "Call-to-Action" heading removal retrofit DONE (coordinator 314fe2e8)
- Owner order 2026-11-30 ~03:13 PKT: paste-structure labels are NEVER rendered ("Intro", the
  "Call-to-Action" heading, numbered paste labels are structure markers, not content). The closing
  CTA is JUST the CTA paragraph + Call button, NO heading. Retrofit removed the visible heading
  from built pages; verified 2026-11-30 ~04:0x PKT that remaining matches are only comments/notes.

## 2026-11-30 — Pages 8–34 built (consolidated; per-page detail in qa/FINDINGS-<slug>.md)
- All 34 pages built + parent-verified READY, LOCAL ONLY (word-diff 0, FAQ counts exact, H1=1,
  schema verbatim, overflow 0, contrast >= 4.5:1). Commits (Noorullahmian author):
  - 8 /cast-iron-pipe/ 818f42f, FAQ 12. H1 uses ", FL" per field table; NO FAQ H2; NO trust strip;
    ZERO body links (7 mentions).
  - 10 /burst-pipe/ 8e452b0, FAQ 10. ZERO body links (11 mentions).
  - 11 /mobile-home/ 1b10dbc, FAQ 10. Builder's own catch: first build mis-transcribed the last
    FAQ answer by copying the pattern from earlier pages; word-diff missed it, the FAQ
    text==schema gate caught it. Lesson (AGENTS.md): schema must be extracted programmatically,
    never hand-transcribed.
  - 12 /slab-leak/ 98ecb39, FAQ 10. NO trust strip, NO At-a-glance table, TWO lede paragraphs,
    closing CTA heading literally "Call-to-Action", ONE CTA paragraph, NO separate closing call line.
  - 13 /flood-cleanup/ 09f995d, FAQ 10. Same structure as 12.
  - 14 /water-heater-leak/ 9e9643f, FAQ 10. Same structure; breadcrumb "Home" exclusion documented.
  - 15 /appliance-leak/ 270b638, FAQ 10. Keyword Plan (1-1-1) is SEO metadata only, NOT rendered,
    NOT in schema, words excluded from word-diff.
  - 16 /floors/ 3b69692, FAQ 10.
  - 17 /cabinets/ 1061745, FAQ 10. FAQ heading "Frequently Asked Questions" as pasted.
  - 18 /commercial/ 72c783e, FAQ 10. FAQ heading "Frequently Asked Questions".
  - 19 /first-hour-checklist/ 0ad219c, FAQ 10. "Intro" label NOT rendered, "Call-to-Action" heading
    NOT rendered (H2 count 8, not 9); shared stylesheet step-counter fix: `content: "0"
    counter(step)` rendered step 10 as "010" — fixed to `counter(step, decimal-leading-zero)` in
    src/styles/global.css (01–09 identical, 10 correct), protects every future page with 10+ steps.
  - 20 /cost/ 9b84259, FAQ 10. ONE intro paragraph in the HERO as lede, hero-cta directly after;
    "Same Leak, Two Outcomes" table has an EMPTY first header cell, rendered blank; breadcrumb
    exclusion CONFIRMED (paste has ZERO standalone "home").
  - 21 /insurance/ 3709fa6, FAQ 10. FAQ heading is the single word "FAQ"; keyword plan NOT rendered.
  - 22 /cape-coral/ df6367d, FAQ 8. Area page; breadcrumb "Service Areas" stays PLAIN TEXT until
    /areas/ is built (pending link).
  - 23 /lehigh-acres/ 47a16a1, FAQ 8. areaServed is a SINGLE OBJECT of type "Place" (NOT "City");
    "ZIP Codes We Cover" is a PARAGRAPH, not a table.
  - 24 /north-fort-myers/ 0b217e1, FAQ 8, verifier 78 PASS. areaServed single Place; "ZIP Codes and
    Neighborhoods" is a paragraph.
  - 25 /fort-myers-beach/ 892c2c5, FAQ 8, 77 PASS.
  - 26 /estero/ 50e7756, FAQ 8, 80 PASS.
  - 27 /bonita-springs/ 64ca3d2, FAQ 8, 75 PASS.
  - 28 /areas/ 7e1b79c, areas hub, 74 PASS.
  - 29 /how-it-works/ 5a64231, guide page, 76 PASS. The 9 steps are a TABLE (not a numbered list).
  - 30 /about/ 75300da, 75 PASS. Schema is AboutPage (no Service node).
  - 31 /contact/ 8303212, 75 PASS. Phone-only page (no form, no email — do not add one); Contact
    Details table has NO street address (footer address only).
  - 32 /privacy-policy/ 7ab1c06, 69 PASS. Legal page, noindex, no schema; only ONE btn-call in
    main (no closing CTA band — "Contact us" section closes the page); "Last updated:
    November 19, 2026" visible as paste content.
  - 33 /terms/ 534eb66, 70 PASS. Same notes as privacy-policy. (HEAD at image-integration time.)
  - 34 /disclaimer/ 99af4ba, 80 PASS. Legal page, noindex, no schema; only ONE btn-call in main;
    NO "Last updated" line (none in the paste — do not add one).
- OPEN FLAG (verbatim, do NOT fix without owner's word): drying page schema areaServed has only 6
  cities, Fort Myers Beach MISSING.
- LINKS scope (parent total 2026-11-30 ~03:55 PKT): 28 link-free pages, 268 mentions (254 base +
  privacy 3 + terms 6 + disclaimer 5). The live options widget (labelled "dono pages") still stands;
  a "haan" tap applies to ALL of them.

## 2026-11-30 ~04:20–05:xx PKT — Image integration COMPLETE (integrator 8b7d4fff; LOCAL ONLY, not committed)
- Hunter subagent 7e5babf2 delivered 99 YouTube-frame candidates to qa/images/candidates2/ +
  qa/images/IMAGE-REPORT-2.md (419 lines): HEADLINE — 99 FALLBACK, 1 EMPTY, 0 spec-filled. The
  YouTube web client is blocked for full-res downloads (SABR-only / "Only images are available for
  download" even with a valid PO token); Android client serves only 640x360. Integrator re-tested
  the web client 2026-11-30 ~04:0x PKT on 8R7hLGBumgU — STILL BLOCKED. Every entry carries its
  exact video ID + timestamp for a full-res re-download when the block rotates (wrapper
  qa/images/dl2/ytweb.sh ready; re-crop with qa/images/dl2/assemble.py).
- Integrator viewed ALL 99 candidates full-size personally (qa/images/INSTALL-VERDICTS.md):
  90 INSTALL as-is; 5 INSTALL with CORRECTED alt (slots 2, 20, 81, 89, 96 — hunter draft
  contradicted by the pixels); 4 INSTALL with EXTRA CROP (slots 23, 33, 36, 79 — caption remnants
  cleared, all re-viewed clean after install); 0 whole-frame rejections; 1 EMPTY (slot 24).
- Slot 24 vacant-home-rooms.jpg stays EMPTY after exhaustive hunting (hunter's 4 videos + integrator's
  4: hBVIO1EFaOg illustrative graphics, bFaja-I9yFc dark/shaky, ycKJUi069n0 stock promo,
  e7nGhQxy9a4 talking-head + captions). Needs a NEW video (real room-by-room inspection walkthrough
  of a vacant/seasonal home); re-download cannot fix it. Figure is existsSync-gated: renders nothing.
- Install: qa/images/install-round2.py — 99 files installed, 34 pages edited, EXIF verified
  (ImageDescription "fortmyerswaterdamagerestoration.us" on all 99; GPS 26.62038, -81.84318 ONLY on
  drying.jpg, the 5th geo-tag — budget now 5/5 COMPLETE, homepage only). No upscaling; width/height
  attributes = each file's REAL pixel size; alts dash-free (5 corrected, 11 pre-existing dash alts in
  cabinets/commercial/cost/floors/water-heater-leak replaced at install). Two script bugs fixed
  pre-run (global/nonlocal closure; ROOT two levels instead of three — first run failed before any
  edit). Homepage 4 round-1 frames unchanged (hero 495x371, crew-work 1132x631, leak-damage
  1132x637, flood-storm 1132x540; GPS verified on all 4 at 26.62038, -81.84318).
- Reuse check on the installed set (fresh disk reads, qa/images/reuse_check.py): 0 exact md5 matches
  vs the 99 PHP images; 8 CLOSE aHash flags all adjudicated false positives by full-size viewing;
  one real near-duplicate (cost-sizes vs slab-leak-drying) caught pre-install and fixed with a
  different-video frame.
- Rebuild: npm run build exit 0, 34 pages. ALL 34 verifiers exit 0. 0 em/en dashes in dist/.
  103 unique img refs in dist; 106 JPGs in public/images/ (103 src= refs + 3 @2x srcset-only).
  vacant-home-rooms: 0 refs in dist (correctly absent).
- Probe (qa/shoot-round2.py v2, preview :8901): overflow NONE at 1440/390/320 on all 34 pages;
  103/103 images loaded; ONE ratio flag — vacant-home-hero natural 421x300 (1.403:1) vs displayed
  495x371 (4:3) — NOT distortion (hero CSS aspect-ratio:4/3 + object-fit:cover = cover crop,
  confirmed visually). v1 shoot flaw: lazy figures below the fold measured nw=0 / blank — fixed
  by resizing the viewport to full page height + 2s wait before measuring/shooting. Path bug:
  shoot + slicer wrote to ~/workspace/qa/shots/round2/ (three-dirname ROOT, wrong for qa/ scripts);
  120 v2 files moved into the project dir, stray dir removed, both scripts fixed.
- Screenshots: qa/shots/round2/ (34 desktop full + 34 mobile top + 51 slices; small/ = 85
  downscaled 720w). ALL VIEWED by the integrator: 34/34 desktop PASS, 34/34 mobile PASS. Footers
  4-column clean, NAP identical on every page. Weakest installed frames disclosed in
  qa/FINDINGS-homepage-images.md (areas-permits mid-dissolve ghosting; cabinets-hero 202x151
  softest; same-video concentration in hub/legal slots; estero hero Brooklyn / pays Charlotte;
  cape-coral-water video Texas; DRI-EAZ branding on burst-pipe-drying; insurance 56/58
  near-duplicate; cabinets-drying letterbox bars).
- Findings: qa/FINDINGS-homepage-images.md (sitewide narrative + 99-row ledger) + "Images (round 2)"
  section appended to all 34 qa/FINDINGS-<slug>.md files (homepage section in
  qa/FINDINGS-homepage.md; qa/FINDINGS-water-removal.md created — none existed for page 2).
  Ledger: qa/images/ledger-round2.md. Script: qa/images/write-findings.py (bugs fixed in-round:
  ROOT three dirnames; report regex must allow the (channel) parenthetical before the @ timestamp;
  img regex must be attribute-order independent — homepage srcset tags put alt after srcset/sizes).
- NOT committed (per parent's 2026-11-30 ~04:50 PKT instruction — parent commits after the integrator
  lands, because parallel coordinators edit the same page files). Parallel work at land time:
  contact-map coordinator DONE + parent-verified (map embed on /contact/ after the Contact Details
  table, verifier 83 PASS; map tiles do not render in VM headless Chromium — environmental);
  breadcrumb retrofit + sitewide sweep coordinator running (6 "Service Areas" crumbs -> /areas/
  links; footer NAP + footer-proper + heading-break + schema top-class checks). Screenshots above
  are the 23:34 build — pre-map, pre-retrofit.

## LIVE-REVIEW FIX + A-to-Z QA ROUND — 2026-11-30 (owner reviewing live; coordinator, local only, push #2 by parent)
- Fixes 1–9 done: (1) eyebrow ::before bar deleted globally — breadcrumb→eyebrow→H1 zone clean on all 34 pages; (2) contact H1 numbers removed (owner-authorized, phone stays in button/table/footer/schema) — 0 H1s with digits, 34/34; (3) intro call button proven 34/34 (13 two-paragraph pages post-intro button, 21 single-paragraph hero-cta after lede — 9 of the 13 carry it as a second hero-cta div, not intro-cta class); (4) footer CSS-only 1319px→871px @1440, Services 2 columns, all 34 footer links intact, single column ≤640px; (5) new favicon (dark square, larger mint drop, white ripple arc, dark dot) — renders cleanly 16–64px; (6a) cabinets + cast-iron heroes re-cropped 504×396 (rightmost 24 cols were pure white in the files); (6b) float-call hidden while hero visible via IntersectionObserver — probe @500×700 hidden at load, visible after scroll, exactly 1 pill/page; (7) one-source audit BEFORE table measured (pages.dev + 155abc49 preview serve 200 ✗; www 000 as-is, do NOT attach); functions/_middleware.js written + logic-tested (5/5 stub cases), copy at ~/workspace/astro-deploy/functions/_middleware.js — AFTER table needs push #2 (verify uses_functions true); (8) p a[href^="tel:"] underline removed — probe: lede tel none, td tel still underlined; 3 li tel: links still underlined (home step 04, cast-iron "Phone:", condo "Phone:") — open scope question, one-line widening if he wants it; (9) over-bolding: 588→397 strongs in <main> (191 un-bolded, 12 p-labels restored after a classifier bug), 0 whole-line / 0 long-lead li strongs; 7 verifiers updated to plain-text checks.
- A-to-Z: shoot-a2z.py full-page 1440+390 all 34 + footer zones + overflow 1440/390/320/500; slow-scroll image probe 0 broken (fast-scroll flags were a measurement artifact); table probe 72 tables, 41 in scrollable wrappers, 0 problems. ALL 34 desktop PASS + ALL 34 mobile PASS with own eyes. Findings: qa/FINDINGS-live-fixes-qa.md.
- Final guard: npm run build exit 0 (34 pages), ALL 35 verifiers exit 0, H1-digit check 0/34. Committed locally on top of 92f51c6 (author Noorullahmian <noorullahchhachher3@gmail.com>). NOT pushed — parent pushes #2 (main + cloudflare-pages, token supplied) after this report. Open owner calls: links decision (268 mentions plain), li-tel scope, Estero H1 widow, cast-iron FAQ H2, drying schema 6-city areaServed, water-removal crumb name.
