# FINDINGS — A-to-Z Technical QA (Fort Myers Astro rebuild)

- **Repo:** `~/workspace/fort-myers-astro`
- **HEAD:** `9780c0a` — "People-fix wave 2A: 4 re-crops (ac-leak, cape-coral, floors, how-it-works), alt applied, verifiers PASS + wave-2 findings (local only)"
- **Date/time of this check:** 2026-11-30 ~13:49–14:05 PKT
- **Role:** technical QA checker, READ-ONLY. No page, image, CSS, or Layout file was edited. Nothing committed. No message sent to the user.
- **Build state:** fresh build already done before this check (34 pages, exit 0). `dist/` contains 34 HTML files. Preview server on `http://127.0.0.1:8901` was already running; home page verified `200` before any measurement was trusted. The server was **not** started by this check, so it was left running (not stopped — it predates this task).

## Method

1. **Verifiers:** all 35 scripts in `qa/verify-*.py` run fresh from the repo root as `python3 qa/verify-<slug>.py`. Logs kept at `/tmp/a2z-tech/verify-*.log`; exit codes in `/tmp/a2z-tech/exitcodes.txt`.
2. **Overflow sweep:** `qa/overflow-sweep.py` against `:8901` (34 pages × 3 viewports = 102 checks). Note: system `python3` had no `playwright` module in its path (it lives in `~/.local/lib/python3.12/site-packages`, not on `sys.path`), and Playwright's expected headless-shell build 1243 was not downloaded (only chromium-1255 / headless-shell-1248 exist in `~/.cache/ms-playwright/`). The sweep was run from an **unmodified copy in /tmp** (`/tmp/a2z-tech/overflow-sweep-run.py`) with `PYTHONPATH` pointed at the user site-packages and `launch()` pointed at the already-installed bundled Chromium 1255 (`~/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome`) — still Playwright's bundled Chromium, never `/opt/meta-chromium/chrome`. The repo's script was not touched. `TMPDIR` was pointed at `qa/tmp-chrome/` per the standing `/tmp`-full workaround. Full output: `/tmp/a2z-tech/overflow.log`.
3. **Independent spot-checks (task 3):** a from-scratch Python parser over all 34 `dist/` HTML files (`/tmp/a2z-tech/spotcheck.py`, `spotcheck2.py`, `spotcheck3.py`) — H1 counts, JSON-LD parse, FAQ visible-vs-schema, internal-href resolution (whole-HTML and `<main>`-scoped), canonicals, legal-page robots, sitemap/robots existence (checked `dist/`, `public/`, `astro.config.mjs`, and `src/`).
4. **Profile comparison:** the known pre-existing overflow profile (40 table-only failures, all `scrollW == viewport`) is recorded in `qa/FINDINGS-links-merge.md` and its raw output survives at `/tmp/sweep-merged.txt` (40 FAIL lines). The new sweep was diffed against it line by line.

## 1. Verifiers — 35/35 exit 0, FAILURES: none

| # | Verifier | Exit | FAILURES | Word-diff (SET ins / SET rem / MULTISET rem) |
|---|----------|------|----------|----------------------------------------------|
| 1 | verify-about.py | 0 | none | 0 / 0 / 0 |
| 2 | verify-ac-leak.py | 0 | none | 0 / 0 / 0 |
| 3 | verify-appliance-leak.py | 0 | none | 0 / 0 / 0 |
| 4 | verify-areas.py | 0 | none | 0 / 0 / 0 |
| 5 | verify-bonita-springs.py | 0 | none | 0 / 0 / 0 |
| 6 | verify-burst-pipe.py | 0 | none | 0 / 0 / 0 |
| 7 | verify-cabinets.py | 0 | none | 0 / 0 / 0 |
| 8 | verify-cape-coral.py | 0 | none | 0 / 0 / 0 |
| 9 | verify-cast-iron-pipe.py | 0 | none | 0 / 0 / 0 |
| 10 | verify-ceiling-leak.py | 0 | none | 0 / 0 / 0 |
| 11 | verify-commercial.py | 0 | none | 0 / 0 / 0 |
| 12 | verify-condo-leak.py | 0 | none | 0 / 0 / 0 |
| 13 | verify-contact.py | 0 | none | 0 / 0 / 0 |
| 14 | verify-cost.py | 0 | none | 0 / 0 / 0 |
| 15 | verify-disclaimer.py | 0 | none | 0 / 0 / 0 |
| 16 | verify-drying.py | 0 | none | 0 / 0 / 0 |
| 17 | verify-estero.py | 0 | none | 0 / 0 / 0 |
| 18 | verify-first-hour-checklist.py | 0 | none | 0 / 0 / 0 |
| 19 | verify-flood-cleanup.py | 0 | none | 0 / 0 / 0 |
| 20 | verify-floors.py | 0 | none | 0 / 0 / 0 |
| 21 | verify-fort-myers-beach.py | 0 | none | 0 / 0 / 0 |
| 22 | verify-header.py | 0 | none | n/a — header/footer chrome only (92 PASS lines) |
| 23 | verify-homepage.py | 0 | none | 0 / 0 / 0 |
| 24 | verify-how-it-works.py | 0 | none | 0 / 0 / 0 |
| 25 | verify-insurance.py | 0 | none | 0 / 0 / 0 |
| 26 | verify-lehigh-acres.py | 0 | none | 0 / 0 / 0 |
| 27 | verify-mobile-home.py | 0 | none | 0 / 0 / 0 |
| 28 | verify-north-fort-myers.py | 0 | none | 0 / 0 / 0 |
| 29 | verify-privacy-policy.py | 0 | none | 0 / 0 / 0 |
| 30 | verify-sewage-cleanup.py | 0 | none | 0 / 0 / 0 |
| 31 | verify-slab-leak.py | 0 | none | 0 / 0 / 0 |
| 32 | verify-terms.py | 0 | none | 0 / 0 / 0 |
| 33 | verify-vacant-home.py | 0 | none | 0 / 0 / 0 |
| 34 | verify-water-heater-leak.py | 0 | none | 0 / 0 / 0 |
| 35 | verify-water-removal.py | 0 | none | 0 / 0 / 0 |

- **Tally: 35/35 exit 0, 35/35 "FAILURES: none", 0 `[FAIL]` lines in any log.**
- Word-diff detail (all 34 page verifiers): SET inserted = 0, SET removed = 0, MULTISET removed = 0 on every page. MULTISET inserted is repeats-only on every page (chrome words: `home`, page title words, `call`, `239-356-3708`, `answered`, `24/7`, plus paste words repeated in FAQ answers / drying-log lines — same pattern the verifiers accept).
- `verify-header.py` has no word-diff (header/footer only): 92 PASS lines, `FAILURES: none` — footer Company 7 / Areas 7 links, dropped-page links still present in footer, footer address exactly once, footer phone present, homepage H3 total 22, privacy-policy H3 total 8 chrome-only.

## 2. Overflow sweep — 102 checks, 39 failures, profile MATCHES (one improvement)

- **Result: `SWEEP: 102 checks, 39 failures`** (full output `/tmp/a2z-tech/overflow.log`).
- **Every one of the 39 failures is TABLE/THEAD/TR/TBODY only** — zero non-table wide elements (verified by grepping the log for any wide element that is not TABLE/THEAD/TR/TBODY: none).
- **Every failure has `scrollW == vw`** (390 == 390, 320 == 320) — zero page-level horizontal overflow. The tables overflow only inside their wrappers, by design.
- **Wrapper check (independent):** every `<table>` in `dist/` sits inside a `<div class="table-wrap">`, and the bundled CSS carries `.table-wrap{overflow-x:auto;...}` — i.e. the wide tables are swipeable, not clipped page overflow. (Per the standing scrollWidth lesson, `scrollW == viewport` alone would not prove no clipping; here the mechanism is verified directly: the wide element is the table itself inside an `overflow-x:auto` wrapper.)
- **Per-failure list (page @ viewport: widest table):**

| Page | @390 | @320 |
|---|---|---|
| / | TABLE 472 | TABLE 472 |
| /water-removal/ | TABLE 524 | TABLE 359 |
| /drying/ | TABLE 398 | TABLE 398 |
| /sewage-cleanup/ | — | TABLE 368 |
| /ac-leak/ | — | TABLE 383 |
| /ceiling-leak/ | TABLE 508 | TABLE 508 |
| /condo-leak/ | — | TABLE 364 + TABLE 376 (2 tables) |
| /cast-iron-pipe/ | TABLE 396 | TABLE 396 |
| /vacant-home/ | — | TABLE 383 |
| /burst-pipe/ | TABLE 471 | TABLE 471 |
| /mobile-home/ | TABLE 484 | TABLE 484 |
| /slab-leak/ | TABLE 455 | TABLE 455 |
| /flood-cleanup/ | TABLE 403 | TABLE 403 |
| /water-heater-leak/ | TABLE 393 | TABLE 347 |
| /appliance-leak/ | — | TABLE 361 |
| /floors/ | TABLE 398 | TABLE 398 |
| /cabinets/ | — | TABLE 387 |
| /commercial/ | — | TABLE 372 |
| /areas/ | — | TABLE 360 |
| /cape-coral/ | — | TABLE 386 |
| /lehigh-acres/ | — | TABLE 340 |
| /north-fort-myers/ | — (see delta) | TABLE 389 |
| /estero/ | — | TABLE 383 |
| /first-hour-checklist/ | — | TABLE 323 |
| /cost/ | — | TABLE 373 + TABLE 355 (2 tables) |
| /insurance/ | TABLE 413 | TABLE 413 |
| /how-it-works/ | — | TABLE 374 |

  No failures at 1440 on any page. No failures at all on: /about/, /contact/, /fort-myers-beach/, /bonita-springs/, /privacy-policy/, /terms/, /disclaimer/.
- **Delta vs the known profile (40 → 39):** diffed against `/tmp/sweep-merged.txt` (the 40-failure run recorded in `qa/FINDINGS-links-merge.md`). The single difference is **`/north-fort-myers/@390` now PASSES** — its table measured `w=391` (1 px over the 390 viewport) in the old run and now fits within 390. That is a 1 px borderline table resolving, not a regression. **No new failures, no failure outside the known profile.** The profile holds.

## 3. Schema / technical spot-checks (independent of the verifiers)

| Check | Result |
|---|---|
| H1 count == 1 on every page | **PASS** — all 34 pages, exactly 1 `<h1>` each |
| JSON-LD parses, 0 errors | **PASS** — 31 pages carry JSON-LD (`@graph`: Organization / WebSite / WebPage / Service / FAQPage / BreadcrumbList as applicable); all blocks parse cleanly, 0 errors |
| FAQ visible text == schema FAQ | **PASS** — 31 FAQPage pages (5–14 questions each: home 8, sewage-cleanup 14, ac-leak 13, …); re-checked with the verifiers' exact method (strip tags without inserting spaces, then normalize): all questions + answers match visible text. The 3 legal pages have no FAQPage schema, by design |
| Internal hrefs resolve to a real dist route | **PASS** — 0 dead internal hrefs (whole-HTML scan and `<main>`-scoped scan agree) |
| Self-links from a page's own body | **PASS** — 0 self-links inside `<main>` on any page. (Whole-HTML scan finds 67 same-page hrefs, but all are header/footer chrome — nav current-page link and `/#faq` jump links — which the standing rule exempts. Not a defect.) |
| Canonicals present + self-referential | **PASS** — all 34 pages have a canonical; every canonical path equals its own route |
| Legal pages noindex | **PASS** — `/privacy-policy/`, `/terms/`, `/disclaimer/` all carry `robots: noindex, follow` |
| Legal pages absent from any sitemap | **PASS (vacuously)** — no sitemap exists at all (see defect #1 below), so they cannot be listed in one |

### Sitemap / robots — NONE EXISTS (stated plainly)

- `dist/sitemap.xml`: absent. `dist/robots.txt`: absent. `dist/sitemap-index.xml`: absent.
- `public/sitemap.xml`, `public/robots.txt`: absent.
- `astro.config.mjs`: contains only `site: 'https://fortmyerswaterdamagerestoration.us'` and `trailingSlash: 'always'` — **no sitemap integration** (`@astrojs/sitemap` not configured) and no robots handling.
- No `dist` HTML file mentions "sitemap". No sitemap/robots references in `src/`.
- This was **not** created (per task instruction, read-only). See defect list.

### Method note — FAQ false flags, cleared

My first crude FAQ comparison (joining body text chunks with spaces) flagged 17 pages with one "answer/question not visible" each. Inspection of one case (`/appliance-leak/`, "Who handles appliance leak water damage in Fort Myers?") showed the visible answer is verbatim, but my extractor inserted a space before a comma at an anchor boundary ("North Fort Myers , Lehigh Acres") — a harness artifact, not a real mismatch. Re-running with the verifiers' exact method (`re.sub(r'<[^>]+>', '', …)` — no space insertion — then normalize) gives **ALL PASS** on all 31 FAQ pages. The 17 flags are withdrawn; the verifiers' own `visible FAQ text == schema text` gates also pass on every page.

## 4. Defect list

| # | Severity | Page / scope | Defect | Evidence |
|---|----------|--------------|--------|----------|
| 1 | **Minor** | Sitewide | **No sitemap.xml and no robots.txt exist anywhere.** No sitemap integration in `astro.config.mjs`; nothing in `dist/` or `public/`; no sitemap reference in any built HTML. The 34 pages therefore have no sitemap for discovery, and there is no robots file to point at one. (Legal pages are already `noindex`, so they would be excluded from a sitemap anyway — no conflict there.) | `ls dist/*.xml dist/*.txt` → no such files; `grep sitemap astro.config.mjs` → false; `grep -ri sitemap src/` → nothing; independent dist scan → 0 files mention "sitemap". |
| — | — | — | **No other defects found.** Verifiers 35/35, sweep matches the known table-only profile with one 1 px improvement, H1/JSON-LD/FAQ/links/canonicals/noindex all pass. | See §§1–3 above. |

**Notes on severity:** defect #1 is minor, not a blocker or major — the site itself renders and verifies clean; the gap is discoverability metadata, and creating a sitemap/robots is a deliberate step (owner decision on sitemap shape — the standing sitemap-hierarchy preference is a sitemapindex split by section — not a fix to improvise inside a read-only QA pass).

## Files produced / referenced

- This findings file: `qa/FINDINGS-a2z-technical.md`
- Verifier logs: `/tmp/a2z-tech/verify-*.log` (35 logs), exit codes `/tmp/a2z-tech/exitcodes.txt`
- Sweep output: `/tmp/a2z-tech/overflow.log` (102 checks, 39 failures); sweep runner copy: `/tmp/a2z-tech/overflow-sweep-run.py` (repo script untouched)
- Spot-check scripts + summaries: `/tmp/a2z-tech/spotcheck.py`, `spotcheck2.py`, `spotcheck3.py`, `spotcheck-summary.json`
- Baseline for profile diff: `/tmp/sweep-merged.txt` (40 FAIL lines, from the links-merge round)
