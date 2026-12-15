# FINDINGS — Fort Myers consolidation + new homepage + schema upgrade (2026-12-15, LOCAL ONLY)

Owner decisions implemented locally. **NOT pushed** — push waits on owner's word + valid transient token.
Base live build: `af6ac2f` (34 pages). Result: **28 pages** (1 home + 12 services + about + contact +
7 areas + 3 guides + 3 legal). Sitemap indexed **31 → 25**. llms.txt **34 → 28** entries.

## 1. Consolidation (owner decision 2026-12-15)

Kept services (12): water-removal, drying, sewage-cleanup, flood-cleanup, ac-leak, ceiling-leak,
slab-leak, condo-leak, mobile-home, commercial, vacant-home, burst-pipe (slug unchanged, merge target).
Guides/company kept: insurance, first-hour-checklist, cost, about, contact.
Areas (hub + 6) and legal (3) untouched except necessary link retargeting + illustration-alt honesty (§5).

### Redirects (301, single hop, slash AND no-slash, query preserved)
- `/appliance-leak/` → `/burst-pipe/`
- `/water-heater-leak/` → `/burst-pipe/`
- `/cast-iron-pipe/` → `/sewage-cleanup/`
- `/floors/` → `/drying/`
- `/cabinets/` → `/drying/`
- `/how-it-works/` → `/about/`

Mechanism: `MERGED_PAGES` map in `functions/_middleware.js`, checked BEFORE host canonicalization and
sent straight to the canonical apex target, so pages.dev/www hits on old URLs are one hop; existing
non-apex→apex canonicalization preserved; kept/unknown apex paths pass through (soft-404 unchanged).
**Push step must copy `functions/_middleware.js` to the cloudflare-pages branch root** (Astro build does
not copy `functions/`) and verify md5 + live redirects. Removed page/schema/verifier sources deleted via
`git rm` (recoverable in history); paste files, QA records and ALL image files kept.

### Burst-pipe retitle (owner-authorized)
- Title: `Burst Pipe, Supply Line & Water Heater Leaks in Fort Myers | 24/7` (65 chars)
- H1: `Burst Pipe, Supply Line, Washer Hose & Water Heater Cleanup in Fort Myers, FL`
- Meta (161 chars): `Burst pipe, washer hose or water heater leaking in Fort Myers? Call 239-356-3708, 24/7. Extraction, moisture mapping and drying after the plumber stops the leak.`
- Breadcrumb: `Burst Pipe, Supply Line & Water Heater Leaks in Fort Myers, FL`
- Schema WebPage name = title, BreadcrumbList item = breadcrumb, Service name = H1.
- Header/footer label: `Burst pipe & water heater leaks`. Hero intro untouched (already pressurized-line
  wording, no contradiction). Body anchors still reading fine were left alone.

### Merge content (owner's own wording only, nothing invented)
- **/burst-pipe/**: new H2 `Washer Hoses, Appliance Lines and Water Heaters` after "How Burst Pipe
  Damage Is Cleaned Up and Dried", 3 verbatim paragraphs: appliance page's "Washing machine hoses are
  the one worth singling out…", water-heater page's lede "A puddle around the tank…", and its
  "Power first, water second…" lines. Section background alternation preserved. Dangling
  "See appliance leak water damage." / "See water heater leak cleanup." clauses removed;
  "water damaged kitchen cabinets" → /drying/, "cast iron pipe water damage" → /sewage-cleanup/.
- **/sewage-cleanup/**: H3 `Cast Iron Drain Lines in Older Homes` inside "Why sewage backs up…",
  cast-iron page's "Cast iron drain pipe, common in Florida homes built before about 1975…" +
  its lede "Slow drains in more than one bathroom…", verbatim. Self-anchor dropped.
- **/drying/**: verified it already covers floors + cabinets (lede, structural-drying section,
  "Drywall, block walls and slabs", FAQ) — no section added; its /floors/ + /cabinets/ links dropped
  to plain text (would be body self-links).
- **/about/**: pointer sentence replaced with "The full order of work, step by step:" + the complete
  9-step table verbatim from /how-it-works/. "What we do" cards: water-heaters/appliances now plain
  text in the burst-pipe card, "floors and cabinets" one anchor to /drying/ (card links 14 → 11).
- No FAQs added anywhere; FAQ visible = schema unchanged on merged targets.

### Menus
- Header Services stays exactly 10: /water-heater-leak/ + /appliance-leak/ slots replaced by
  **/condo-leak/ "Condo water damage"** and **/mobile-home/ "Mobile home water damage"**
  (distinct kept property-type services; slab-leak already in header). Outside header now:
  vacant-home + commercial (footer/body/sitemap still carry them).
- Footer Services 17 → 12 kept; Company 7 → 6 (How It Works out); Areas 7 unchanged.
- Resources 4 → 3 (Cost Guide, Insurance Claims, First-Hour Checklist; About not duplicated).
- Mobile menu mirrors header (Services 10, Areas, Resources 3, Company About/Contact/FAQ).
- Internal links: every link to a removed URL retargeted to its merge target or dropped to plain
  text where it would self-link. Area-page plain service-name lists left verbatim (descriptions,
  not links). Audit: 0 links to removed URLs.

### Sitemap / llms / robots
Children: pages 3, services 12, guides 3, areas 7 = **25 locs**, loc+lastmod only.
lastmod 2026-12-15 for content-changed pages (home, burst-pipe, sewage-cleanup, drying, about);
others stay 2026-11-30. llms.txt 28 entries (25 indexed + 3 legal), new homepage + burst-pipe
title/description. robots.txt unchanged (no removed URLs).

## 2. New homepage (owner paste 2026-12-15, verbatim)
`paste-homepage-2026-12-15.md` rendered exactly: title (unchanged), new meta, H1, lede + call button
after intro, 4-item trust strip, all H2/H3 sections in order, 6 FAQs open, closing CTA + button.
Links = exactly the paste's 21 bracket annotations, nothing inferred, no self-links.
**Cards call:** no separate service cards — the paste's diagnostic routing lists ("Find where your
water came from": Leaks / Your property) render as the two group cards, so nothing duplicates and
no written services list sits above cards. Map embed kept as chrome beside the areas list
(standing homepage+contact rule). Word-diff vs paste: **1487 = 1487 exact**.
Images: real photos only (hero, drying, leak-damage, flood-storm). The old crew-work flat-3D
illustration slot was removed in the redesign (its only real candidate shows a gloved hand —
no-people rule). Geo-tagged homepage images now hero/leak-damage/flood-storm (drying.jpg carries
no GPS; crew-work file stays in repo unreferenced) — owner call if the 5-geo budget must be restored.

## 3. Schema killer level (owner-authorized; schema is ours; invent nothing)
Script: `qa/upgrade-schema-2026-12-15.py` (idempotent). No ratings, reviews, prices, licenses,
certs, or new sameAs anywhere.
- Homepage @graph: entity `@type: ["Organization","HomeAndConstructionBusiness"]`, real name,
  phone, address 3560 Work Dr, Fort Myers, FL 33916, US; logo (favicon.svg), image (hero.jpg);
  areaServed Lee County + Fort Myers + 6 areas; openingHoursSpecification Mo–Su 00:00–23:59;
  contactPoint (customer service, US, en, 24/7 hoursAvailable); hasOfferCatalog with the
  **12 kept services + URLs** (on both the entity and the Service node). WebPage: new meta
  description, primaryImageOfPage, dateModified 2026-12-15. Service areaServed prepends Lee County
  (existing city sameAs kept). **FAQPage = new paste's 6 Q&A word-for-word.**
- Every schema page: WebPage/AboutPage/ContactPage inLanguage + isPartOf + about #org
  (dateModified 2026-12-15 on the 5 changed pages); Service provider #org, hoursAvailable 24/7,
  areaServed (Lee County + 7 cities) where missing, availableChannel phone ContactPoint;
  FAQPage isPartOf its WebPage. Breadcrumbs unchanged and consistent.
- Paste schema nodes preserved verbatim as a subset — verifier gates converted from
  "schema == paste" to "paste nodes preserved + documented upgrade additions".
- 0 parse errors (25 files), 0 removed-URL references, FAQ visible = schema on all pages
  (schema-audit faq_not_visible=0 ×25; per-page verifier FAQ gates pass).

## 4. AI-smell audit (owner: no AI vibes anywhere, even images)
- Copy: merge sections are the owner's own verbatim wording; homepage is the owner's paste;
  no AI-template copy added by us. Design: no new generic tells introduced; existing Everett
  language kept. Alts describe real pixels.
- **Images: 85 used images viewed. 52 real photos. 33 flat-3D illustrations remain on kept pages**
  (prior illustrations→real round replaced 7 and kept the rest honestly after hunts failed —
  meter-alone frames always show a hand, place-specific flood scenes have no genuine photo).
  Homepage is now illustration-free. The 33: about-guides, about-work, areas-areas, areas-permits,
  bonita-springs-hero/-river/-services, burst-pipe-hero/-drying, ceiling-leak-sagging,
  commercial-arrival, contact-hero, cost-questions, disclaimer-safety, drying-moisture,
  estero-pays/-season, flood-cleanup-hero/-drying, fort-myers-beach-enclosures,
  insurance-hero/-adjuster, lehigh-acres-hero/-well, north-fort-myers-hero/-river,
  privacy-policy-choices, sewage-cleanup-safety, slab-leak-signs, terms-use, vacant-home-rooms,
  water-removal-equipment/-surge.
  **Honest flag:** replacing these needs a dedicated hunt round (YouTube job frames / genuine
  licensed photos, no people incl. hands, never a wrong-place photo, never an empty slot).
  Not forced in this round. 18 alts that didn't disclose "Illustration of…" were fixed to say so.
- No people in any used image (incl. hands) — verified on the contact sheets.

## 5. Verification numbers
- Build exit 0, **28 pages** in dist; removed page dirs absent.
- Per-page + header verifiers: **29 PASS, 0 FAIL** (word-diff 0 except documented allowances:
  burst retitle + merge section, sewage cast-iron section, about 9-step table, homepage new paste).
- Link audit: 0 links to removed URLs, 0 broken internal, 0 body self-links, 0 orphans,
  H1=1 on all 28, canonicals all match, schema 0 parse errors, 0 removed URLs in schema/llms/robots.
- Middleware unit check: **17/17** (12 removed variants → correct 301 target; pages.dev old URL
  one hop with query; pages.dev/contact → apex; apex home/burst/unknown pass through).
- Overflow sweep 1440/390/320 × 28 = 84 checks, 30 failures, **all** pre-existing swipeable
  tables with scrollWidth == viewport (was 40/102 pre-consolidation); no new overflow.
- Screenshots viewed (`qa/consolidation-shots/`): burst-pipe desktop + mobile (new H1 wraps clean,
  52px equal to homepage H1), header Services dropdown (10, burst label fits, condo/mobile in),
  mobile menu open (Services 10, Resources 3), footer (Services 12, Company 6, Areas 7, NAP once),
  homepage desktop + mobile (lede + button visible first paint, trust strip clean).
  Mobile menu button bounding box x=330, right=378 of 390 viewport — fully on-screen.

## 6. Push checklist (when owner says push + gives token)
1. Verify token account has admin/push on GrowthAura/fort-myers-water-damage-astro (not just visibility).
2. `git config --list | grep credential` — stale credential.helper beats askpass; unset if present.
3. Prompt-aware temp GIT_ASKPASS only (never http.extraHeader Bearer in this VM); delete after.
4. Push exact consolidation commit: local master → remote main.
5. Build cloudflare-pages from a temp worktree at that exact commit: rsync dist/ `--delete
   --exclude=.git --exclude=.github` (review dry run), **copy `functions/_middleware.js` to the
   deploy-branch root**, verify md5 identical to main's.
6. Wait for GitHub Actions success + Cloudflare production deployment; never promise live before green.
7. Live-verify content-based (curl, never urllib): 28/28 canonical-match; 12 removed variants →
   correct 301 single hop; pages.dev/contact/?x=1 → apex with path+query; pages.dev old URL →
   apex merge target one hop; http→https; www still no route (apex-only rule); sitemap children
   3+12+3+7=25; llms 28; robots unchanged; burst new title/H1 live; homepage new lede/FAQ live;
   header/footer/resources counts live; IndexNow key file exact 32 bytes.
8. Submit 25 sitemap URLs to IndexNow after key verification — report queued only, never indexed.
9. Delete token/askpass, verify absent.
10. Owner GSC step: resubmit/check sitemap children, Request Indexing home + burst-pipe +
    sewage/drying/about; indexing is Google's decision, never promise it.
11. Owner decision pending: dedicated illustration-replacement round (33 slots, §4) before/after push;
    geo-tag budget restore call (§2); soft-404 404.html still open.
