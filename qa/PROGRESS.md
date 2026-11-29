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
