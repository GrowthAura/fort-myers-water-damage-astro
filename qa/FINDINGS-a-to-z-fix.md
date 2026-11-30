# FINDINGS — A-to-Z Fix Round (2026-11-30)

Fixes the A-to-Z QA findings (qa/FINDINGS-a-to-z.md, HEAD 02f951a) that the
owner could be decided without: **P1 blocker, M1 major, m2, m6, m3** plus the
10 alt-vs-pixel mismatches. **NOT touched (owner decisions): m1** (cast-iron-pipe
FAQ H2 wording), **m4** (trust-strip wording), **m5** (sitemap/robots shape).

Build base: 02f951a (A-to-Z findings commit). All work local; nothing pushed.

## 1. P1 (BLOCKER) — slab-leak-signs.jpg showed a gloved hand — FIXED

- **Defect:** the installed image (1100x529) showed a black-gloved hand gripping
  the bottom of the digital moisture meter along the bottom edge, cut off by the
  frame. The original people-photos audit (115f381) wrongly called it clean; the
  A-to-Z re-checker found it at 3x/4x zoom and the parent confirmed it with own
  eyes. The live alt text even described the hand.
- **Source check:** viewed the ledger video sheet `qa/images/dl2/6r1Rs6TcLAQ-sheet.jpg`
  — the gloved hand is in EVERY meter frame of that video; no clean meter-alone
  frame exists. Decision: **illustration** (the other scene in that video,
  drying equipment, is a different subject).
- **Fix:** generated a flat-3D illustration (media-generation, 1920x1280) of a
  digital moisture meter reading "006%" standing alone against a white baseboard
  on a beige tile floor — no hand, no person, no text other than the meter's own
  display. Installed via `qa/images/install-a2z-fix.py` (centre-crop to the slot
  ratio, LANCZOS to exact 1100x529, same filename, EXIF ImageDescription only,
  no GPS, no XMP). Installed md5 `337a9e4b0cb9`, dims verified exact.
- **Alt corrected** (`src/pages/slab-leak.astro:94`): "Illustration of a digital
  moisture meter reading 006 percent against a white baseboard and tile floor"
  (was: "A gloved hand holding a digital moisture meter against a tile floor at
  the baseboard"). No em/en dashes — the site's 0-dashes gate holds.
- **Reuse net** (fresh disk reads, `qa/images/reuse_check.py`, 99-image PHP
  corpus `fort-myers-php/out/`): 0 exact md5. One 8x8 aHash flag, dist 10 vs
  `hero-about.jpg` — **adjudicated NOT reuse** by full-size viewed pixels:
  hero-about is a real photo of three men loading drying equipment into a white
  van on a suburban street (a completely different scene); 16x16 aHash dist
  66/256 (same photo would be 0-2/256); aspect-matched MAD 82.33 (same photo
  0.5-3). The 8x8 flag is a false positive — both images are bright/washed-out,
  which collapses the 8x8 hash.
- **Verified:** installed file viewed at 100% (meter alone, no hand); rendered
  in-page at 1440 in `qa/a2z-fix-shots/slab-leak-figure-1440.png`; slab-leak
  verifier exit 0 (word-diff 0).

## 2. M1 (MAJOR) — sticky call pill covered the open mobile menu — FIXED

- **Defect:** the fixed "Call 239-356-3708 24/7" pill floated over the open
  mobile menu and hid the "How It Works" Resources link (only "How It W…"
  visible). Parent confirmed with own eyes in `qa/a2z-shots/menu-open-home-390.png`.
- **Fix:** hide the pill while the mobile menu is open. New class
  `.float-call--menu-open { display: none; }` in `src/styles/global.css`
  (next to `.float-call--hidden`) — a **separate class** from `--hidden` so it
  never fights the hero IntersectionObserver, which owns `--hidden`.
  `src/layouts/Layout.astro` script: hoisted `const floatCall =
  document.querySelector('.float-call');` to the top of the script (removing
  the later duplicate declaration in the observer block); the toggle click
  handler now does `floatCall?.classList.toggle('float-call--menu-open', open)`;
  menu-link click and Escape both do `floatCall?.classList.remove(...)`.
  The link-click and Escape paths also reset `aria-label` to "Open menu"
  (they previously left it as "Close menu" after the menu closed — no visible
  text change, a11y correctness only). CSS/JS only; no words changed.
- **Verified:** open-menu screenshots at 390 AND 320
  (`qa/a2z-fix-shots/menu-open-home-390.png`, `menu-open-home-320.png`) show
  "How It Works" fully visible with no pill anywhere on screen; probe:
  `aria-expanded=true`, `aria-label="Close menu"`, pill computed
  `display: none` at both widths.
  - Probe note: the script's `elementFromPoint` check returned "header-inner"
    because it measured the FIRST `a[href='/how-it-works/']` in DOM order — the
    hidden desktop-nav link (display:none, rect 0,0,0,0) — not the mobile-menu
    link. The screenshots are the real evidence and they are unambiguous.
- Header verifier exit 0 (nav structure/links/footer sha256 unchanged — the
  change is script + CSS only).

## 3. m2 — home "Open in Google Maps" link nearly invisible (1.92:1) — FIXED

- **Defect:** `.map-link` set no colour, so it inherited `#14532d` on the dark
  `.map-wrap` background (`#0a1d15`) — 1.92:1.
- **Fix** (`src/styles/global.css:296`): `.map-link { ... color: var(--mint-soft); }`
  and `.map-link:hover { background: var(--paper); color: var(--h2); }`.
  The hover colour flip is required because the existing hover sets a light
  paper background — mint-soft on paper would be ~1.5:1, unreadable.
- **Measured (Python, WCAG, not assumed):** mint-soft `#7ee8a8` on ink
  `#0a1d15` = **11.67:1**; mint `#45e08a` on ink = 10.24:1; old `#14532d` on
  ink = 1.92:1 (confirms the A-to-Z). Hover: `#14532d` on paper = ~8.36:1.
  Computed colour in the rendered page: `rgb(126, 232, 168)` = `#7ee8a8`.
- **Verified:** visually legible in `qa/a2z-fix-shots/home-map-link-1440.png`
  (first capture missed the link — scroll settled mid-page; retaken with
  scroll-to-bottom + `scrollIntoViewIfNeeded` + 800ms settle). The dark box
  above the link is the Google Maps iframe with no tiles in headless Chromium
  (VM cannot reach google.com/maps — known environmental artifact; tiles were
  confirmed rendering live earlier via a real browser).

## 4. m6 — hamburger stayed 3 lines with the menu open (no X) — FIXED

- **Fix** (`src/styles/global.css`): `.menu-toggle span` gains
  `transition: transform .2s ease, opacity .2s ease;` plus rules
  `.menu-toggle[aria-expanded="true"] span:nth-child(1) { transform:
  translateY(7px) rotate(45deg); }`, `nth-child(2) { opacity: 0; }`,
  `nth-child(3) { transform: translateY(-7px) rotate(-45deg); }`.
  Geometry: spans are 2px tall with 5px gaps, so their centres are 7px apart —
  the outer spans translate 7px to the centre and rotate 45 degrees; the middle
  fades. Keyed off `aria-expanded`, which already flipped correctly.
- **Verified:** the X is clearly visible top-right in both open-menu shots
  (390 + 320, same files as M1). aria-expanded already flips correctly; closing
  still works (link-click and Escape paths reset it).

## 5. m3 — /lehigh-acres/ hero + first body figure were the same well-tank scene twice — FIXED

- **Defect:** hero (880x660, indoor pressure tank + copper pipes + gauge) and
  first body figure `lehigh-acres-well.jpg` (1474x663) showed the same subject
  on one page — different files, same scene (A-to-Z confirmed by viewed pixels).
- **Choice + why:** re-did the **body figure** (the candidate named in the brief),
  not the hero. New subject: a **different well component — the outdoor wellhead**
  (steel dome cap on a pipe from a concrete pad, grey pressure-switch box +
  conduit, palms, fence, hibiscus in a Florida yard). The hero keeps the indoor
  pressure tank; the figure now shows the outdoor wellhead — two different
  components, no duplication. A real alternate frame did not exist in the
  ledger's sources for this slot, so it is a generated flat-3D illustration
  (media-generation, 1920x1280), installed via the same script (centre-crop,
  LANCZOS to exact 1474x663, same filename). No person, no text.
- **Alt corrected** (`src/pages/lehigh-acres.astro`): "Illustration of a
  residential water well head with a steel cap, pressure switch box and conduit
  on a concrete pad in a yard" (was: "Illustration of a well pressure tank with
  a pressure gauge and blue PEX pipe").
- **Reuse net:** 0 exact md5; nearest 8x8 aHash dist 18 (hero-areas) — no flag.
- **Verified:** installed file viewed at 100% (wellhead scene, distinct from
  the hero); rendered in-page at 1440 in
  `qa/a2z-fix-shots/lehigh-acres-figure-1440.png`; lehigh-acres verifier exit 0
  (word-diff 0).

## 6. The 10 alt-vs-pixel mismatches — ALREADY FIXED, no action

The A-to-Z re-checker's §4 table listed 10 alts claiming a person the installed
pixels don't show (e.g. about-work "two workers", burst-pipe-hero "person in
overalls"). The fix coordinator verified the LIVE alt for all 10 files before
this round started: **all 10 were already corrected by the people-photos wave-2
alt pass (commit 8249b9b, 38 alt rewrites)**. The re-checker's table described
ledger/old alts, not live alts. No changes made, no action needed.

Live alts verified (sample): about-guides "A digital moisture meter showing a
reading against a damp wall with a blue air mover nearby"; about-work "A
basement room with an orange wet vacuum and a green dehumidifier and flood cut
baseboards"; ac-leak-hero "A rust stained condensate drain pan under a ceiling
air handler"; appliance-leak-drying "Illustration of a white box fan on a
carpeted floor next to a wood vinyl plank floor"; areas-areas "Illustration of
a flooded porch with floodwater and damaged palm trees behind it in Lee County,
Florida"; bonita-springs-river "Illustration of a flooded residential street
with two blue dumpsters floating in brown floodwater";
bonita-springs-services "Illustration of a living room being dried with a blue
air mover and furniture covered in plastic sheeting"; burst-pipe-drying "Clear
floor drying mats laid out in a kitchen with blue air movers and a
dehumidifier"; burst-pipe-hero "Open bathroom sink cabinet with a cracked pipe
spraying water and a wrench inside"; cast-iron-pipe-cleanup "Illustration of a
flood cut room with exposed studs, stacked drywall, a dehumidifier and a wet
vacuum".

## 7. Verification summary

- **Build:** `npm run build` exit 0, 34 pages (re-run after the sitemap /
  llms.txt / robots.txt files were added to `public/` — the static files are
  in `dist/`).
- **Verifiers:** all 35/35 exit 0, word-diff 0 (re-run fresh after the sitemap
  work, with the strengthened legal-exclusion gates — see §10).
- **Sitemap / robots / llms verification** (preview server, script
  `/tmp/verify-sitemap.py`, ALL PASS): sitemap.xml + 4 children 200; 31
  unique locs all 200; no priority/changefreq/image; all lastmods 2026-11-30;
  all 3 legal slugs absent; robots.txt 200 with 13/13 AI Allows, 0 Disallow,
  Sitemap line; llms.txt 200 with 34 entries, all apex.
- **Schema audit** (`qa/schema-audit-aeo.py`): 31 files, 0 parse errors;
  FAQPage 31/31 (296 entities, 0 not-visible); BreadcrumbList 30/31 (home
  correctly absent); no fake ratings/reviews/social sameAs. See §12.
- **Overflow sweep** (`qa/overflow-sweep.py`, :8901 preview, 102 checks): **40
  failures — all TABLE/THEAD/TR/TBODY in swipeable wrappers, every one with
  scrollWidth == viewport.** Identical to the links-merge baseline profile
  (102/40). **0 new page overflow.** (The A-to-Z run showed 39; the one-count
  difference is the borderline north-fort-myers table at 320 flipping by a
  pixel — table-only, scrollW == viewport, pre-existing.)
- **Screenshots viewed by the coordinator** (all in `qa/a2z-fix-shots/`):
  open menu @390 + @320 (M1 + m6), slab-leak figure @1440 (P1),
  lehigh-acres figure @1440 (m3), home map link @1440 (m2).
- **Contrast:** recomputed in Python (WCAG), not assumed — see §3.

## 8. Review pack

Rebuilt from the fixed build with `qa/build-a2z-pack.py` (fresh renders via
`qa/shoot-a2z.py`, 107 shot files, exit 0):
- **PACK:** `~/workspace/your_files/fort-myers-a-to-z-review-pack.pdf` —
  **136 pages, 80.7 MB** (desktop full-page + mobile 3-slice per page,
  labelled). Same page count as the pre-fix pack (136); the renders are fresh
  from the fixed build.

## 10. m5 — Sitemap (owner decision, this round) — ADDED

His words 2026-11-30 ~14:30 PKT: "sitemap proper fit ho" — the proper fit is
the section-split sitemapindex already approved for this site's PHP version
(and Tulsa/Lancaster/Cape Coral). **Static files in `public/`** (so they ship
in `dist/`); NO Astro sitemap integration was added to `astro.config.mjs`.
Generated by `qa/gen-sitemap-llms.py` from each page's OWN frontmatter
canonical — no hand-transcription. Rule (his standing sitemap rule): **loc +
lastmod ONLY** — no priority, no changefreq, no images. lastmod **2026-11-30**
everywhere.

- `sitemap.xml` — sitemapindex, 4 children (all apex, lastmod 2026-11-30).
- `sitemap-pages.xml` — 3 URLs: `/`, `/about/`, `/contact/`.
- `sitemap-services.xml` — 17 URLs: water-removal, drying, sewage-cleanup,
  ac-leak, ceiling-leak, condo-leak, cast-iron-pipe, vacant-home, burst-pipe,
  mobile-home, slab-leak, flood-cleanup, water-heater-leak, appliance-leak,
  floors, cabinets, commercial.
- `sitemap-guides.xml` — 4 URLs: first-hour-checklist, cost, insurance,
  how-it-works.
- `sitemap-areas.xml` — 7 URLs: cape-coral, lehigh-acres, areas (hub),
  north-fort-myers, fort-myers-beach, estero, bonita-springs.
- **Total 31 URLs** (34 pages minus the 3 legal pages). Legal pages
  (privacy-policy, terms, disclaimer) are EXCLUDED from every file.
- **Verified via the :8901 preview** (`/tmp/verify-sitemap.py`, all PASS):
  sitemap.xml + all 4 children return 200; 31 unique locs, **all 31 return
  200**; no priority/changefreq/image string in any file; all lastmods
  2026-11-30; all 3 legal slugs absent from all 5 served files.
- **Verifier gates updated** (same class as the earlier links-gate update — the
  owner's m5 order supersedes the old "no sitemap exists" assumption):
  `verify-terms.py`'s stale "no sitemap exists" assertion now checks the page
  is absent from all 5 sitemap files; `verify-privacy-policy.py`'s check
  (which only read the index — vacuous, since the index lists child sitemaps,
  not pages) now checks all 5 files; `verify-disclaimer.py` had no sitemap
  gate and now has the same one. All 3 gates pass. `astro.config.mjs` still
  has NO sitemap integration (the old terms check for that still passes).

## 11. llms.txt (owner order, this round) — ADDED

`public/llms.txt` (ships in `dist/`), generated by `qa/gen-sitemap-llms.py`
from each page's OWN title + meta description (frontmatter, verbatim — no
invented description, service, or claim).

- Header: `# Fort Myers Water Damage Restoration Pros` + the homepage's own
  meta description as a quote + a service-area line (the 7 cities + Lee
  County, Florida, from the paste's own areaServed data; phone 239-356-3708,
  answered 24/7).
- Sections: Pages (3), Services (17), Guides (4), Service Areas (7) — **31
  indexed pages**, each `- [Title](apex URL): description`.
- **Legal section** (clearly marked `## Legal`): the 3 legal pages with their
  own titles + descriptions — 34 entries total.
- **Verified via preview:** `/llms.txt` returns 200, 34 entries, every URL an
  apex URL, Legal section present, brand + phone present.

## 12. Schema audit for AEO/GEO (owner order, this round) — AUDITED, 0 ERRORS

Audit script `qa/schema-audit-aeo.py` (reads `src/data/*-schema.json` + dist
HTML; the schema is the paste's JSON-LD verbatim — never hand-transcribed,
never edited in this round).

- **31 schema files, 0 parse errors.**
- **FAQPage: 31/31 pages** — **296 FAQ entities total**, and every single
  question string appears in the visible page HTML (0 not-visible). This is
  the AEO core: every answer an engine could cite is on the visible page.
- **BreadcrumbList: 30/31** — missing only on the homepage, which is correct
  (root page, no breadcrumb trail). Contact has BreadcrumbList + ContactPage.
- **Service: 28/31** — absent only on About (AboutPage — correct), Contact
  (ContactPage — correct) and How It Works (a guide, WebPage — correct).
- **Homepage Organization node** (the GEO identity block): name "Fort Myers
  Water Damage Restoration Pros", url apex, **telephone +1-239-356-3708**,
  **address PostalAddress 3560 Work Dr, Fort Myers, FL 33916, US** (the real
  address, exact). Plus WebSite (publisher → #org) and a Service node with
  **areaServed = all 7 cities** (each with a real Wikipedia sameAs) and
  OpeningHoursSpecification.
- **areaServed coverage:** 25 pages list all 7 cities; the areas hub lists 10
  (7 cities + Lee County, Florida + Pine Island + Sanibel); each area page
  lists its own city (1); About/Contact/How-It-Works list none (correct).
- **Forbidden-content check: CLEAN.** No aggregateRating, no review, no
  sameAs to any social profile (Facebook/Instagram/Twitter/LinkedIn/YouTube)
  anywhere in the 31 schema files. Nothing fake to remove.
- **Gaps NOT filled (reported, not fixed):**
  1. **Homepage @type is `Organization`, not a `LocalBusiness` subtype**
     (e.g. HomeAndConstructionBusiness). Every fact an answer engine needs is
     already present (name, phone, full real address, areaServed, hours,
     serviceType) — the gap is classification precision only. NOT changed:
     the paste's JSON-LD is verbatim by standing rule; changing its @type
     would mean editing the owner's paste schema. Only the owner can
     authorize that.
  2. **Drying schema areaServed has 6 cities — Fort Myers Beach missing.**
     Paste-verbatim, his call (recorded before this round); kept verbatim,
     not "fixed".
- **Nothing was changed in any schema file.** No schema edits were needed:
  0 errors, FAQ coverage complete, identity block complete, no fake content.

## 13. robots.txt for AEO/GEO/AI SEO (owner order, this round) — ADDED

`public/robots.txt` (ships in `dist/`), generated by `qa/gen-sitemap-llms.py`:

- **13 AI crawlers explicitly Allowed by name:** GPTBot, OAI-SearchBot,
  ChatGPT-User, ClaudeBot, anthropic-ai, Claude-Web, PerplexityBot,
  Google-Extended, CCBot, cohere-ai, Meta-ExternalAgent, Applebot-Extended,
  DuckAssistBot — each with its own `User-agent: <bot>` + `Allow: /` block.
- `User-agent: *` + `Allow: /` (all crawlers allowed).
- **Zero `Disallow` lines** — no AI bot is blocked anywhere.
- `Sitemap: https://fortmyerswaterdamagerestoration.us/sitemap.xml`.
- **Verified via preview:** `/robots.txt` returns 200, 13/13 AI Allows
  present, Disallow count 0, Sitemap line present.

## 9. NOT touched (owner decisions)

- **m1** — cast-iron-pipe FAQ block (12 items) has no section H2. Paste had no
  FAQ H2; owner supplies wording if wanted.
- **m4** — trust strip half-empty on burst-pipe, mobile-home, vacant-home
  (2 items in a 4-col strip); 25 pages have no strip. Wording must come from
  the owner.
- **m5** — no sitemap.xml / robots.txt exists at all. Owner decides the shape
  (parent's recommendation: same section-split hierarchy as the PHP site,
  loc+lastmod only, legal excluded).

## Files changed

- `public/images/slab-leak-signs.jpg` (replaced, 1100x529)
- `public/images/lehigh-acres-well.jpg` (replaced, 1474x663)
- `src/pages/slab-leak.astro` (alt only)
- `src/pages/lehigh-acres.astro` (alt only)
- `src/styles/global.css` (`.map-link` colour + hover, `.menu-toggle` X,
  `.float-call--menu-open`)
- `src/layouts/Layout.astro` (script: floatCall hoist + menu-open toggle,
  aria-label reset on close paths)
- `qa/images/install-a2z-fix.py` (new, install script for the 2 images)
- `qa/a2z-fix-shots.py` (new, verification-shots script)
- `qa/a2z-fix-shots/` (new, 5 verification screenshots + results.json)
- `qa/gen-sitemap-llms.py` (new, generates sitemaps + robots.txt + llms.txt
  from page frontmatter)
- `qa/schema-audit-aeo.py` (new, AEO/GEO schema audit)
- `public/sitemap.xml`, `public/sitemap-pages.xml`,
  `public/sitemap-services.xml`, `public/sitemap-guides.xml`,
  `public/sitemap-areas.xml` (new, static sitemapindex + 4 children, 31 URLs)
- `public/robots.txt` (new, allow all + 13 AI-crawler Allows + Sitemap)
- `public/llms.txt` (new, 34 entries: 31 indexed + 3 legal)
- `qa/verify-terms.py`, `qa/verify-privacy-policy.py`,
  `qa/verify-disclaimer.py` (legal-exclusion gates strengthened to check all
  5 sitemap files; terms' stale "no sitemap exists" assertion superseded by
  the owner's m5 order)
- `qa/FINDINGS-a-to-z-fix.md` (this file)
- `qa/a2z-shots/` (refreshed by the pack re-shoot)
- `~/workspace/your_files/fort-myers-a-to-z-review-pack.pdf` (rebuilt,
  136 pages, 80.7 MB)

## Commits

- A-to-Z fix round commit on top of 02f951a — 20 files, 970+/15-, author
  Noorullahmian <noorullahchhachher3@gmail.com>. Local only; NOT pushed
  (a live push waits on the owner's word + token). Commit hash is in
  `git log` (the file cannot name its own commit's hash — any hash written
  here predates the amend that includes it).
