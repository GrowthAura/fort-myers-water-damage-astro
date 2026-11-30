# FINDINGS — A-to-Z Desktop Visual Review (Fort Myers Astro rebuild)

- **Scope:** all 34 desktop full-page screenshots, 1440px wide, viewed by eye (top crop at full resolution 1440×1750 + full body overview per page; full-res crops for the home/contact map regions and the cast-iron FAQ block).
- **Screenshots:** `qa/a2z-shots/` — 34 × `<slug>-1440-full.png`, shot 2026-11-30 PKT (Playwright bundled Chromium, `document.fonts.ready` + 500 ms dwell + full scroll-through). Manifest `qa/a2z-shots/MANIFEST.md`.
- **Repo:** `~/workspace/fort-myers-astro`, HEAD `9780c0a` ("People-fix wave 2A …"). Read-only review — nothing edited, nothing committed.
- **Reviewer:** desktop visual reviewer (subagent), 2026-11-30.
- **Cross-checks:** counts below were verified against the built HTML in `dist/` (button anchors, trust items, group-cards, table headers, footer links, FAQ items) as well as by eye in the screenshots.

## Verdict summary

- **Pages viewed:** 34/34. **PASS:** 11. **DEFECT:** 23. **Blockers:** 0.
- **Defects:** 3 major (D1, D3, D5), 4 minor (D2, D4, D6, D7). No blank sections, no empty cards, no clipped/overflowing text, no broken hero/header/footer pattern anywhere.
- **What is uniformly good:** header identical and clean on all 34 pages; hero pattern consistent (text-led, modest image right, breadcrumb straight into H1, no eyebrow, lede + Call button + "Answered 24/7" badge on every page); body images capped ~760px and centred; all FAQ items render open (never collapsed) on all 31 pages that have FAQs; footer 4 columns aligned with headings on one baseline on every page; body text 20px, headings wide, no cramped measure seen.

## Defect list

### D1 — MAJOR — Intro call button missing on 18 content pages
- **Pages:** home, water-removal, drying, sewage-cleanup, ac-leak, ceiling-leak, about, contact, areas, cape-coral, lehigh-acres, north-fort-myers, fort-myers-beach, estero, bonita-springs, cost, insurance, how-it-works.
- **Evidence:** only 13/34 pages carry a mint "Call 239-356-3708" button after the intro text (appliance-leak, burst-pipe, cabinets, cast-iron-pipe, commercial, condo-leak, first-hour-checklist, flood-cleanup, floors, mobile-home, slab-leak, vacant-home, water-heater-leak — verified in `dist/` HTML: 5 `btn-call` anchors before the first H2 vs the 4-anchor baseline of header desktop + header mobile + mobile menu + hero CTA, and confirmed visually in the top crops). On the 18 listed pages the intro runs straight into the first H2 with no button. The 9 batch-built pages carry the HTML comment `<!-- Call button after intro - owner's standing rule (2026-11-30): a Call button follows every intro -->`; the rule is applied on 13 pages and missing on 18.
- **Note on scope:** the task brief says "where applicable". The 3 legal pages (privacy-policy, terms, disclaimer) have no intro section by design and are NOT counted here — flagged only as an observation below.

### D2 — MINOR — /cast-iron-pipe/ FAQ block has no section heading
- **Evidence:** `cast-iron-pipe-1440-full.png`, lower third — 12 FAQ items follow the "Cast Iron Drain Stacks in Condo Buildings" section with no H2 between them (verified in `dist/cast-iron-pipe/index.html`: 12 `faq-item`s, no questions/FAQ H2; its nearest H2, "Questions to Ask Your Plumber After the Camera Inspection", heads a bullet list, not the FAQ). Every other page with FAQ items has a questions/FAQ H2. Content is all present and visible; the block just reads as unheaded.

### D3 — MAJOR (needs live-browser confirmation) — Google Maps iframe renders as an empty dark box on home + contact
- **Evidence:** `home-1440-full.png` ("Water damage help across Lee County" section) and `contact-1440-full.png` (under the "Contact Details" table) — the `.map-wrap` renders as a solid dark rectangle (~420px tall, full container width) with no map tiles, pin, or street detail. Full-res crops (`/tmp/a2z-review/home-map.png`, `contact-map.png`) confirm the void. The iframe is present in HTML (`src="https://www.google.com/maps?q=3560+Work+Dr,+Fort+Myers,+FL+33916&output=embed"`, `loading="lazy"`) and the shoot did a full scroll-through, so the lazy iframe should have triggered; Google's embed endpoint answers (curl 301, as expected for that URL form).
- **Caveat:** this may be a headless-render artifact (Google refusing the headless VM). Do NOT treat it as a confirmed site defect until a real browser re-checks the two map regions live. If it reproduces in a real browser it is a major defect — a ~420px dead void on the two most-visited pages. Contact has no fallback link at all (0 occurrences of "Open in Google Maps" in `dist/contact/index.html`).

### D4 — MINOR — "Open in Google Maps" link is nearly invisible on home
- **Evidence:** `home-1440-full.png`, bottom of the map box — the link text is dark green `#14532d` on the near-black map-wrap background `#0a1d15`, computed contrast **1.92:1** (see Contrast table). It is present in the HTML but effectively unreadable at rest in the screenshot; it only becomes readable on hover (hover sets a paper background). `.map-link` in `src/styles/global.css` sets no colour, so it inherits the body link colour onto a dark background.

### D5 — MAJOR — /first-hour-checklist/ "More on it" table column is plain text, not links
- **Evidence:** `first-hour-checklist-1440-full.png`, "By Situation: What to Shut Off and Where to Go Next" table — all 9 cells in the "More on it" column ("Burst pipe", "Water heater leaks", "Appliance leaks", "AC leaks", "Ceiling leaks", "Slab leaks", "Condo leaks", "Flood cleanup", "Sewage cleanup") are plain `<td>` text with no `<a>` (verified in `dist/first-hour-checklist/index.html`). All 9 targets have live pages. Sibling pages link the equivalent column (e.g. /water-removal/ "Read more" column is fully linked, green + underlined). A column headed "More on it" that goes nowhere is dead navigation.

### D6 — MINOR — /lehigh-acres/ hero and first body figure are near-identical illustrations
- **Evidence:** `lehigh-acres-1440-full.png` (hero) and the intro-section figure below the first H2 — both show the same well pressure-tank / copper-pipe scene in the same style. Different files (no duplicate `src` in HTML), but visually the same scene twice on one page.

### D7 — MINOR — Trust strip is inconsistent and half-empty on 3 pages
- **Evidence:** `burst-pipe-1440-full.png`, `mobile-home-1440-full.png`, `vacant-home-1440-full.png` — the trust strip shows only 2 items ("Answered 24/7", "Moisture readings logged") in a 4-column strip, leaving ~60% of the dark-green band empty on desktop. Verified in HTML: 6 pages have 4 trust items (home, water-removal, drying, sewage-cleanup, ac-leak, ceiling-leak), 3 pages have 2, and 25 pages have none at all. Cosmetic inconsistency, not a render failure.

## Per-page verdicts

| Page | Verdict | Notes |
|---|---|---|
| home (`/`) | DEFECT (D1, D3, D4) | Hero restoration photo (living room), 4 trust items, 5 group cards all filled, 8 FAQs open; map void + invisible map link; no intro button |
| water-removal | DEFECT (D1) | Otherwise clean; steps 01–05, tables, 11 FAQs open |
| drying | DEFECT (D1) | Otherwise clean; "standing water is out" link reads naturally; 10 FAQs open |
| sewage-cleanup | DEFECT (D1) | Otherwise clean; 14 FAQs open |
| ac-leak | DEFECT (D1) | Otherwise clean; thermal-camera + ceiling-stain images capped; 13 FAQs open |
| ceiling-leak | DEFECT (D1) | Otherwise clean; sagging-ceiling illustration capped; 12 FAQs open |
| condo-leak | PASS | Intro button present; 12 FAQs open; long H1 wraps to 3 lines cleanly |
| cast-iron-pipe | DEFECT (D2) | Intro button present; otherwise clean; 12 FAQs open but unheaded |
| vacant-home | DEFECT (D7) | Intro button present; 9 FAQs open; 2-item trust strip |
| burst-pipe | DEFECT (D7) | Intro button present; 10 FAQs open; 2-item trust strip |
| mobile-home | DEFECT (D7) | Intro button present; 10 FAQs open; 2-item trust strip |
| slab-leak | PASS | Intro button present; 10 FAQs open |
| flood-cleanup | PASS | Intro button present; 10 FAQs open |
| water-heater-leak | PASS | Intro button present; 10 FAQs open |
| appliance-leak | PASS | Intro button present; 10 FAQs open |
| floors | PASS | Intro button present; 10 FAQs open |
| cabinets | PASS | Intro button present; 10 FAQs open |
| commercial | PASS | Intro button present; 10 FAQs open |
| about | DEFECT (D1) | 7 "What we do" group-cards, 14 service links (verified in HTML), areas table single "Area" column with 7 rows, 6 FAQs open |
| contact | DEFECT (D1, D3) | Map void with no fallback link; contact table + ZIP table render well; 5 FAQs open |
| areas | DEFECT (D1) | Permits table + areas/ZIP table render well; 8 FAQs open |
| cape-coral | DEFECT (D1) | 3-level breadcrumb flows into H1; 8 FAQs open |
| lehigh-acres | DEFECT (D1, D6) | 8 FAQs open; hero/body well-tank illustration repeated |
| north-fort-myers | DEFECT (D1) | 8 FAQs open; "mobile home" link in FAQ reads naturally |
| fort-myers-beach | DEFECT (D1) | 8 FAQs open; "Bonita Springs" / "Cape Coral" links in last FAQ read naturally |
| estero | DEFECT (D1) | 8 FAQs open; "Cape Coral" link in last FAQ reads naturally |
| bonita-springs | DEFECT (D1) | 8 FAQs open; "Estero" link in last FAQ reads naturally |
| first-hour-checklist | DEFECT (D5) | Intro button present; steps 01–10, 10 FAQs open; "More on it" column plain text |
| cost | DEFECT (D1) | 10 FAQs open; "flood cleanup" + "water damage restoration in Fort Myers" links read naturally |
| insurance | DEFECT (D1) | 10 FAQs open; "condo leak" + "vacant home" links read naturally |
| how-it-works | DEFECT (D1) | 9-step table, 8 FAQs open; "first-hour checklist" + "service areas" links read naturally |
| privacy-policy | PASS | 14 sections, no closing band (legal page, expected); "Last updated: November 19, 2026"; related-pages links present |
| terms | PASS | 13 sections, no closing band (legal page, expected); related-pages links present |
| disclaimer | PASS | 10 sections, no closing band (legal page, expected); related-pages links present |

## Cross-page checks

- **Header (all 34):** Services ▾ / Areas (plain link, no dropdown) / About / Resources ▾ / Contact + mint call button `239-356-3708`; no overflow, no wrapping breakage at 1440px.
- **Hero (all 34):** text-led, modest image on the right (max-width 400px), side-by-side layout; breadcrumb flows straight into H1 with NO eyebrow line between them on any page; lede + hero Call button + "Answered 24/7" badge present on every page. Home hero is a restoration photo (living room), not flood/disaster.
- **Body images (all 34):** exactly 3 `<img>` per page (hero + 2 body figures; home has 5), all capped ~760px and centred; no full-width giants; no broken/empty image slots. No `<figcaption>` on any page — no captions were pasted, so none is a defect (recorded for completeness).
- **Sections/cards:** no blank or empty sections seen on any page; no empty cards anywhere (standing NO-EMPTY rule holds). Home: 5 group cards, all filled with green underlined links. About: 7 group-cards / 14 service links / areas table single "Area" column — all verified in HTML and by eye.
- **Footer (all 34, shared Layout):** 4 columns aligned, headings on one baseline (`min-height: 34px` in CSS), 34 links total (31 page links + 3 tel: links, verified in HTML), NAP address "3560 Work Dr, Fort Myers, FL 33916, USA" exactly once, Emergency Line column aligned with phone + Call button, footer-bottom line present. Note: the 3 legal pages are not in the footer; they link to each other via "Related pages" rows on their own pages.
- **FAQ:** all FAQ items render open (never collapsed) on all 31 pages that have them (8–14 items per page, counts verified in HTML). Legal pages have no FAQ (expected).
- **Text:** body 20px / line-height 1.7 (CSS), H1 60px, H2 40px, H3 22px; no clipped or overflowing text seen at 1440px on any page; no cramped measure.
- **Closing band:** an H2 closes the band on 11 pages; 20 pages have a paragraph-only closing band + Call button (renders fine); the 3 legal pages have no closing band. Inconsistent, but visually acceptable — recorded as an observation, not a defect.

## Contrast (computed from CSS hexes, WCAG formula)

All pairs pass ≥4.5:1 except the two flagged below (D4) and one large-text case that passes the 3:1 large-text bar.

| Pair | Ratio | Verdict |
|---|---|---|
| H2 `#14532d` on paper `#F7F5EF` | 8.36:1 | PASS |
| H2 `#14532d` on white | 9.11:1 | PASS |
| H3 `#93380e` on paper | 6.85:1 | PASS |
| H3 `#93380e` on white | 7.47:1 | PASS |
| Body `#374151` on paper | 9.45:1 | PASS |
| Body `#374151` on white | 10.31:1 | PASS |
| Strong `#111827` on paper | 16.27:1 | PASS |
| Strong `#111827` on white | 17.74:1 | PASS |
| Link `#14532d` on paper | 8.36:1 | PASS |
| Link `#14532d` on white | 9.11:1 | PASS |
| CTA text `#0b1f17` on mint `#45e08a` | 10.05:1 | PASS |
| CTA text `#0b1f17` on hover `#5ce99b` | 11.11:1 | PASS |
| H1 `#ffffff` on ink `#0a1d15` | 17.51:1 | PASS |
| Lede / breadcrumb-current `#d1d5db` on ink | 11.88:1 | PASS |
| Mint-soft `#7ee8a8` on ink | 11.67:1 | PASS |
| Mint-deep `#15803d` on paper | 4.60:1 | PASS (narrowest pass) |
| Mint-deep `#15803d` on white | 5.02:1 | PASS |
| Nav `#1f2937` on white | 14.68:1 | PASS |
| Caption / hero-badge `#4b5563` on white | 7.56:1 | PASS |
| Caption / hero-badge `#4b5563` on paper | 6.93:1 | PASS |
| Footer body/link `#e5e7eb` on ink | 14.14:1 | PASS |
| Footer-bottom `#9ca3af` on ink | 6.90:1 | PASS |
| Trust span `#d1d5db` on trust `#1b4d35` | 6.60:1 | PASS |
| Trust strong `#ffffff` on trust `#1b4d35` | 9.72:1 | PASS |
| Section-dark p `#d1d5db` on ink | 11.88:1 | PASS |
| Table th `#111827` on `#f1efe8` | 15.42:1 | PASS |
| **Map link `#14532d` on ink `#0a1d15` (D4)** | **1.92:1** | **FAIL — nearly invisible on home** |
| Step number `#5f7f6e` on white | 4.42:1 | Below 4.5:1 BUT 44px bold large text — passes WCAG large-text 3:1 bar (CSS comment notes the same). Note only, not a defect. |

No other low-contrast or unreadable text was seen in any screenshot.

## Link spot-check (lower internal links, ≥5 pages required — 10 checked)

All render as green underlined links and read naturally in their sentences: drying ("standing water is out"), water-removal ("structural drying"), ac-leak ("Ceiling leak water damage"), ceiling-leak ("Storm and flood cleanup"), north-fort-myers ("mobile home" in a FAQ answer), fort-myers-beach ("Bonita Springs", "Cape Coral" in the last FAQ), estero ("Cape Coral" in the last FAQ), bonita-springs ("Estero" in the last FAQ), cost ("flood cleanup", "water damage restoration in Fort Myers" in a FAQ answer), insurance ("condo leak", "vacant home"). The one exception is D5 (first-hour-checklist table column, plain text).

## Observations (not defects)

- The 3 legal pages have no intro call button — no intro section exists on them by design; if the owner's rule is meant to cover them too, say so, otherwise leave as-is.
- Closing-band H2 present on 11 pages only (see Cross-page checks) — paragraph-only bands render fine.
- Footer carries no links to the 3 legal pages (they interlink via "Related pages" rows instead).
- Trust strip present on only 9/34 pages (4 items on 6, 2 items on 3) — see D7 for the half-empty cases.
- Terms hero is a flood photo (flooded street, red building). The standing "hero shows restoration, never flood water" rule is a HOME rule; the Terms hero is not covered by it, but flagging in case the owner wants it changed.
