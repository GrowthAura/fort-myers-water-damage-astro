# FINDINGS — Live-review fixes + A-to-Z QA (Fort Myers Astro)

**Date:** 2026-11-30 (round started ~06:02 PKT, owner reviewing live)
**Site:** fortmyerswaterdamagerestoration.us — Astro 5 static export, Everett design language
**Base:** HEAD 92f51c6 (YouTube full-res batch 1, local only) — this round lands ON TOP of it
**Build:** `npm run build` exit 0, 34 pages
**Verifiers:** ALL 35 (34 pages + header) exit 0, FAILURES: none (final sweep 2026-11-30 ~01:48 UTC, after the last rebuild)
**A-to-Z:** all 34 pages viewed with own eyes at 1440 (full page) + 390 (first + last slice, middle spot checks), overflow 0 at 1440/390/320/500, images 0 broken (slow-scroll probe), FAQ open == total on all 31 FAQ pages

## Owner orders in this round

1. Breadcrumb line — "breadcrumb kye nechye koi line hye usko cut krdye", clarified 06:12 PKT: "Breadcrumbs kye nechye wali line hata do heading kye upper wali ur bread kye nechye wali" — remove the line above the heading AND below the breadcrumb, ALL lines in that zone.
2. H1 numbers — "h1 ma number nahi lagtye pagalo" — no numbers in any H1.
3. Intro call button — "har intro kye baad call button ho na" — a call button after EVERY intro.
4. Footer — "footer bhi best kr yaar abhi bbut bhra hye services kye koi 2 coloum bana lye" — footer too tall; Services into 2 columns, tighter spacing.
5. Favicon — "favicon bhi bdlo" — change the favicon.
6. Live-check defects (parent cloud-browser check ~06:02 PKT): (a) cabinets hero white blank vertical strip inside the hero image's rounded frame; (b) at ~500px viewport two floating green Call pills overlap and partly cover the "Answered 24/7" card / hero text.
7. Technical audit — "technical sara audit krlena 1 hi source sye website open ho ya na ho kye 3-4 way sye url ban rhye ho" — the site must open from ONE source only; every non-canonical variant must 301 to https://fortmyerswaterdamagerestoration.us/.
8. Paragraph phone underline — "Paragph ma agr phone number hye us kye nechge sye dash hataa do" — strip the underline from phone-number links inside paragraphs only.
9. Over-bolding — "Janu baaz jaghaa ao nye pori pori lines bold ki hain ha paragph keyabhye wo set kro nahi bold krna itni zidya yaar" — whole lines/paragraphs rendering bold; un-bold them.
10. A-to-Z per page — "Baqki priper ik ik page ka a to z khud apnhe dmagah fhlankr testing krlena token dyeia hye apko" — test every one of the 34 pages A-to-Z with own eyes; report push-ready (commit hash, build exit 0, all 35 verifiers exit 0, per-page verdicts). Parent pushes #2 (main + cloudflare-pages) with the supplied token. DO NOT push anything in this round.

## Fix 1 — Breadcrumb / heading zone line: DONE

- **Root cause (viewed pixels):** the line was the eyebrow's 28px mint bar (`.eyebrow::before`), sitting exactly between the breadcrumb and the H1 — one shared line in that zone, not two separate rules.
- **Change:** the `::before` rule deleted GLOBALLY in `src/styles/global.css` (homepage included), comment recorded. No other markup touched.
- **Verification:** probe confirms computed `content: "none"` on cabinets + home. Viewed with own eyes: cabinets hero @1440 and @390 and home hero @1440 show breadcrumb → eyebrow → H1 with NO line between them. All 34 desktop @1440 shots and all 34 mobile @390 first slices confirm the zone is clean on every page.

## Fix 2 — H1 numbers: DONE (owner-authorized removal, overrides paste verbatim)

- **Audit:** all 34 H1s checked — digits in exactly ONE: contact H1 "Contact Fort Myers Water Damage Restoration Pros: Call 239-356-3708".
- **Change:** `src/pages/contact.astro` H1 is now "Contact <span class='accent'>Fort Myers Water Damage Restoration Pros</span>". The phone stays in the hero Call button, the Contact Details table, the footer, and schema (verbatim). Recorded here as an owner-authorized removal.
- **Verification:** fresh-dist check 2026-11-30 ~01:48 UTC: **0 H1s contain digits, 34/34 clean** (also in `qa/shots/a2z/measurements.json`: H1-digits False on all 34). Verifier note: the first run after the change failed ONLY the '0 em/en dashes' gate — caused by an em dash inside my own HTML comment in contact.astro (Astro emits the comment into dist); fixed by replacing it with a hyphen. Word-diff unaffected (phone words occur elsewhere in `<main>`).
- **Lesson recorded:** never write a literal tag or an em/en dash inside an HTML comment in a Layout/page — verifiers count comment text.

## Fix 3 — Intro call button: DONE, 34/34 proven (no code change needed)

- **DOM audit over dist/:** hero-cta on 33/33 subdirectory pages + homepage; intro-cta on 4 pages (cabinets, commercial, first-hour-checklist, floors). The other 9 two-paragraph pages (appliance-leak, burst-pipe, cast-iron-pipe, condo-leak, flood-cleanup, mobile-home, slab-leak, vacant-home, water-heater-leak) carry their post-intro button as a SECOND `hero-cta` div, not `intro-cta` class — verified in burst-pipe dist, where the second hero-cta sits right after the intro with the comment "Call button after intro - owner's standing rule (2026-11-30)".
- **Result:** 13 two-paragraph pages have a post-intro button; 21 single-paragraph pages have hero-cta directly after the lede (homepage verified: lede + hero-cta directly after). **34/34 proven.** Visually confirmed on every desktop + mobile shot in the A-to-Z pass (Call button visible directly under every intro).

## Fix 4 — Footer: DONE (CSS-only, footer HTML byte-identical)

- **Before:** footer 1319px tall @1440; Services column alone 1078px (17 links).
- **Change (`src/styles/global.css` only):** Services ul `column-count: 2`, `break-inside: avoid` on li, padding 72px/48px → 56px/32px, h3 margin 18px → 14px, li margin 10px → 8px; single column again ≤640px (long labels would wrap 3 lines in narrow columns).
- **Verification:** probe: **footer 1319px → 871px @1440** on ALL 34 pages; Services 2 columns, **all 34 footer links intact** (17 Services + 7 Company + 7 Areas + 3 tel:); footer NAP exactly once per page; address exactly once per page. Viewed with own eyes: `qa/shots/a2z/home-footer-1440.png` (4-column layout, Services 2-col) and every page's footer zone in the A-to-Z shots; mobile footer stacks to a clean single column on all 34 pages @390 (home, water-removal, drying, sewage, burst-pipe, flood-cleanup, slab-leak, ac-leak, ceiling-leak, water-heater, appliance, cast-iron, condo, mobile-home, vacant-home, commercial, cabinets, floors, about, contact, areas, cape-coral, lehigh, north-fort-myers, fort-myers-beach, estero, bonita, how-it-works, cost, insurance, first-hour, privacy, terms, disclaimer — all viewed).
- **Note:** in the footer-zone screenshots the fixed float-call pill sits over the bottom bar when the page is scrolled to the very bottom (it floats above the copyright line). That is the pill's normal fixed behaviour once past the hero, not a layout defect; the owner's overlap order (fix 6b) was about the hero zone, which is fixed.

## Fix 5 — Favicon: DONE

- **Before:** dark rounded square + mint drop + dark stroke arc (306 bytes, same as the header brand-mark).
- **After:** `public/favicon.svg` rewritten — dark rounded square, larger mint drop, white ripple arc at the drop's base, small dark dot — visibly distinct, same Everett palette (dark green + mint).
- **Verification:** viewed with own eyes in `qa/shots/live-fixes/favicon-sizes.png` — renders cleanly at 16/32/48/64px, legible even at 16px.

## Fix 6 — Live-check defects: DONE

### 6a. Cabinets hero white strip — root cause in the FILE, fixed by re-crop

- **Root cause:** rightmost 24 columns of `public/images/cabinets-hero.jpg` were pure white (255,255,255); same bug on `public/images/cast-iron-pipe-hero.jpg` (rightmost 24 cols white). The other 3 pilot files (about, ac-leak, flood-cleanup) were edge-verified clean.
- **Change:** both re-cropped to **504×396** (PIL q85, EXIF ImageDescription kept, no GPS, no XMP); width attrs updated in `src/pages/cabinets.astro` + `src/pages/cast-iron-pipe.astro` (528→504).
- **Verification:** viewed with own eyes in the A-to-Z desktop shots — cabinets hero fills its rounded frame completely, no white strip; cast-iron hero likewise. Mobile @390: both heroes fill their frames.

### 6b. Floating pills overlap @~500px — fixed, ONE pill, hidden while hero is visible

- **Root cause:** only ONE `.float-call` exists in the DOM; the overlap was the fixed pill passing over the in-flow hero-cta / "Answered 24/7" badge at short viewports.
- **Change (`src/layouts/Layout.astro`):** IntersectionObserver hides `.float-call` (new `.float-call--hidden { display: none; }` class) while any part of `.hero` is visible; no-JS default stays visible.
- **Verification:** viewed with own eyes — `qa/shots/live-fixes/home-500x700-load.png` shows the hero with NO pill covering the "Answered 24/7" badge or hero-cta; `home-500x700-scrolled.png` shows exactly ONE pill ("Call 239-356-3708 24/7") after scrolling past the hero. Probe @500×700: pill hidden at load (hero visible), visible after scrolling past hero (display flex, 285×56). Measurements: exactly 1 `.float-call` per page on all 34 pages. No verifier gates float-call (grep confirmed).

## Fix 7 — Technical audit, one source only: middleware written + logic-tested; AFTER table needs push #2

### BEFORE table (measured by curl 2026-11-30, pre-fix)

| Variant | Result |
|---|---|
| http apex (fortmyerswaterdamagerestoration.us) | 301 → https apex ✓ |
| https apex | 200 ✓ |
| https www | HTTP 000 (not attached, expected) — as-is, do NOT attach |
| http www | 000 — as-is |
| https fort-myers-water-damage-astro.pages.dev | 200 ✗ (serves the site) |
| https fort-myers-water-damage-astro.pages.dev/water-removal/ | 200 ✗ |
| https 155abc49.fort-myers-water-damage-astro.pages.dev | 200 ✗ (preview deployment serves) |
| http pages.dev | 301 → https pages.dev (Cloudflare default) |

### Middleware

- **File:** `functions/_middleware.js` in the main repo (committed with this round). Non-canonical host → 301 to `https://fortmyerswaterdamagerestoration.us/` with path + query preserved; canonical host passes through.
- **Logic tested:** Node syntax check OK; smoke test with stubbed context passed all 5 cases (pages.dev path+query → 301 apex with path+query; 155abc49 preview → 301 apex; http pages.dev → 301 https apex; www → 301 apex; apex → pass-through).
- **Placement (critical):** the cloudflare-pages branch root IS the site root (`pages deploy .` from branch root; dist contents + `.github/workflows` at root), so `functions/` must sit at the branch root beside index.html. A copy is placed at `~/workspace/astro-deploy/functions/_middleware.js` (cloudflare-pages checkout, untracked — parent commits it on that branch). The branch build MUST copy `functions/` from main repo root to branch root — a rebuild that forgets the copy silently drops the redirect.
- **AFTER table NOT yet possible** — needs the push #2 deploy. Parent must verify the deployment reports `uses_functions: true` and re-curl the table live (expect: pages.dev + preview hosts 301 to apex with path+query; apex 200; www still 000, not attached, by standing order).
- **Standing apex-only order:** www is NOT attached and returns 000 — do NOT attach www; report www state as-is.

## Fix 8 — Paragraph phone underline: DONE (scoped to `p`)

- **Change (`src/styles/global.css`):** scoped rule `p a[href^="tel:"] { text-decoration: none; }` — paragraph tel: links only, NOT other links.
- **Verification:** probe (computed styles): lede tel `text-decoration: none`; contact table tel (td, not p) still `underline` — scoping proven. A-to-Z measurements: paragraph tel text-decoration is "none" on all 34 pages. Viewed with own eyes: home lede phone shows no underline at 1440 and 390 (`qa/shots/a2z/home-lede-phone-zoom.png` — zoom crop of the lede phone, no underline); flood-cleanup intro phone "Call 239-356-3708," no underline @390; slab-leak, water-heater-leak, appliance-leak intro phones no underline @390; step-06 link "the first-hour water damage checklist" still underlined (other links keep theirs) — ac-leak @390.
- **Scope question — OPEN, needs the owner's call (quantified, not changed):** tel: links inside `<li>` / step-cards still show an underline, because the rule is scoped to `p` only. DOM probe 2026-11-30: **exactly 3 `li a[href^="tel:"]` sitewide** — home step 04 "Call 239-356-3708" (step card), cast-iron-pipe "Phone: 239-356-3708," bullet, condo-leak "Phone: 239-356-3708," bullet. All three were seen underlined with own eyes on mobile (home step-04, cast-iron-pipe facts list, condo-leak facts list). The owner said "paragraph ma" — a step-card line arguably reads as a paragraph. If he wants those three clean too, the rule widens to `p a[href^="tel:"], li a[href^="tel:"]` (one line). NOT changed unilaterally. Tel: links in `<td>` (Contact Details table "Phone 239-356-3708", burst-pipe "At a glance" Help row, mobile-home "At a glance" Help row, vacant-home "At a glance" Phone row) stay underlined by design — table cells are not paragraphs.

## Fix 9 — Over-bolding: DONE, 191 un-bolded (words unchanged)

- **Audit of built HTML:** 588 `<strong>`/`<b>` runs in `<main>` across the 34 pages.
- **Rule applied:** UN-BOLD whole bullet lines (strong covering the whole `<li>`, any length) + lead-ins over 45 chars (a whole sentence/clause bold); KEEP short lead-ins ≤45 chars, `<p>` sub-label paragraphs ("At a glance", "What we do"), trust-strip / hero-badge labels ("Answered 24/7"), table headers, FAQ questions, step numbers.
- **Method:** script `qa/unbold.py` (classification on dist/, exact-match unwrap in `src/pages/*.astro`, words unchanged). Per-instance log: `qa/bold-changes.md`; audit CSV: `qa/bold-audit.csv`.
- **Result:** 203 flagged; 202 changed + 1 homepage instance fixed by hand (slug-mapping bug: `dist/index.html` mapped to slug `index.html` instead of `home`; fixed in the script + the instance at `src/pages/index.astro:102` unwrapped manually). **Classifier bug caught + fixed:** the first run misclassified 12 `<p>` sub-labels directly after a closed list as inside an `<li>` (the nearest `<li>` close sat before the `<strong>`); all 12 restored bold with line-targeted edits and logged in `qa/bold-changes.md` (about:138 "What we leave to other trades", bonita-springs:122 "Why the river keeps rising after the rain stops", ceiling-leak:121 "Relieving a single bulge.", cost:218 "What that means in practice:", how-it-works:155 "Dry in Place or Take Out? The Water Source Decides", vacant-home:169 "Turning the water back on.", water-removal:225–230 "Concrete block homes." / "Tile on slab." / "Condos." / "Garages." / "Lanais and sliding doors." / "Mobile and manufactured homes."). All 7 spot-checked restored labels verified present in fresh dist (`<strong>…</strong>` intact).
- **Net result: 191 un-bolded. Fresh-dist re-audit 2026-11-30 ~01:48 UTC: 397 strongs in `<main>` (was 588); 0 whole-line li strongs, 0 long-lead li strongs remaining; 315 short li lead-ins + 70 labels/badges kept.**
- **Verifier updates:** 7 verifiers asserted `<strong>` presence as a proxy for list content; now check the same words as plain text via a `plain = re.sub(r'</?strong>', '', raw)` view: verify-bonita-springs.py (numbered steps), verify-cabinets.py (signs bullets + drying steps), verify-commercial.py (first-hour steps + records bullets), verify-cost.py (questions steps), verify-insurance.py (The Clock steps), verify-lehigh-acres.py (three-questions steps), verify-mobile-home.py (HUD label bullet). Labels that stay bold (trust items, "At a glance") still checked against raw. After the restore + verifier updates: rebuild exit 0, all 35 verifiers exit 0.
- **Visual confirmation (own eyes, all 34 desktop shots):** whole lines read normal weight; only short leads/labels stay bold (verified examples: cabinets signs bullets all plain; commercial records bullets all plain; cost questions 01–08 all plain; insurance Clock steps short leads bold; lehigh three-questions plain; water-removal restored labels bold; bonita "Why the river keeps rising after the rain stops" bold; ceiling-leak "Relieving a single bulge." bold; how-it-works "Dry in Place or Take Out?" bold; vacant-home "Turning the water back on." bold).

## A-to-Z QA — method

- **Shoot:** `qa/shoot-a2z.py` (~411s, exit 0, throwaway server :8971 killed by PID) — full-page screenshots at 1440 + 390 for all 34 pages, footer-zone shots at 1440 + 390 per page, overflow measurements at 1440/390/320/500, plus `home-lede-phone-zoom.png`. Output `qa/shots/a2z/` (gitignored) with `measurements.json`.
- **Slices:** tall screenshots sliced into ~7000px chunks at `qa/shots/a2z/slices/` (PIL; pages >15000px tall sliced, e.g. home/ac-leak/sewage/ceiling-leak/condo; mobile 390 shots sliced into 3–5 chunks each).
- **Image recheck (slow-scroll probe, ~369s, exit 0):** 0 broken on all 34 pages — home 5/5, all other 31 pages 3/3 loaded after slow scroll (400px steps, 250ms pauses, 2s settle). The earlier fast-scroll pass that flagged 24 pages (1 image each) was a MEASUREMENT ARTIFACT — files exist in dist/ and public/ (107 images each), tags are plain `<img src loading="lazy">`, and a single-image test loaded with complete=True, naturalWidth=640, zero failed requests, direct HTTP 200.
- **Lazy-capture artifact (standing note for this round):** blank figure boxes seen in full-page screenshots (one per page, e.g. home drying.jpg / leak-damage.jpg / flood-storm.jpg, drying equipment figures, sewage containment, ac-leak mapping/ceiling, commercial arrival, contact areas, privacy "when we share" + "your choices", terms contact, etc.) are lazy-load capture artifacts of Playwright full_page capture (it does not scroll), NOT real defects — real users scrolling trigger the load. The slow-scroll probe proves every image loads. Map iframes blank in headless shots are the same class of environment limitation (VM Chromium cannot reach live sites); the parent's cloud-browser check 2026-11-30 06:01–06:02 PKT already confirmed map tiles render in a real browser.
- **Table probe (2026-11-30, :8977, killed by PID):** 72 tables sitewide; 41 sit in horizontally scrollable wrappers; **0 problems** (no clipped table, no wide table without a wrapper). At 390px, 3–4-column tables show ~2.5 columns with the rest reachable by horizontal swipe inside the wrapper — by design, same pattern as the other sites. Page scrollWidth stays 390. (31 two-column tables fit within 390px outright.)
- **Measurements reconciled:** overflow 0 at 1440/390/320/500 on ALL 34 pages; footer height 871px on ALL 34; H1 digits False on ALL 34; exactly 1 `.float-call` per page; FAQ open == total on all 31 FAQ pages (legal pages 0/0 by design); paragraph tel text-decoration "none" everywhere.

## A-to-Z QA — per-page verdicts (all PASS)

Design, UI/UX, sections, colour scheme, text size, schema (JSON-LD parses, FAQ visible == schema — per the 35 verifiers, all exit 0), technical (overflow, tap targets, links, images), plus all 9 fix items, checked per page with own eyes at 1440 + 390.

| # | Page | 1440 | 390 | Notes |
|---|---|---|---|---|
| 1 | Home (/) | PASS | PASS | Hero clean (breadcrumb → eyebrow → H1, no line; lede phone no underline; hero-cta directly after lede); trust strip 4 items; steps 01–07; time-table 4-col (swipeable); drying/leak/storm figures (lazy artifact in capture, loads on scroll); FAQ 8/8 open; footer 871px, Services 2-col. Mobile: hero stacks, trust strip stacks w/ dividers, steps stack, footer single col. |
| 2 | Water removal | PASS | PASS | Hero clean; intro-cta; "At a glance" 2-col table; steps stack; 3-col table swipeable; FAQ open; footer single col @390. |
| 3 | Drying | PASS | PASS | Hero clean; steps stack; equipment figures; FAQ open; footer single col @390. |
| 4 | Sewage cleanup | PASS | PASS | Hero clean; containment figure (lazy artifact in capture); steps stack; FAQ open; footer single col @390. |
| 5 | Burst pipe | PASS | PASS | Hero clean; "At a glance" table, Help phone underlined in td (by design); steps 01–09 stack; second hero-cta after intro verified in dist; FAQ 9/9 open; footer single col @390. |
| 6 | Flood cleanup | PASS | PASS | Hero clean (909×682 frame); re-entry photo loaded; intro phone no underline; intro-cta; steps stack; 2-col table clean; FAQ open; footer single col @390. |
| 7 | Slab leak | PASS | PASS | Hero clean; intro-cta; meter-test photo loaded; steps stack; signs table 2-col; bullets short bold leads; FAQ open; footer single col @390. |
| 8 | AC leak | PASS | PASS | Hero clean (909×682); intro phone no underline; steps stack; 3-col table swipeable; checklist link still underlined; FAQ open; footer single col @390. |
| 9 | Ceiling leak | PASS | PASS | Hero clean; steps stack; "Relieving a single bulge." bold label restored; 3-col table swipeable; FAQ open; footer single col @390. |
| 10 | Water heater leak | PASS | PASS | Hero clean; intro-cta; intro phone no underline; steps stack; 3-col tables swipeable; FAQ open; footer single col @390. |
| 11 | Appliance leak | PASS | PASS | 3D illustration hero renders cleanly; intro-cta; intro phone no underline; washer-hoses photo loaded; 3-col tables swipeable; steps stack; FAQ open; footer single col @390. |
| 12 | Cast iron pipe | PASS | PASS | Hero re-cropped 504×396, fills frame, no white strip; "Phone:" bullet phone UNDERLINED (li scope — open question, fix 8); steps stack; signs bullets plain; FAQ open (no H2 — open item, see below); footer single col @390. |
| 13 | Condo leak | PASS | PASS | Hero clean; "Phone:" bullet phone UNDERLINED (li scope — open question, fix 8); steps stack; one blank figure (lazy artifact); 3-col table swipeable; FAQ open; footer single col @390. |
| 14 | Mobile home | PASS | PASS | Hero clean; trust strip stacks; "At a glance" 2-col table, Help phone underlined in td (by design); steps stack; one blank figure (lazy artifact); FAQ open; footer single col @390. |
| 15 | Vacant home | PASS | PASS | Hero clean; "At a glance" Phone row underlined in td (by design); steps stack; "Turning the water back on." bold label restored; bullets short bold leads; FAQ open; footer single col @390. |
| 16 | Commercial | PASS | PASS | Hero clean; intro-cta; 3-col tables swipeable; one blank figure (lazy artifact); records bullets all plain; FAQ open; footer single col @390. |
| 17 | Cabinets | PASS | PASS | Hero re-cropped 504×396, fills frame, NO white strip (fix 6a verified); intro-cta; cabinet-box photo loaded; signs bullets all plain; 3-col tables swipeable; FAQ open; footer single col @390. |
| 18 | Floors | PASS | PASS | Hero clean; intro-cta; intro phone no underline; steps stack; 2-col table clean; 3-col table swipeable; one blank figure (lazy artifact); FAQ open; footer single col @390. |
| 19 | About | PASS | PASS | Hero clean; "What we do" / "What we leave to other trades" bold labels; areas table 2-col plain text (link-backlog decision); one blank figure (lazy artifact); FAQ 6/6 open; footer single col @390. |
| 20 | Contact | PASS | PASS | H1 digit-free (fix 2); Contact Details table phone underlined in td (by design); map iframe blank in headless (tiles confirmed by parent's cloud-browser check); ZIP table 3-col; one blank figure (lazy artifact); FAQ open; footer single col @390. Hero photo: technician in front of a green Servpro-branded truck (as built in round 2). |
| 21 | Areas hub | PASS | PASS | Hero clean; permit table 2-col; service-areas 3-col table swipeable; area rows plain text (link-backlog decision); FAQ 8/8 open; footer single col @390. |
| 22 | Cape Coral | PASS | PASS | Breadcrumb 3 items wraps cleanly; hero clean; clue table 3-col swipeable; services bullets plain; one blank figure (lazy artifact); FAQ open; footer single col @390. |
| 23 | Lehigh Acres | PASS | PASS | Hero (well tank) loaded; three-questions steps all plain; 3-col table fits outright; one blank figure (lazy artifact); services bullets plain; FAQ open; footer single col @390. |
| 24 | North Fort Myers | PASS | PASS | Hero clean; floor-layers steps stack w/ bold short labels; 3-col table swipeable; services bullets plain; FAQ open; footer single col @390. |
| 25 | Fort Myers Beach | PASS | PASS | Hero clean; re-entry photo loaded; steps all plain; 2-col table clean; services bullets plain; FAQ open; footer single col @390. |
| 26 | Estero | PASS | PASS | Hero clean; 3-col table swipeable; "Coach home: condo or HOA?" bold label; one blank figure (lazy artifact); services bullets plain; FAQ open; footer single col @390. H1 widow "Communities" alone on last line @1440 AND @390 (known open item, his call). |
| 27 | Bonita Springs | PASS | PASS | 3D illustration hero renders; steps 01–03 stack (bold short leads); river photo loaded; 2-col table clean; one blank figure (lazy artifact); "Why the river keeps rising after the rain stops" bold label restored; services bullets plain; FAQ open; footer single col @390. |
| 28 | How it works | PASS | PASS | Hero clean; 9-step table 3-col swipeable; "The three kinds of water" bullets plain; "Dry in Place or Take Out?" bold label restored; one blank figure (lazy artifact); FAQ open; footer single col @390. |
| 29 | Cost | PASS | PASS | Hero clean; bullets short bold leads; job-size photo loaded; 3-col tables swipeable; "Line Items" bullets short bold leads; FAQ open; footer single col @390. |
| 30 | Insurance | PASS | PASS | Hero (moisture meter) loaded; leak photo loaded; 3-col table swipeable; Clock steps stack w/ bold short leads; FAQ open; footer single col @390. |
| 31 | First-hour checklist | PASS | PASS | Hero clean; intro-cta; shut-off valve photo loaded; 3-col table fits outright; checklist steps 01–07 stack w/ bold short leads; one blank figure (lazy artifact); FAQ open; footer single col @390. |
| 32 | Privacy policy | PASS | PASS | Hero clean; no FAQ / no CTA band / no trust strip by design; no JSON-LD; noindex; exactly ONE btn-call in `<main>`; domain in intro wraps at the dot @390 (no overflow); two blank figures (lazy artifacts); footer single col @390. |
| 33 | Terms of use | PASS | PASS | Hero clean; "Acceptable use" photo loaded; no FAQ / no CTA band / no trust strip by design; no JSON-LD; noindex; exactly ONE btn-call in `<main>`; one blank figure (lazy artifact); footer single col @390. |
| 34 | Disclaimer | PASS | PASS | Hero clean; PPE photo loaded; no FAQ / no CTA band / no trust strip by design; no JSON-LD; noindex; exactly ONE btn-call in `<main>`; one blank figure (lazy artifact); footer single col @390. |

**Totals: 34/34 desktop PASS, 34/34 mobile PASS. Zero blocking defects found in the A-to-Z pass.**

## New observations (not defects of this round unless noted)

- **li tel: underline scope (OPEN, fix 8 above):** 3 instances sitewide keep an underline — home step 04, cast-iron-pipe "Phone:" bullet, condo-leak "Phone:" bullet. One-line widening of the rule if he wants them clean.
- **Mobile tables:** 3–4-column tables at 390px show ~2.5 columns with the rest swipable inside their wrapper — probe-verified (72 tables, 41 in scrollable wrappers, 0 problems). Not a defect.
- **Estero H1 widow (known open item, unchanged):** "Communities" alone on the last line at 1440 ("Condos, Coach / Homes and Gated / Communities") and at 390 — already flagged 2026-11-30 ~05:05 PKT, his call.
- **Cast-iron-pipe FAQ has no H2 (known open item):** questions render directly after the condo-stacks section; owner to supply wording.
- **About areas table + areas hub rows are plain text (known link-backlog decision):** area names not linked — links only from paste annotations, never inferred; 268 mentions across 28 link-free pages stay plain (links decision still pending his call, asked 2026-11-30 ~02:04 PKT, re-asked repeatedly, NOT answered — do NOT create another options widget for links).
- **Bonita-springs hero is the 3D illustration, appliance-leak hero is the 3D illustration** (per his 2026-11-30 ~05:37 PKT illustration order) — both render cleanly.
- **Contact hero shows a technician in front of a green Servpro-branded truck** — as built in round 2, not this round's scope.
- **Water-removal crumb name** (visible "Emergency Water Removal" vs schema "Emergency Water Removal in Fort Myers, FL") and **drying schema 6-city areaServed** (Fort Myers Beach missing — kept verbatim) — his call, minor items carried over.
- **Trust strips absent on 25 pages** (none in pastes, none invented). **How-it-works stray "I"** treated as clipped "Intro" label, not rendered. **Estero/Cape Coral place caveats** (Estero hero Brooklyn, Cape Coral water video Texas) — re-hunt offered 2026-11-30 ~05:01 PKT, no answer yet. **About-hero zero-branding video** if he wants no source branding at all; **ac-leak full-hand frame** needs a buffered 0:18 re-capture; **appliance/bonita real photos** need new video hunts if he ever wants photos there (illustrations stand in now).
- **Sitemap:** Astro has NO sitemap integration and no sitemap.xml (by design — nothing to exclude from, do NOT create one). Legal pages noindex + out of sitemap (PHP side).

## Files changed in this round (commit on top of 92f51c6)

- `public/favicon.svg` (new favicon)
- `public/images/cabinets-hero.jpg`, `public/images/cast-iron-pipe-hero.jpg` (re-cropped 504×396)
- `src/layouts/Layout.astro` (float-call hide-while-hero-visible observer + class)
- `src/styles/global.css` (eyebrow `::before` removed; footer 2-col + tighter spacing; `p a[href^="tel:"]` no-underline)
- `src/pages/contact.astro` (H1 numbers removed)
- `src/pages/cabinets.astro`, `src/pages/cast-iron-pipe.astro` (hero width 528→504)
- Bold unwraps in 19 pages: ac-leak, appliance-leak, bonita-springs, burst-pipe, ceiling-leak, commercial, condo-leak, cost, drying, flood-cleanup, floors, index, insurance, lehigh-acres, mobile-home, sewage-cleanup, slab-leak, vacant-home, water-heater-leak (water-removal.astro netted to zero diff vs HEAD — its only flagged strongs were the 6 restored p-labels)
- 7 patched verifiers: verify-bonita-springs.py, verify-cabinets.py, verify-commercial.py, verify-cost.py, verify-insurance.py, verify-lehigh-acres.py, verify-mobile-home.py
- New `functions/_middleware.js` (one-source 301 middleware; copy also at `~/workspace/astro-deploy/functions/_middleware.js` for the parent's push #2)
- Helpers + records: `qa/probe-live-fixes.py`, `qa/probe-live-fixes-after.py`, `qa/unbold.py`, `qa/bold-audit.csv`, `qa/bold-changes.md`, `qa/shoot-a2z.py`, `qa/shots/a2z/*` (gitignored QA evidence, incl. `measurements.json`), this file

## Push #2 instructions for the parent

- **Main branch:** push the commit from this round (on top of 92f51c6) with the supplied token. Do NOT push anything else.
- **cloudflare-pages branch:** rebuild from the committed HEAD, copy `functions/` from main repo root to the branch root (the branch build MUST do this copy — otherwise the redirect silently drops), commit `functions/_middleware.js` there, push. Verify the deployment reports `uses_functions: true`, then re-curl the AFTER table (pages.dev + 155abc49 preview → 301 apex with path+query; apex 200; www still 000).
- **Links file** (`~/workspace/your_files/fort-myers-astro-live-links.txt`, 34 apex URLs, all curl-verified 200) is still owed to him — parent to send after push #2 lands.
- **Remaining 82 full-res slots** after batch 1 (same cloud-browser method, worst-first) — not in this round.
