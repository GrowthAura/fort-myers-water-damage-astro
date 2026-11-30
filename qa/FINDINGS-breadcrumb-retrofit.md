# FINDINGS — Breadcrumb Retrofit + Sitewide Audit + Full Sweep

**Date:** 2026-11-30 ~05:00–05:10 PKT · **Site:** Fort Myers Astro rebuild (`~/workspace/fort-myers-astro`) · **LOCAL ONLY, UNCOMMITTED**
**Owner order:** 2026-11-30 ~04:48 PKT — "breadcrubm toota howa na ho ya yaad krh lena" + "baqki sara kuxh ok ho janam" (breadcrumb must not be broken anywhere; everything else must check out OK).
**Follow-up folded in (~04:53 PKT):** footer NAP consistency, footer proper, headings/line-breaks + schema top class.

**Verdict: PASS.** The 6 "Service Areas" crumbs are linked, the breadcrumb is unbroken on all 34 pages, the full sweep is 34/34, footer NAP is identical on all 34 pages, and schema parses with 0 errors. Two minor items are flagged for the owner's call (not defects): one visible-vs-schema name mismatch on /water-removal/, and a lone-word last line on the Estero H1.

**State measured:** build by this coordinator 2026-11-30 23:55 UTC (04:55 PKT), 34 pages. Mid-sweep the header coordinator landed (Services 10 + Resources dropdown) and rebuilt dist/; **everything below was RE-CONFIRMED against the current dist** (audit re-run + all 34 verifiers + 6 breadcrumb greps — all still green, footer hash unchanged). The header-10 change itself is that coordinator's work, not this sweep's.

---

## PART 1 — Retrofit: "Service Areas" crumb → link to /areas/ (6/6 DONE)

| Page | Visible breadcrumb now | Verifier | Word-diff |
|---|---|---|---|
| /cape-coral/ | Home › **Service Areas** (/areas/) › Water Damage Restoration in Cape Coral, FL | 74 PASS, exit 0 | 0 |
| /lehigh-acres/ | Home › **Service Areas** (/areas/, data-chrome anchor) › Water Damage Restoration in Lehigh Acres, FL | 76 PASS, exit 0 | 0 (SET) |
| /north-fort-myers/ | Home › **Service Areas** (/areas/) › Water Damage Restoration in North Fort Myers, FL | 78 PASS, exit 0 | 0 |
| /fort-myers-beach/ | Home › **Service Areas** (/areas/) › Water Damage Restoration on Fort Myers Beach, FL | 76 PASS, exit 0 | 0 (SET) |
| /estero/ | Home › **Service Areas** (/areas/) › Water Damage Restoration in Estero, FL | 80 PASS, exit 0 | 0 (SET) |
| /bonita-springs/ | Home › **Service Areas** (/areas/) › Water Damage Restoration in Bonita Springs, FL | 78 PASS, exit 0 | 0 (SET) |

**What changed per page (12 files, surgical only):**
- Page file: the middle crumb `<span>Service Areas</span>` → `<a href="/areas/">Service Areas</a>` (Lehigh Acres keeps its `data-chrome="true"` attribute on the anchor so its documented word-diff exclusion keeps working). The stale "NOT built yet / stays PLAIN TEXT" source comments were rewritten to record the retrofit. The current-page crumb stays plain (a page never links to itself).
- Verifier: the crumb assertion flipped plain → IS-a-link (`href="/areas/"` in the crumb); the zero-internal-body-links gate flipped from `['/']` to `['/', '/areas/']`. Each page's existing documented word-diff handling was kept as-is (Lehigh Acres data-chrome span; North Fort Myers + Fort Myers Beach breadcrumb paragraph excluded from word-diff input only).
- No paste words changed. No other line touched: a hunk-by-hunk diff check proved the only NEW hunks are these retrofit hunks — the image integrator's image hunks (alt text + real pixel dimensions) are byte-identical and untouched.

**Persistence confirmed:** edits re-read in `src/` after the build (all 6 present in built `dist/` HTML) and again after the header coordinator's rebuild (all 6 still present, exactly 1 `href="/areas/"` each — parent's grep agrees).

---

## PART 2 — Sitewide breadcrumb audit (all 34 pages)

Method: `qa/audit-breadcrumb-sweep.py` reads built `dist/` only. Visible crumbs parsed from `<p class="breadcrumb">` (separator `›` spans skipped); compared against each page's schema `BreadcrumbList` (names, order, hrefs — non-last crumbs must link to their schema item; the last crumb is the current page and stays plain by design even though the schema lists its canonical URL). Every breadcrumb href checked against `dist/<slug>/` + preview :8901 (200).

| Page | Crumbs | Visible == schema? | Every href resolves? | Notes |
|---|---|---|---|---|
| (homepage) | 0 | n/a | n/a | No breadcrumb on the homepage, as designed |
| /water-removal/ | 2 | **NO — names** | yes | **Only mismatch on the site:** visible current "Emergency Water Removal" vs schema "Emergency Water Removal in Fort Myers, FL". Links/order/count correct. See §2.1 |
| /drying/ | 2 | yes | yes | |
| /sewage-cleanup/ | 2 | yes | yes | |
| /ac-leak/ | 2 | yes | yes | |
| /ceiling-leak/ | 2 | yes | yes | |
| /condo-leak/ | 2 | yes | yes | |
| /cast-iron-pipe/ | 2 | yes | yes | |
| /vacant-home/ | 2 | yes | yes | |
| /burst-pipe/ | 2 | yes | yes | |
| /mobile-home/ | 2 | yes | yes | |
| /slab-leak/ | 2 | yes | yes | |
| /flood-cleanup/ | 2 | yes | yes | |
| /water-heater-leak/ | 2 | yes | yes | |
| /appliance-leak/ | 2 | yes | yes | |
| /floors/ | 2 | yes | yes | |
| /cabinets/ | 2 | yes | yes | |
| /commercial/ | 2 | yes | yes | |
| /cape-coral/ | 3 | yes | yes | Service Areas linked by this retrofit |
| /lehigh-acres/ | 3 | yes | yes | Service Areas linked by this retrofit |
| /north-fort-myers/ | 3 | yes | yes | Service Areas linked by this retrofit |
| /fort-myers-beach/ | 3 | yes | yes | Service Areas linked by this retrofit |
| /estero/ | 3 | yes | yes | Service Areas linked by this retrofit |
| /bonita-springs/ | 3 | yes | yes | Service Areas linked by this retrofit |
| /areas/ | 2 | yes | yes | Hub: Home › Water Damage Help Across Lee County, FL |
| /first-hour-checklist/ | 2 | yes | yes | |
| /cost/ | 2 | yes | yes | |
| /insurance/ | 2 | yes | yes | |
| /how-it-works/ | 2 | yes | yes | |
| /about/ | 2 | yes | yes | |
| /contact/ | 2 | yes | yes | |
| /privacy-policy/ | 2 | visible only | yes | No schema by design; Home link + current plain |
| /terms/ | 2 | visible only | yes | No schema by design; Home link + current plain |
| /disclaimer/ | 2 | visible only | yes | No schema by design; Home link + current plain |

**Plain-crumb rule:** a plain-text crumb is allowed ONLY for the current page (last item). **0 plain non-last crumbs on all 34 pages. 0 unresolving breadcrumb hrefs.**

### 2.1 The one inconsistency — /water-removal/ name (owner's call, NOT fixed here)
- Visible current crumb: "Emergency Water Removal". Schema BreadcrumbList item 2 name: "Emergency Water Removal in Fort Myers, FL".
- Every other page matches its schema name exactly (drying's schema itself uses the short form "Water Mitigation and Structural Drying", so it matches).
- This is NOT a broken breadcrumb: count, order, links and target are all correct; it is a shorter display label. The page's own verifier gates the short visible crumb as built.
- Fix option if the owner wants it aligned: change the visible crumb to "Emergency Water Removal in Fort Myers, FL" — every word is a paste word (it is the H1 verbatim), so word-diff stays 0. Left as-is pending his word.

---

## PART 3 — Full sweep ("baaki sara kuch ok") — 34/34

- **Verifiers: 34/34 exit 0** (`FAILURES: none`), re-run on the current dist after the header rebuild. Includes each page's word-diff 0, H1=1, FAQ visible==schema, JSON-LD verbatim vs paste, overflow 0, contrast ≥4.5:1.
- **Preview :8901: 34/34 HTTP 200 with correct titles** (home "Water Damage Restoration & Repair in Fort Myers, FL | 24/7" through disclaimer "Disclaimer | Fort Myers Water Damage Restoration Pros").
- **No `<h2>Call-to-Action</h2>` anywhere in dist** (0 on all 34 pages).
- **Legal pages:** privacy-policy, terms, disclaimer each carry `noindex, follow` exactly once + **0 JSON-LD blocks**; no other page carries noindex.
- **FAQs open:** 0 `<details>` elements on all 34 pages.
- **H1:** exactly 1 on all 34 pages. **Document overflow:** scrollWidth == viewport on all 34 pages at 1440/390/320.
- **Contact map (other coordinator's work, confirmed present in this build):** `maps?q=3560+Work+Dr,+Fort+Myers,+FL+33916&output=embed` found in `dist/contact/index.html` (1×) and `dist/index.html` (1×).

---

## Follow-up 1 — Footer NAP consistency (all 34 dist pages) — PASS

Single-sourced in `src/layouts/Layout.astro` (PHONE_DISPLAY `239-356-3708`, ADDRESS `3560 Work Dr, Fort Myers, FL 33916, USA`, brand `Fort Myers Water Damage Restoration Pros`).

| Check | Result |
|---|---|
| Address appears exactly once per page (footer) | **34/34 — count 1** |
| Footer brand H3 == brand | 34/34 |
| Footer address `<p class="footer-address">` == ADDRESS | 34/34 |
| Footer phone text + `tel:+12393563708` | 34/34 (2 footer-phone links per footer) |
| Every `tel:` href on every page | **only `tel:+12393563708`** — no other tel: anywhere |
| Footer block hash (whitespace-normalised) | **1 distinct hash (`a042b4382eee`) across all 34 pages** — footer byte-identical everywhere, unchanged by the header rebuild |

---

## Follow-up 2 — Footer proper — PASS

- **Structure (all 34 pages):** 4 columns — brand (name + tagline + phone + address) / Services (17) / Company (7) + Areas We Serve (7) / Emergency Line (phone + Call button) — plus bottom line "© 2026 Fort Myers Water Damage Restoration Pros · Serving Fort Myers & Lee County, FL".
- **Footer links: 34 per page** (17 Services + 7 Company + 7 Areas + 3 tel:), **all resolve**: every internal href exists in dist/ (`/#faq` → homepage anchor); every tel: == `tel:+12393563708`. **0 broken footer hrefs.**
- **Layout viewed** (element screenshots, home / cape-coral / contact / privacy-policy at 1440/390/320 — `qa/shots/breadcrumb-retrofit/*-footer-el.png`): 4 columns @1440, clean single-column stack @390/320, no overlap, no horizontal overflow, bottom line present. Footer scrollWidth ≤ viewport on all 34 pages at all 3 widths.
- **Screenshot-artifact note:** the element screenshots show the sticky header bar (and sometimes the floating call pill) painted across the middle of the stitched footer image — that is Playwright stitching a `position:fixed` header over a tall element capture, NOT a page defect. In a real browser the header stays at the viewport top and the footer scrolls beneath it. (The probe's first footer attempt used smooth-scroll `scrollIntoView` + 300 ms and caught mid-scroll blanks; re-shot with `element.screenshot()`.)
- Header menu still shows 17 services in the FOOTER (correct — footer untouched by the header-10 change, per the owner's order).

---

## Follow-up 3 — Headings / line breaks + schema top class

### Headings — measured + viewed (probe: `qa/probe-breadcrumb-sweep.py`, `qa/shots/breadcrumb-retrofit/probe.json`)
Method: every `main h1/h2` on all 34 pages at 1440/390/320, words grouped by rendered line; a heading is flagged when its last line is a single word (orphan) or <20% of its widest line. **60 mechanical flags: 2 @1440, 13 @390, 45 @320.** Every flagged @1440/@390 H1 was viewed as a clip; the 12 breadcrumb tops were viewed in full.

**Viewed verdict — no heading breaks badly. No mid-word break, no clipping, no overlap anywhere.** What the flags actually are:
- **One real desktop widow: /estero/ H1** — "…Homes and Gated / **Communities**" — the last line is the single word "Communities" at 1440, 390 and 320. Visible on desktop; mild, not broken. Owner's call whether to re-balance (e.g. a narrower hero column or a non-breaking phrase) — no word change is possible without touching paste words, so any fix is a layout call, not a copy fix.
- **Mild @390 H1 widows:** /commercial/ ("…Protect the / **Business**"), /north-fort-myers/ ("…Homes and River / **Flooding**"). Long H1s at 390px; normal wrapping, last word alone.
- **Artifact, NOT a defect: /first-hour-checklist/ H1 @1440** — the probe flagged it because "First-Hour" is one token, but the hyphen breaks across lines so the rendered last line reads "**Hour Checklist**" (two words, balanced). Viewed and cleared.
- **@320 (45 flags):** same widow pattern at narrow width — long headings wrap to 7–9 lines and often end on one word (e.g. /areas/ "…Find Your / **Area**", /commercial/ "…Protect the / **Business**"). Viewed clips confirm no clipping or mid-word breaks; the fixed float-call pill overlaps body text at the viewport bottom as designed on every page.
- **@390 H2 widows (9, all mild):** "…buildings" and "…homeowners" (sewage-cleanup), "…homeowners" (ac-leak), "…Community" (mobile-home), "…Insurance" (flood-cleanup), "…Neighborhoods" (north-fort-myers), "…Companies" (cost), "…automatically" and "…information" (privacy-policy). Normal wrapping for long H2s; none looks wrong.
- **Breadcrumb widows (minor cosmetic note):** /lehigh-acres/ and /bonita-springs/ @1440 leave a lone "**FL**" on the breadcrumb's second line ("…in Lehigh Acres, / FL"). All other breadcrumb wraps break between crumbs. Not broken — a `white-space:nowrap` on the current crumb would fix it, but that is a chrome change for the owner's call, not this retrofit.
- Breadcrumb line counts (retrofit pages): 1–2 lines @1440, 2 lines @390, 2–4 lines @320 — wraps always between words.

### Schema top class — PASS
- **JSON-LD parses with 0 errors on all 34 pages** (31 pages × 1 block; 3 legal pages × 0 blocks).
- **FAQ visible == schema on all 31 schema pages** (gated by each page's verifier, 34/34 exit 0): home 8, water-removal 11, drying 10, sewage-cleanup 14, ac-leak 13, ceiling-leak 12, condo-leak 12, cast-iron-pipe 12, vacant-home 9, burst-pipe 10, mobile-home 10, slab-leak 10, flood-cleanup 10, water-heater-leak 10, appliance-leak 10, floors 10, cabinets 10, commercial 10, 6 area pages 8 each, areas 8, first-hour-checklist 10, cost 10, insurance 10, how-it-works 8, about 6, contact 5.
- **Schema == paste @graph** (programmatic extraction, verbatim) gated by every verifier; no page's schema differs from its paste. Homepage #org carries the PostalAddress (owner's order); inner pages reference #org with no address node.

---

## Screenshots viewed (own eyes)
- **Breadcrumb tops, 6 retrofit pages × 1440 + 390** (`qa/shots/breadcrumb-retrofit/{slug}-{1440,390}-top.png`): all show Home › **Service Areas** (link) › current page, wrapping between words only, H1 + lede + hero image clean. The integrator's hero frames are visible in all 6.
- **Heading flag clips:** estero + first-hour-checklist @1440, commercial + north-fort-myers @390, commercial + areas @320.
- **Footer element shots:** home / cape-coral / contact / privacy-policy @1440/390/320.
- Full probe output: `qa/shots/breadcrumb-retrofit/probe.json` (60 flags with line maps).

## Helpers (uncommitted, in qa/)
- `qa/audit-breadcrumb-sweep.py` + `qa/audit-breadcrumb-sweep.json` — breadcrumb audit + NAP + footer links + sweep gates.
- `qa/probe-breadcrumb-sweep.py` — Playwright heading-break probe + breadcrumb/footer screenshots.
- `qa/reshoot-footer.py` — footer element re-shoot (after the smooth-scroll blank catch).

## Open items for the owner's call (not defects, not blockers)
1. /water-removal/ visible crumb short label vs schema full name (§2.1) — align or leave.
2. /estero/ H1 widow "Communities" on its own last line @1440 — layout call.
3. Breadcrumb widow "FL" alone on line 2 @1440 on /lehigh-acres/ + /bonita-springs/ — chrome call.
4. The header-10 + Resources restructure is the other coordinator's work; this sweep re-confirmed green against its rebuild, but the parent's full re-run still waits for it to land (per plan).

## Files changed by this task (ALL UNCOMMITTED — parent commits after the integrator + header land)
- 6 page files: `src/pages/{cape-coral,lehigh-acres,north-fort-myers,fort-myers-beach,estero,bonita-springs}.astro`
- 6 verifiers: `qa/verify-{cape-coral,lehigh-acres,north-fort-myers,fort-myers-beach,estero,bonita-springs}.py`
- This findings file: `qa/FINDINGS-breadcrumb-retrofit.md` (+ helper scripts + `qa/shots/breadcrumb-retrofit/`, uncommitted)
- NOT touched: `qa/PROGRESS.md`, `src/pages/index.astro`, `src/layouts/Layout.astro`, any other coordinator's files. Nothing committed.
