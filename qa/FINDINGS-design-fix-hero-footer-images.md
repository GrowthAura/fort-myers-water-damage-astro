# Design fix — hero + footer + body images (2026-11-30)

Owner orders, one round (Roman Urdu, ~12:35–12:39 PKT):
- Hero: "ik side pr text ik side pr image krdyeia kr" + "Ab hero ma itni bhrhyi image kon
  dkehye geya" + "Cutsomer to gyea" — text one side, image the other, the hero image was
  far too big and was costing the customer.
- Footer: "Ur sary footer ka tu nye satya nass krdueia hye afsooos" + "Koi alignnent hi nahi"
  — the whole footer was ruined, no alignment at all.
- Images sitewide: "Ur images bnda dhyian sye set krkye lagye ajeeb yaar itni lamba lenght
  ur widht hye ku customer bhagaa rha hye" + "Kuxh to shrm krlye" — set the images carefully,
  why is the length and width so long, why drive the customer away.
- Bar (12:39 PKT): "Bhi 10001 percent best ever chyeia mujhye bta rha hu" — 10001% best ever.

Scope: CSS/layout ONLY for A–C, in `src/styles/global.css`. No words changed, no image
file changed, no alt text changed, no HTML changed (footer HTML untouched — its sha256
is verifier-gated). D–H (same round, owner orders ~12:55–13:01 PKT) touch page markup
and the shared Layout — each is listed with its own owner order below; the footer HTML
is still untouched, and every other word stays verbatim (D keeps the bullet words
verbatim inside the cards; E and G are owner-authorized cuts, recorded exactly).

## 7. D — About "What we do" service cards (owner order ~12:55 PKT)

- His words: "About us page sye whag we do sye services ko link do proper na acha card
  banao" — from the About page's "What we do", link the services properly, make a good card.
- BEFORE: a 7-bullet plain `<ul>` under the bold "What we do" label, no links at all.
- AFTER (`src/pages/about.astro`): the 7 bullets are **7 `.group-card` cards** in the
  site's existing `.group-grid` (2 columns at desktop, 1 column at ≤1199px), words
  VERBATIM, each service name linked to its page (14 links total):
  Emergency water removal → /water-removal/; Water mitigation and structural drying →
  /drying/; Sewage backup cleanup → /sewage-cleanup/; Flood and storm cleanup →
  /flood-cleanup/; "Leak damage from AC units, burst pipes, water heaters, appliances
  and slab leaks" keeps its full sentence with all five names linked inline
  (/ac-leak/, /burst-pipe/, /water-heater-leak/, /appliance-leak/, /slab-leak/);
  "Wet floors and cabinets" → floors /floors/, cabinets /cabinets/; "Homes, condos,
  mobile homes, vacation rentals and businesses" → condos /condo-leak/, mobile homes
  /mobile-home/, businesses /commercial/ — "Homes" and "vacation rentals" have no page,
  so those words stay plain inside their card. The "What we do" bold label stays above
  the grid; the about-work figure above it is untouched. No new headings (H3 count
  unchanged — the cards carry `<p>`, not `<h3>`). CSS: `.group-card p { margin-bottom: 0; }`
  so the single paragraph sits tight in the card (base `p` carries 20px bottom margin).
- Viewed: about cards @1440 (clean 2-column grid, green service links, multi-service
  card with 5 inline links) and @390 (single column). Reads proper and linked.
- Verifier: `qa/verify-about.py` updated — bullet-list count 3 → 2, "what-we-do cards
  present (7)" + exact card-link check, body-links expectation now breadcrumb Home +
  the 14 service links (the only body links on the page).

## 8. E — About Areas table: "Local page" column CUT (owner order ~12:55 PKT, confirmed ~12:59 PKT)

- His words: "Area Local page ya word table sye cut krdo about us sye" + the
  clarification "Abye just ya row cut hogyea local page ur koi cheez nahi" — cut ONLY
  the Local page column, NOTHING else.
- INTERPRETATION (recorded as ordered): remove the "Local page" header + its 7 values
  from the About page's "Lee County Water Damage Restoration: Areas We Serve" table;
  touch nothing else in that table — not the Area column, not the rows, not the section
  heading. If he meant something else he will correct it.
- AFTER (`src/pages/about.astro`): the table is ONE column ("Area") with the same 7 rows
  (Fort Myers, Cape Coral, Lehigh Acres, North Fort Myers, Fort Myers Beach, Estero,
  Bonita Springs). The "Local page" values just repeated the area names as plain text —
  redundant, now gone. Section heading, intro + closing paragraphs untouched.
- Viewed: about areas table @1440 — single clean "Area" column, 7 rows.
- Verifier: `qa/verify-about.py` updated — areas-table check now expects the 7
  single-column rows + a "Local page header + values GONE" check; the word-diff
  excludes the cut column's tokens (header "Local page" + 7 values) from the paste
  side. CAUGHT DURING VERIFICATION (own catch): the first exclusion subtracted only
  the 7 values and missed the header row's own "Local page" tokens — the word-diff
  reported MULTISET removed {'page': 1, 'local': 1}; adding "Local page" to the
  exclusion fixed it.

## 9. F — Mobile header Call button (owner order ~12:56 PKT)

- His words: "Jhaa 3 lines hye mobile pr menu kye sth chota sa call popup button lago
  andr number embed krdnea" — where the 3 lines are, on mobile put a small call button
  next to the menu, with the number embedded inside it.
- BEFORE: at ≤1199px the header showed only the brand + hamburger (`.main-nav` and the
  desktop `.header-call` pill hidden). Measured free space for a button: 9px at 390px,
  0px at 320px — the brand (277px at 390, 228px at 320) left NO room; the brand had to
  give way.
- AFTER (`src/layouts/Layout.astro` + `src/styles/global.css`): a small mint button
  `<a class="btn-call btn-call--sm header-call--mobile" href="tel:+12393563708">239-356-3708</a>`
  sits between the brand and the hamburger at ≤1199px (hidden at desktop). Digits only,
  no icon — the number must fit at 320px. 14px, padding 10px 12px, min-height 44px
  (tap target ≥44px); at ≤360px it drops to 13px / 10px padding so the wordmark keeps
  2 lines at 320px. It is pushed right by its own `margin-left: auto` so button +
  hamburger sit grouped at the right (the toggle's base `margin-left: auto` is
  neutralised at ≤1199px). To make room, the mobile brand compacts at ≤640px: logo
  mark + tagline hidden, wordmark wraps to 2 lines, and the `<br>` between name and
  tagline hides too (with the tagline `display:none` it left a 34px phantom line box —
  the parent span inherits the body's 1.7 line-height; the same strut sets the brand
  box to 68px at every width, inside the 80px header — harmless, header stays 80px).
- AFTER (measured): @768 brand 285px, button 128×44, toggle 48, scrollW 768;
  @390 brand 174px, button 128×44, toggle 48, scrollW 390; @320 brand 113px
  ("Fort Myers" / "Water Damage", 2 lines), button 119×44, toggle 48, scrollW 320.
  Button text "239-356-3708", href tel:+12393563708, on every page ≤1199px.
- Viewed: mobile header @768/@390/@320 — brand (2 lines) + green number button +
  hamburger in one row, no overflow, number legible. Reads clean.
- Verifier: `qa/verify-header.py` gained a "mobile header Call button present (small,
  number embedded, tel link)" check. The button's class is distinct from the desktop
  pill, so the desktop-pill check still matches only the desktop pill.

## 10. G — Cut the line below the breadcrumbs and above the H1, sitewide (owner order ~12:57 PKT)

- His words: "Breadcrumbs kye nechye ur h1 kye uppper wali line all over site cut krdo" + "Please".
- IDENTIFICATION (screenshot + DOM first, as briefed): the mint bar (`.eyebrow::before`,
  the 28px line) was ALREADY removed globally in commit 73291ac — so the line he still
  sees is the **eyebrow TEXT line itself** (`<p class="eyebrow">`, e.g. "EMERGENCY WATER
  REMOVAL IN FORT MYERS"), which sits between the breadcrumb `<p>` and the `<h1>` in
  every hero. Verified by DOM order (breadcrumb | eyebrow | H1 | lede | hero-cta) and by
  the before screenshot (water-removal hero @1440: breadcrumb, then the mint eyebrow
  line, then the H1).
- AFTER (`qa/cut-eyebrow.py`, all 34 `src/pages/*.astro`): exactly one
  `<p class="eyebrow">...</p>` line removed per page, including the homepage eyebrow
  ("Fort Myers, FL · Lee County") — same line, same order. Hero order is now
  breadcrumb | H1 | lede | hero-cta on all 34 pages. This is an OWNER-AUTHORIZED content
  removal (same class as the contact H1 digit removal — it overrides paste verbatim).
  Cut texts recorded in `qa/eyebrow-map.json` (34 entries, e.g. water-removal
  "Emergency water removal in Fort Myers", about "About Fort Myers Water Damage
  Restoration Pros", privacy-policy "Privacy Policy", terms "Terms of Use",
  disclaimer "Disclaimer", cost "Water damage restoration estimate in Fort Myers").
  The now-dead `.eyebrow` CSS rule is left in place (zero visual effect, preserves the
  mint-bar-removal history comment).
- Viewed: water-removal hero @1440 + @390 after — breadcrumb flows straight into the
  H1, no line between. Reads clean.
- Verifier (TWO rounds, own catches): the word-diff must exclude the removed eyebrow
  (chrome exclusion, same pattern as the breadcrumb exclusions) — `qa/add-eyebrow-exclusion.py`
  added `expected -= Counter(tokens(eyebrow))` to all 34 page verifiers. That first
  version OVER-subtracted: it zeroed words the rendered page still carries elsewhere
  (homepage "fl" — the H1 still has it; disclaimer "disclaimer" — the H1 + breadcrumb
  still have it), so the word-diff reported them as SET-inserted. Fixed with
  `qa/fix-eyebrow-exclusion.py`: the exclusion is now a FLOORED subtraction, applied
  after the page tokens are known — subtract the eyebrow's tokens, but never drop a
  word to zero while the rendered page still has it. All 34 verifiers pass with it.

## 11. H — Header "Areas" menu: plain link, no area list (owner order ~13:01 PKT)

- His words: "Menu ma areas walye word pr link dye all service area ko na kye wo menu
  kye andr likh" — in the menu, put a LINK on the word "Areas" to all service areas;
  do NOT write the areas inside the menu.
- AFTER (`src/layouts/Layout.astro`): desktop nav "Areas" is a plain link
  `<li><a href="/areas/">Areas</a></li>` (was a dropdown button + 7-link list); the
  mobile menu keeps the word as a link inside its heading —
  `<h3><a href="/areas/">Areas</a></h3>` with NO `<ul>` under it. The `AREAS` array is
  now used ONLY by the footer (its 7 area links stay — he said menu only). The mobile
  "Areas" link is styled as a section label (15px uppercase mint, like Services/Company)
  via `.mobile-menu h3 a`, while the `.mobile-menu a` rules still give it a 44px tap
  target; keeping the `<h3>` keeps the chrome H3 count at 8 (no verifier H3 churn).
  Services dropdown (10) untouched; footer untouched.
- AFTER (measured): desktop nav Services ▾ / Areas / About / Resources ▾ / Contact,
  2 dropdowns; mobile menu labels Services / Areas / Company with the Areas link
  present and no list under it; mobile call button hidden @1440.
- Viewed: desktop header @1440 (Areas plain, no ▾), mobile menu @390/@320 (AREAS label,
  then RESOURCES directly — no area list).
- Verifier: `qa/verify-header.py` updated — dropdowns 3 → 2, Areas-dropdown check
  replaced by "Areas is a plain link" + "no area link in desktop/mobile nav" checks
  (6 area hrefs absent from nav; /areas/ itself present as the link), mobile Areas
  check replaced by single-link + no-`<ul>` checks, top-level order expectation fixed
  ('Areas' → 'areas': the order regex captures the link slug, lowercase). Footer
  checks unchanged (footer sha256 still gated, still byte-identical).

## 1. Hero — what he saw (BEFORE, live-measured, local preview :8901 = live build 812fe88)

| Page | 1919 | 1440 | 768 | 390 | 320 |
|---|---|---|---|---|---|
| home img | 495×371 | 495×371 | — | 342×257 | 272×204 |
| water-removal img | 495×371 | 495×371 | — | 342×257 | 272×204 |
| bonita-springs img | 495×371 | 495×371 | — | 342×257 | 272×204 |
| text track @1440 | 581px | 581px | — | — | — |
| hero height home | 780px | 780px | — | 1135px | 1276px |
| image share of hero width | 0.258 | 0.344 | — | 0.877 | 0.85 |

The image was 495px wide against a 581px text track — nearly half the hero, ~371px tall,
as tall as the whole H1 + lede + button block. On mobile it ran 342px wide (88% of the
hero) and the hero ran 1135–1469px tall; at 320px even the Call button sat below the fold
on all three pages. Viewed at 1440 + 390: the desktop hero read image-heavy, not text-led.

## 2. Hero — the fix + AFTER

- `.hero-inner`: `1.08fr 0.92fr, gap 56px` → **`1.32fr 0.68fr, gap 64px`**. Text track
  581px → **705px**; image track 495px → **363px** (4:3 kept, 363×272).
- `.hero-photo { max-width: 400px; }` (guard; the 363px track binds first at desktop).
- Stacked range ≤1199px: `.hero-photo { max-width: 560px; margin-inline: auto; }` — the
  image is centred, never full-width on tablets. NOTE (verified): `margin-inline: auto`
  on the grid item disables stretch, so the figure shrink-wraps to the image's natural
  width clamped by the cap — the homepage hero (495px natural) renders 497×373 at 768px,
  never upscaled past its native size; wider images hit the 560px cap. Both read modest.
- ≤640px: `.hero-photo { max-width: 300px; }` (centred). ≤360px: `max-width: 240px`.
- Hero height home 780px → **746px** (text-led, shorter); bonita-springs 930px → **834px**;
  bonita H1 403px tall → **336px** (fewer lines on the wider text track).
- Image share of hero width: 0.344 → **0.252** @1440, 0.258 → **0.189** @1919.
  Mobile 390: 342×257 → **300×225 centred**; 320: 272×204 → **240×180 centred**.
- Call button, "Answered 24/7" badge, breadcrumb, hero-note, eyebrow all untouched; H1
  still exactly 1 per page; `.hero` class + section structure intact (the floating call
  pill's IntersectionObserver still hides the pill while the hero is visible — the
  bonita-springs probe shows floatCall [0,0] at page top, i.e. hidden as designed).
- Viewed: hero home @1440 (text dominates, image a modest 363×272 on the right),
  @768 (H1 + lede + button fill the first screen, image below, centred),
  @390 (same — first screen is all text + button). Reads side-by-side text-led at
  desktop, modest everywhere else.

## 3. Footer — what he saw (BEFORE, live-measured)

- All four first-h3s shared one y (headings were baseline-aligned), BUT:
  - Brand h3 wraps to 2 lines in its 280px column (34px tall) while the other three h3s
    are 1 line (17px) — so the brand paragraph started **17px lower** than the Services
    list. Measured: brandH3 280×34 vs svcH3 298×17, brand <p> y +17 vs Services <ul> y.
  - Column widths 280 / 298 / 186 / 224 — the Company + Areas column (14 links) was
    squeezed to 186px; the Services column (298px) ran its 17 links in two CSS columns
    of only ~133px each, so EVERY long label wrapped to 2–3 lines ("Water damage / in
    vacant / homes" ran 3 lines). A dense wall of wrapped text.
  - Footer 871px tall, driven by the Services list (676px). Brand + Emergency Line
    columns held only ~300px of content each — ~400px of void under them.
  - Footer Call button measured 219px wide against a 224px column — inside, but by 5px.
- Viewed at 1440: ragged wrapped Services wall, brand paragraph starting low, big empty
  space under two columns — the "koi alignment hi nahi" he saw.

## 4. Footer — the fix + AFTER

- Grid `1.5fr 1fr 1fr 1.2fr` → **`1.35fr 1.55fr 0.95fr 1.15fr`** (columns 267 / 306 /
  188 / 227px @1440). Brand column wide enough for its heading to wrap to exactly
  2 lines; Services column wider (sub-columns ~135px); Company column keeps room for
  "First-Hour Checklist"; Emergency column fits its button.
- `.footer-inner > div > h3:first-child { min-height: 34px; }` — every column's first
  heading gets a two-line box, so all first content starts at the same y. (First
  iteration used a narrower brand column: the brand heading ran 3 lines and the
  paragraph still started 17px low — rebalanced the grid instead of raising the
  min-height, so the gap under one-line headings stays tight.)
- Services list: `column-gap 32px → 36px`; links `17px → 16px`.
- REAL fix found by measurement (round 2): the Services list stayed 676px tall after
  the font change, because every `li` was 68px — the line box was set by the STRUT
  (body 20px × 1.7 = 34px inherited line-height), not by the 24px line-height on the
  `<a>`. Added **`.site-footer li { font-size: 16px; line-height: 1.45; }`** — the strut
  is now 23px, each two-line item ~54px. Services list 676px → **499px**.
- `.site-footer .btn-call { font-size: 19px; padding: 14px 22px; min-height: 52px; }`
  (measured 224×57, inside its 227px column).
- Padding `56px 24px 32px` → `48px 24px 28px`.
- AFTER (measured @1440): footer **871px → 702px**; Services list 676px → **499px**;
  all four first-h3s at the same y (15091) with 34px boxes; brand <p> and Services <ul>
  start at the EXACT same y (15139); Services split 9/8 balanced, both sub-columns end
  together; Company + Areas ends together; button inside its column. Tablet 768: footer
  1603px → 1289px (2×2 rows aligned). Mobile 390: 2276px → 2012px, single-column
  Services list with every label on ONE line. 320: 2368px → 2104px.
- Viewed: footer home @1440 (headings on one baseline, lists aligned, button inside),
  @390 (clean stacked footer, all labels one line). All 34 footer links + NAP exactly
  once untouched (footer HTML byte-identical — header verifier gates its sha256).

## 5. Body images — what he saw (BEFORE) + fix + AFTER

- BEFORE: every body figure displayed at the full content width — **1132px wide** at
  1440px (home crew-work 1132×632, drying 1132×638, leak-damage 1132×638,
  flood-storm 1132×541; water-removal figures 1132×638; bonita-springs river
  **1132×817**). Full-bleed giants dominating each section — the "itni lamba length ur
  width" he saw.
- Fix: **`.figure { max-width: 760px; margin: 0 auto 32px; }`** — figures are capped at
  760px and centred in the content column; aspect ratios kept; no file, alt or caption
  changed. (`.figure--side` is unused by every page — grep confirms 0 uses — so no
  side-figure regression is possible. The map `.map-wrap` is not a figure and is
  untouched.)
- AFTER (measured): home figures **760×425 / 760×428 / 760×429 / 760×364**, centred
  (x=340 @1440, x=580 @1919); water-removal 760×428; bonita-springs river 760×549,
  services 760×391. At 768 the figures are 720px (content width, under the cap);
  at 390/320 they stay full content width (342/272px) — already modest, unchanged.
- Viewed: home figure @1440 in context — a 760px photo under the H2, supporting the
  text, the text column wider than the image. Reads set and modest.

## 6. Verification

- Build: exit 0, 34 pages (rebuilt after every CSS iteration; final build after the
  ≤360px button + `<br>` tweaks).
- Verifiers: **35/35 PASS** (all 34 page verifiers + verify-header.py), FAILURES: none,
  word-diff 0 everywhere. A–C were CSS-only (no words touched); D–H carry the documented
  owner-authorized changes (D links, E column cut, G eyebrow cut, H menu link) with
  matching verifier updates — including two own-catch fixes during verification (the
  floored eyebrow exclusion; the E "Local page" header tokens) and one em dash in a
  Layout HTML comment that tripped the 0-dashes gate on all 34 pages (replaced with a
  hyphen; the dash lived in a comment preserved into dist).
- Overflow sweep (`qa/overflow-sweep.py`, :8901 preview, all 34 pages × 1440/390/320):
  **FINAL — 102 checks, scrollWidth == viewport on ALL 102 (0 page overflow),
  40 table-width flags, all of them TABLE elements wider than the viewport at 390/320
  inside `.table-wrap { overflow-x: auto; }` — by design (swipeable), pre-existing,
  no table CSS touched in this round.** Settled per-table measurements confirm the
  flags are real table widths, not transients: estero table 384px at 320 AND 390 with
  fonts loaded; water-removal tables 289/360/523 at 320; home 477/279/529 at 320 —
  while scrollW stays == viewport because the wrapper clips them. Three sweep runs
  (300ms settle, 900ms settle, `document.fonts.ready` + 300ms) returned IDENTICAL
  flags and widths — stable, not font-loading transients. Two alternative causes were
  tested and ruled out: fonts (table is 270px on bonita both before and after fonts
  load) and unstyled rendering (CSS-blocked table is 304px, not 384px). The one
  first-run anomaly — bonita flagged at 384px once — never reproduced in any later run
  (settled: 270px in a 272px wrapper at 320px, verified in-loop with the sweep's own
  iteration method) and is recorded as a transient mid-load measurement.
- Established probe (bonita-springs, own :8912 server): 1440 scrollW 1440, wide [];
  H1 705×336; tap targets headerCall 186×48, heroCall 277×56, closingCall 277×56 (all
  ≥44px); floatCall [0,0] (hidden while hero visible, as designed); 390 scrollW 390,
  wide []; menu opens: True; 320 scrollW 320, tableWidths [270] (settled — the table
  fits its 272px content width).
- Screenshots viewed by the coordinator: hero home @1440/768/390, footer home
  @1440/390, body figure home @1440 (A–C); water-removal hero @1440/@390 before + after
  (G); about cards @1440/@390 + areas table @1440 (D, E); mobile header @768/@390/@320
  + mobile menu @390/@320 (F, H); desktop header @1440 (H). All read best-ever per the
  owner's bar. The one iteration the screenshots forced: at 320px the wordmark stacked
  to 3 lines ("Fort Myers / Water / Damage") with the 128px button — the button was
  shrunk to 13px/119px at ≤360px, after which the wordmark holds 2 lines.

## Files

- `src/styles/global.css` — A–C (CSS-only) + F/H CSS (mobile call button, compact
  mobile brand, mobile Areas label link, group-card paragraph reset).
- `src/layouts/Layout.astro` — F (mobile header Call button) + H (Areas plain link,
  desktop + mobile).
- `src/pages/about.astro` — D (What-we-do cards) + E (Areas table single column).
- `src/pages/*.astro` (all 34) — G (eyebrow line removed, one per page).
- `qa/verify-about.py`, `qa/verify-header.py` — D/E/F/H expectation updates.
- `qa/verify-*.py` (all 34 page verifiers) — G floored eyebrow exclusion.
- `qa/cut-eyebrow.py`, `qa/eyebrow-map.json`, `qa/add-eyebrow-exclusion.py`,
  `qa/fix-eyebrow-exclusion.py` — G cut + verifier-exclusion tooling.
- `qa/hero-measure.py`, `qa/design-measure.py`, `qa/overflow-sweep.py` — measurement
  scripts (preview :8901).
- `qa/shots-before-dg.py`, `qa/shots-after-dg.py` — D–H before/after screenshots +
  measurements.
- `qa/hero-before/`, `qa/hero-after/`, `qa/design-before/`, `qa/design-after/`,
  `qa/design-after2/` — A–C measurements + screenshots.
- `qa/design-before-dg/`, `qa/design-after-dg/` — D–H before/after screenshots.
- `qa/hero-preview.log`, `qa/probe-server-8912.log` — preview server logs.
