# FINDINGS — A-to-Z QA (Fort Myers Astro rebuild)

**Date:** 2026-11-30
**HEAD audited:** `9780c0a` (design round A–H + people-fix waves 1+2 + internal links, all local; live site still the old build `812fe88`)
**Order:** owner's 2026-11-30 ~13:00 PKT — "Baqki yaar proper site a to z krkye bhej" (the post-push A-to-Z QA ordered 05:39 PKT: design, UI/UX, sections, colour scheme, text size, schema, technical). Run against the LOCAL finished build; the push still waits on his word + token, and a live QA comes after he orders the push.
**Method:** READ-ONLY. Five sub-checks, each independent: (1) people-photos re-verification — all 104 images viewed at 100% by eye; (2) technical — all 35 verifiers re-run fresh + overflow sweep + schema spot-checks; (3) screenshot shoot — 34 pages × 3 shots (1440 full, 390 full, 320 top), 102 files, zero incomplete; (4) desktop visual review — all 34 desktop full-page shots viewed; (5) mobile visual review — all 34 mobile full-page + 34 320-top shots viewed + interactive menu captures. Parent (coordinator) adjudicated every claimed defect against source/paste/HTML before accepting it — two reviewer claims were overturned (see §6).
**Sub-findings:** `qa/FINDINGS-a2z-people-recheck.md`, `qa/FINDINGS-a2z-technical.md`, `qa/FINDINGS-a2z-visual-desktop.md`, `qa/FINDINGS-a2z-visual-mobile.md`; shots + manifest in `qa/a2z-shots/`.
**Review pack:** `~/workspace/your_files/fort-myers-a-to-z-review-pack.pdf` — 136 pages: every page's desktop full-page (1 page each) + mobile full-page in 3 labelled slices each.

## Verdict

**NOT READY to push as-is — 1 blocker + 1 major.** Everything else passes. The blocker is one missed people photo (`slab-leak-signs.jpg`, a gloved hand — the original audit wrongly called it clean). The major is the sticky call pill covering the open mobile menu's "How It Works" link. Both are small, targeted fixes; nothing structural is wrong. All 35 verifiers pass, word-diff 0, no page overflow, no dead links, no empty sections or cards anywhere.

## §1 Defect list (adjudicated)

### BLOCKER
- **P1 — `slab-leak-signs.jpg` shows a gloved hand — page `/slab-leak/`.** A black-gloved hand grips the bottom of the digital moisture meter (reading 006%), visible along the bottom edge, cut off by the frame. Found by the independent re-verification (its 3x/4x enlarged crops), CONFIRMED by the coordinator's own 3x crop: a distinct gloved-hand form (thumb lobe + finger mass, glove fabric creases), separate from the meter's grey casing. The live alt text independently describes exactly this ("A gloved hand holding a digital moisture meter…"). The original audit (commit 115f381) wrongly counted this file clean ("the crop shows the meter alone") — the hand IS in the crop, at the bottom edge. Any part of a person counts under the owner's absolute rule, so this is a blocker: replace or re-crop with no hand visible before the people-free gate can pass. Evidence: `qa/FINDINGS-a2z-people-recheck.md` (§ miss) + `/tmp/slab-signs-br-3x.jpg` (coordinator's 3x crop).

### MAJOR
- **M1 — Sticky call pill covers the open mobile menu (sitewide, mobile).** The fixed "Call 239-356-3708 24/7" pill floats over the open menu and hides the "How It Works" Resources link — only "How It W…" is visible. CONFIRMED by the coordinator's own eyes in `qa/a2z-shots/menu-open-home-390.png` (also in `menu-open-water-removal-390.png`). Everything else in the menu is fine (Services exactly 10, Areas a plain link, Resources 4, all links 53px tall, closes cleanly). Fix: raise the menu's z-index above the pill, or hide the pill while the menu is open.

### MINOR
- **m1 — `/cast-iron-pipe/` FAQ block (12 items) has no section H2.** The only FAQ page with no questions heading. Confirmed in HTML and full-page shots (desktop + mobile). KNOWN-OPEN: the paste had no FAQ H2 and none was built; the owner supplies the wording if wanted.
- **m2 — "Open in Google Maps" link on home nearly invisible: 1.92:1.** Link green `#14532d` on ink `#0a1d15`; `.map-link` (global.css:296) sets no colour. Computed by the coordinator (WCAG ratio 1.92:1), fails 4.5:1. Only readable on hover. Fix: give `.map-link` a light colour.
- **m3 — `/lehigh-acres/` hero + first body figure are the same well-tank scene twice on one page.** Different files, same subject (copper pipes + blue pressure tank + gauge). CONFIRMED by the coordinator's viewed pixels (`lehigh-acres-hero.jpg` vs `lehigh-acres-well.jpg` — different walls/compositions, same scene). Minor content-quality issue.
- **m4 — Trust strip half-empty on burst-pipe, mobile-home, vacant-home (2 items in a 4-column strip, ~60% empty); 25 pages have no strip at all.** KNOWN-OPEN: the pastes had 2 trust items / none; wording must come from the owner.
- **m5 — No sitemap.xml / robots.txt exists at all.** Absent from `dist/`, `public/`, and `astro.config.mjs` (no sitemap integration configured; no sitemap reference in any built HTML). 34 pages have no sitemap for discovery. Needs an owner decision on sitemap shape (standing preference: section-split sitemapindex); not improvised in a read-only QA pass.
- **m6 — Hamburger stays 3 lines when the menu is open (no X/close icon).** Cosmetic; `aria-expanded` flips correctly and closing works. Confirmed in the menu-open shots.

## §2 Overturned reviewer claims (NOT defects)

- **D1 (desktop reviewer: "intro call button missing on 18 pages") — OVERTURNED, false positive.** The reviewer counted only separate intro-section buttons (13 pages have one). The other 18 pages have ONE intro paragraph, rendered as the hero lede with the hero-cta directly after — the standing rule's explicit one-paragraph exception ("Pages with ONE intro paragraph: the paragraph goes in the HERO as the lede with hero-cta directly after — that satisfies the rule; NO separate intro section, NO second button"). Coordinator verified in `dist/`: per-page btn-call map — 31 content pages have hero + closing buttons, 13 additionally have a separate intro button, 3 legal pages hero-only by design; region dumps for water-removal/cost show NO intro section exists between hero and first H2 (only wave + trust-strip + first content section). Compliant on all 34 pages.
- **D5 (desktop reviewer: "first-hour-checklist 'More on it' column is plain text, not links") — OVERTURNED, not a defect.** The paste file's own header note (`paste-first-hour-checklist-2026-11-30.md:9`) documents the column as PLAIN TEXT per the standing rule (links only from link annotations — the paste carried none for that column). The page already got its 2 ordered links elsewhere (structural drying → /drying/, cabinets → /cabinets/).

## §3 Cleared as environmental (NOT a site defect)

- **Google Maps iframe renders as an empty dark box on home + contact in headless screenshots.** VM Chromium gets `ERR_TUNNEL_CONNECTION_FAILED` for google.com/maps (curl reaches google.com 200, embed URL 301); the iframes are correctly built with the right embed src (`https://www.google.com/maps?q=3560+Work+Dr,+Fort+Myers,+FL+33916&output=embed`) and a working "Open in Google Maps" fallback link. Map tiles were confirmed rendering LIVE earlier via a real cloud-browser load. Re-verify on a real device after the push.

## §4 Per-area verdicts

- **DESIGN — PASS.** Hero 34/34 (text-led, modest image right, breadcrumb straight into H1, no eyebrow, lede + Call button + "Answered 24/7" badge; home hero is a restoration photo, not flood). Header 34/34 (Services ▾ / Areas plain / About / Resources ▾ / Contact + mint call button, no overflow). Body images 34/34 (capped ~760px, centred, no giants, no broken slots; no figcaptions anywhere — none pasted, not a defect). Footer 34/34 (4 columns aligned, headings on one baseline, 34 links — 31 page + 3 tel: — NAP address exactly once). About verified: 7 group-cards, 14 service links, areas table a single "Area" column (7 rows).
- **UI/UX — PASS except M1.** Call button after every intro 34/34 (see D1 adjudication). Tap targets ≥44px (call pill 128×44 @390 / 119×44 @320; hamburger 48×48; menu links 53px; in-menu Call button 44px). FAQ always open 31/31 (8–14 answers per page, all visible). Mobile menu: Services exactly 10, Areas a plain link, Resources 4, Company present, closes cleanly — except M1 (pill covers "How It Works").
- **SECTIONS — PASS.** No blank/empty sections, no empty cards anywhere on any page at any viewport.
- **COLOUR — PASS except m2.** Computed pairs all ≥4.5:1 (narrowest passing: mint-deep `#15803d` on paper 4.60:1; CTA text 10.05:1; H2 `#14532d` 8.36:1; body 9.45:1). Step numbers 4.42:1 but 44px bold large text — passes the 3:1 large-text bar (note only).
- **TEXT SIZE — PASS.** Body 20px, headings wide, no clipping/overflow at 1440/390/320. `scrollWidth == clientWidth` on all 34 pages at 390 and 320. The long domain in the privacy/terms/disclaimer ledes breaks mid-word rather than overflowing.
- **SCHEMA / TECHNICAL — PASS except m5.** Build exit 0, 34 pages. Verifiers 35/35 exit 0, FAILURES: none, word-diff 0 (re-run fresh). JSON-LD 0 parse errors on all 31 schema pages. FAQ visible == schema on all 31 FAQPage pages. H1 == 1 on all 34 pages. 0 dead internal hrefs; 0 self-links inside `<main>` (the 67 same-page hrefs in full HTML are header/footer chrome + `/#faq` jumps, exempt). Canonicals present and self-referential on all 34. Legal pages (`/privacy-policy/`, `/terms/`, `/disclaimer/`) all carry `noindex, follow`. Overflow sweep: 102 checks, 39 failures — ALL TABLE/THEAD/TR/TBODY inside swipeable `.table-wrap` wrappers, every one with `scrollW == viewport` (zero page-level overflow). Profile holds vs the 40-failure baseline; the single delta is `/north-fort-myers/@390` now passing (its table was 391px, 1px over, now fits) — an improvement.
- **PEOPLE-PHOTOS (independent re-verification) — 1/104, FAIL.** 103 clean, 1 person: `slab-leak-signs.jpg` (P1, blocker — see §1). The re-checker viewed all 104 files at 100% in 13 batches of 8, zoom-checked 4 ambiguous regions, and viewed the 3 `@2x` files too (identical scenes, no person). Borderline PPE adjudications, both CLEAN: `disclaimer-safety.jpg` (empty yellow rubber gloves hanging on hooks — no hand inside) and `privacy-policy-sharing.jpg` (empty orange work gloves on a shelf — no hand inside). Also cleared: `flood-storm` doorway white wash (diffuse light), `terms-hero` dark shapes (trash bins), `fort-myers-beach-hero` under-house shadow (debris) — none a person form.

## §5 Additional observations (recorded, not defects)

- **10 alt-vs-pixel mismatches:** in 10 cases the ledger alt text claims a person the installed pixels do not show (e.g. `about-work.jpg` "two workers", `burst-pipe-hero.jpg` "person in overalls", `bonita-springs-river.jpg` "woman in waders", `areas-areas.jpg` "woman on porch"). All 10 images are CLEAN on pixels; the alts describe the source video/intended scene, not the installed crop. Minor data-quality: alts should describe the installed pixels exactly (wave 2 already applied 51 alts; these 10 are additional). Full table in `qa/FINDINGS-a2z-people-recheck.md`.
- Closing-band H2 on only 11 pages; footer has no links to the 3 legal pages; Terms hero is a flood photo (the HOME-only hero rule, so not flagged).
- `hero.jpg` is shared across 34 pages and `drying.jpg` across 12 (per `src/` grep in the re-check findings) — shared references, not defects.

## §6 What still needs the owner

- P1 fix (replace/re-crop `slab-leak-signs.jpg` with no hand visible) + M1 fix (menu z-index above the pill, or hide the pill while the menu is open) — then a re-verification of those two items.
- m1 wording (cast-iron-pipe FAQ heading), m4 wording (trust strips), m5 sitemap shape decision.
- After those fixes: the live push (his word + token), then the live A-to-Z QA on the pushed site.
