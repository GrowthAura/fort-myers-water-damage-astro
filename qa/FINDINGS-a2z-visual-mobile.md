# FINDINGS — A-to-Z Visual Review: Mobile (390px + 320px)

- **Repo:** `~/workspace/fort-myers-astro`, HEAD `9780c0a`
- **Preview server:** `http://127.0.0.1:8901` (home 200 verified at task start; no server started/stopped by this review)
- **Shots reviewed:** all 34 `qa/a2z-shots/<slug>-390-full.png` (full-page, 390 wide @2x DPR) + all 34 `qa/a2z-shots/<slug>-320-top.png` (viewport header+hero, 320 wide @2x DPR), shot 2026-11-30 per `qa/a2z-shots/MANIFEST.md` (34/34 pages × 3 shots). Full-page shots were too tall for direct reading (home 780×54726 px), so each was downscaled to 390 wide and split into 2 halves (`/tmp/a2z-slices/<slug>-p1.png`, `<slug>-p2.png`); all 68 halves were viewed by eye.
- **Measurements:** Playwright bundled Chromium via the Arizona venv (`~/workspace/arizona-slab-leak-cleanup/qa/batch5/venv/bin/python`), `document.fonts.ready` + dwell, TMPDIR `qa/tmp-chrome`. Full DOM sweep `/tmp/a2z-measure.json` (all 34 pages @390 and @320: scrollWidth, header boxes, hero image box, badge, tables, wide elements, body links) + menu/header script `/tmp/a2z_menu.py` → `/tmp/a2z-menu.json`.
- **Reviewer:** mobile visual reviewer, read-only. Nothing edited, nothing committed.

## Verdict summary

- **33 of 34 pages: PASS.** Header, stacked hero, body, images, tables, FAQ, footer all clean on every one of them.
- **1 page: DEFECT (minor)** — cast-iron-pipe: FAQ section has no H2 heading.
- **1 sitewide defect (major)** — the floating sticky "Call 239-356-3708 24/7" pill sits ON TOP of the open mobile menu and covers the "How It Works" Resources link.
- **1 cosmetic note (minor)** — the hamburger icon does not change to an X/close icon while the menu is open.
- **No blockers.** No page-level horizontal overflow anywhere, no blank/empty sections, no empty cards, no overflowing images, no footer overlap on any page.

## Defect list

### D1 — MAJOR (sitewide, mobile menu): sticky call pill covers the open menu's "How It Works" link
- **Pages:** every page (verified on home + /water-removal/).
- **Evidence:** `qa/a2z-shots/menu-open-home-390.png` and `qa/a2z-shots/menu-open-water-removal-390.png` (both frames identical — the open menu covers the viewport identically on both pages). At the bottom of the frame the fixed green "Call 239-356-3708 24/7" pill floats over the menu and covers the first Resources item: only "How It W…" is visible to the left of the pill, the rest of the link text is hidden behind it.
- **Why it matters:** the menu is taller than the viewport (17 links; last item y=1133 at an 844px viewport), so the user scrolls the menu while the pill stays fixed — whichever row passes under the pill is obscured while it is there. The link's left portion stays tappable, but its text is hidden. The menu should sit above the floating CTA (or the CTA should hide while the menu is open).
- **Fix suggestion:** raise `#mobile-menu` z-index above the sticky call button, or hide the floating call pill while the menu is open.

### D2 — MINOR (cast-iron-pipe): FAQ section has no H2 heading
- **Page:** `/cast-iron-pipe/`
- **Evidence:** `cast-iron-pipe-390-full.png` (slice `cast-iron-pipe-p2.png`, FAQ section near the bottom). The 12 FAQ cards (all answers visible) start directly after the "Cast Iron Drain Stacks in Condo Buildings" paragraph with no section heading — every other FAQ page has one ("Frequently Asked Questions", "Common Questions About …", or "FAQ").
- **Source confirmation (read-only grep of dist):** the only "Questions" H2 in the file is "Questions to Ask Your Plumber After the Camera Inspection" (a body section); `id="faq"` exists with 12 `.faq-item`s.
- **Fix suggestion:** add the FAQ H2 (matching the other service pages) above the FAQ list.

### D3 — MINOR (sitewide, cosmetic): hamburger stays 3 lines when the menu is open
- **Pages:** every page (verified on home + /water-removal/).
- **Evidence:** `menu-open-home-390.png`, `menu-open-water-removal-390.png` — the toggle still shows 3 horizontal lines while the menu is open; `aria-expanded` does flip to `true` and the menu closes cleanly on a second tap, so this is cosmetic only.
- **Fix suggestion:** swap the toggle to an X/close icon while `aria-expanded="true"`.

## Mobile menu — interactive check (home + /water-removal/ at 390)

Captured fresh with Playwright (fonts.ready + dwell): `qa/a2z-shots/menu-open-home-390.png`, `qa/a2z-shots/menu-open-water-removal-390.png`.

| Check | Result |
|---|---|
| Services lists exactly 10 | ✅ 10 items, in order: Emergency water removal, Drying and dehumidification, Sewage backup cleanup, Burst pipe water damage, Flood and storm cleanup, Slab leak water damage, AC leak water damage, Ceiling leak water damage, Water heater leak cleanup, Appliance leak water damage |
| Areas is a plain link (not a list) | ✅ "AREAS" heading is a single link to `/areas/` |
| Resources lists 4 | ✅ How It Works, Cost Guide, Insurance Claims, First-Hour Checklist |
| Company present | ✅ About, Contact, FAQ (plus a "Call 239-356-3708" button, 44px tall) |
| All items tappable (≥44px) | ✅ every one of the 17 links measures 53px tall × 342px wide |
| Menu closes cleanly | ✅ second tap: `display:none`, `aria-expanded="false"`, menu height 0, on both pages |
| Menu content obscured | ❌ **D1 above** — sticky call pill covers the "How It Works" row |
| Toggle icon changes on open | ❌ **D3 above** — still 3 lines |

## Measured facts (all 34 pages)

- **Header, one clean row at 390 and 320, no overflow.** @390: header 81px tall; brand 174×68 at x=12 ("Fort Myers Water Damage" wraps to 2 lines); call pill 128×44 at x=194; hamburger 48×48 at x=330. @320: brand 113×68 at x=12; call pill 119×44 at x=133; hamburger 48×48 at x=260. Call pill and hamburger are both ≥44px tall at both widths. Number "239-356-3708" legible in every 320-top shot.
- **No page-level horizontal overflow anywhere.** `scrollWidth == clientWidth` on all 34 pages at 390 AND at 320.
- **Stacked hero, exact spec on every page.** Hero image 300×225 at x=45 (centred, 45px margins each side) at 390 on all 34 pages; 240×180 at x=40 at 320. Text first, Call button visible, "Answered 24/7" badge present on all 34 pages (measured `badge: true` on every page). Breadcrumb flows straight into the H1 — no eyebrow line on any page. No text clipped at 320 in any 320-top shot (longest cases checked: condo-leak breadcrumb/H1, north-fort-myers "Manufactured", estero "Communities", flood-cleanup "Caloosahatchee" — all wrap cleanly).
- **Tables are swipeable by design — the "clipped 3rd column" seen in the static shots is NOT a defect.** Every table on the site sits in a `.table-wrap` with `overflow-x: auto` (verified per table in `/tmp/a2z-measure.json`). In a full-page screenshot the wrapper shows its unscrolled state, so wide 3-column tables show their 3rd column cut at the viewport edge; the user swipes to see it. `scrollWidth == viewport` on every page proves nothing escapes the page. Some 3-col tables are narrow enough to fit fully (noted per page below).
- **FAQ answers ALWAYS visible.** 31 pages have an FAQ section; every answer renders as visible text in the screenshots — nothing collapsed. Counts verified by eye: home 8, water-removal 11, drying 10, sewage-cleanup 14, ac-leak 13, ceiling-leak 12, condo-leak 12, cast-iron-pipe 12, vacant-home 9, burst-pipe 10, mobile-home 10, slab-leak 10, flood-cleanup 10, water-heater-leak 10, appliance-leak 10, floors 10, cabinets 10, commercial 10, about 6, contact 5, areas 8, cape-coral 8, lehigh-acres 8, north-fort-myers 8, fort-myers-beach 8, estero 8, bonita-springs 8, first-hour-checklist 10, cost 10, insurance 10, how-it-works 8. Disclaimer, privacy-policy, terms have no FAQ section (correct — legal pages).
- **Footer stacks to one column cleanly on all 34 pages** (brand + NAP, Services, Company, Areas We Serve, Emergency Line, copyright) — no overlap, no truncation.

## Per-page verdicts

| # | Page | Verdict | Notes |
|---|---|---|---|
| 1 | home `/` | **PASS** | Trust strip 4 items; steps 01–04 filled; FAQ 8/8 visible; footer clean. 3-col "Category" table 3rd column clipped in static shot = swipe wrapper (see above). Map embed renders as a black rectangle in this VM's Chromium — environmental, not a defect (see Observations). |
| 2 | water-removal | **PASS** | Trust strip 4; steps 01–05; FAQ 11/11. "What can be saved" + "by source" 3-col tables 3rd column clipped in static shot (swipe wrapper). |
| 3 | drying | **PASS** | Trust strip 4; steps 01–06 + checklist 01–06; FAQ 10/10. "What 'dry' means" 3-col 3rd column clipped (swipe); "Four classes" 3-col fits fully; equipment 2-col fits. |
| 4 | sewage-cleanup | **PASS** | Trust strip 4; steps 01–06 + checklist 01–07; FAQ 14/14. "Sewer or septic?" 3-col 3rd column clipped (swipe); "What can be saved" 2-col fits. |
| 5 | ac-leak | **PASS** | Trust strip 4; steps 01–06 + condo steps 01–05; FAQ 13/13. "What you see vs what is wrong" 3-col 3rd column clipped (swipe); "Where AC leak water goes" 3-col fits. |
| 6 | ceiling-leak | **PASS** | Trust strip 4; steps 01–06 (×2 groups); FAQ 12/12. "Where the stain is" + "Roof leaks" 3-col 3rd column clipped (swipe); "Attic insulation" 3-col fits. |
| 7 | condo-leak | **PASS** | No trust strip. FAQ 12/12, H2 "Questions About Condo Water Damage in Fort Myers". "How water travels" / "Who pays" / "Paper trail" 3-col 3rd column clipped (swipe). "See AC leak / burst pipe / sewage backup" mentions are plain text; the "vacant homes" link on the same page is green/underlined — link-free-page design, not a defect. |
| 8 | cast-iron-pipe | **DEFECT (minor, D2)** | No trust strip. "What the camera shows" + "Repair" 3-col 3rd column clipped (swipe); 2-col fits. FAQ 12/12 answers visible but **no H2 heading** (D2). |
| 9 | vacant-home | **PASS** | Trust strip 2 items. "At a glance" + "Room-by-room" 2-col fit; "Smart devices" 3-col 3rd column clipped (swipe). FAQ 9/9 with H2. "See X" mentions plain text (same pattern as condo-leak). |
| 10 | burst-pipe | **PASS** | Trust strip 2 items. "What kind of pipe" + "Supply line vs drain line" 3-col 3rd column clipped (swipe); "Who does what" 2-col fits. FAQ 10/10 with H2. Green links elsewhere wrap cleanly. |
| 11 | mobile-home | **PASS** | Trust strip 2 items. "Layer" + "What causes" 2-col fit; "Decking" 3-col 3rd column clipped (swipe). FAQ 10/10 with H2. Links: "North Fort Myers" + "Lehigh Acres" green/underlined; "Pine Island" plain — correct, no Pine Island page (link-backlog rule). |
| 12 | slab-leak | **PASS** | No trust strip. All tables fit (2-col + 3-col "Spot repair" fits fully). FAQ 10/10 with H2. Green links wrap cleanly. Final CTA is a text-only block (no H2-style heading) — noted, not a defect. |
| 13 | flood-cleanup | **PASS** | No trust strip. "What gets saved" 2-col fits; "Three ways Lee County homes flood" 3-col 3rd column clipped (swipe). Steps 01–08 filled. FAQ 10/10 with H2. Links green ("burst pipe", "North Fort Myers"). |
| 14 | water-heater-leak | **PASS** | No trust strip. "Where the tank sits" 3-col fits; "Why tank heaters leak" 3-col 3rd column clipped (swipe); "What gets damaged" 2-col fits. Steps 01–07 + 01–06 filled. FAQ 10/10 with H2. Green link "cabinets" inside an FAQ answer. |
| 15 | appliance-leak | **PASS** | No trust strip. Hero image is an illustration (washer + tub) — capped/centred. "Appliance / Where to shut" + "Which appliance leaks" 3-col 3rd column clipped (swipe); "What usually gets saved" 2-col fits. FAQ 10/10 with H2. Links green ("vacant home water damage", "water damage insurance in Florida", "water damaged floors", "water damaged kitchen cabinets", "North Fort Myers, Lehigh Acres"). |
| 16 | floors | **PASS** | No trust strip. "How to tell" 2-col fits; "Floor by floor" 3-col 3rd column clipped (swipe). FAQ 10/10 with H2. Links green ("slab leak water damage", "water damaged kitchen cabinets", "mobile home water damage", "water damage insurance in Florida", "North Fort Myers, Lehigh Acres"). |
| 17 | cabinets | **PASS** | No trust strip. "Cabinet part" 3-col 3rd column clipped (swipe); "Water source" 3-col fits fully. Steps 01–07 filled. FAQ 10/10, H2 "Frequently Asked Questions". Links green ("burst pipe", "flood cleanup", "sewage cleanup", "water damaged floors", "North Fort Myers"). |
| 18 | commercial | **PASS** | No trust strip. "Where the water came from" + "Building" 3-col 3rd column clipped (swipe). Steps 01–06 + 01–08 filled. FAQ 10/10 with H2. Links green ("burst pipe guide", "flood cleanup", "sewage cleanup", "vacant home", and the FAQ Q10 heading "Who handles commercial water damage restoration in Fort Myers?" wraps cleanly). |
| 19 | about | **PASS** | No trust strip. "What we do" — 7 link-cards, all filled (Emergency water removal; Water mitigation and structural drying; Sewage backup cleanup; Flood and storm cleanup; Leak damage from AC units, burst pipes, water heaters, appliances and slab leaks; Wet floors and cabinets; Homes, condos, mobile homes, vacation rentals and businesses) — all green/underlined, wrap cleanly. "What we leave to other trades" 2-col fits; "Areas we serve" 1-col fits. FAQ 6/6, H2 "FAQ". |
| 20 | contact | **PASS** | No trust strip. Hero image is an illustration (house + truck) — capped/centred. "Contact Details" 2-col fits; "Areas Covered" 3-col fits fully. Map embed black in this VM's Chromium (environmental — see Observations). FAQ 5/5, H2 "FAQ". Links green ("service areas", "emergency water removal" inside an FAQ answer). |
| 21 | areas | **PASS** | No trust strip. "Where the home is" 2-col fits; "Service Areas" 3-col 3rd column clipped on the Fort Myers row only (swipe). FAQ 8/8, H2 "FAQ". Links green ("Cape Coral", "Lehigh Acres" in FAQ answer 1; "first-hour checklist", "commercial page", "how it works", "insurance page" in "What to Expect"). |
| 22 | cape-coral | **PASS** | No trust strip. "Which water is it" + "ZIP Codes" 3-col 3rd column clipped (swipe). FAQ 8/8, H2 "FAQ". Links green ("first-hour checklist" wraps across 2 lines cleanly; "cast iron pipes" in FAQ Q3; "insurance page"). |
| 23 | lehigh-acres | **PASS** | No trust strip. Hero image is an illustration (well tank + pipes) — capped/centred. "What leaked" 3-col fits fully. FAQ 8/8, H2 "FAQ". Links green ("first-hour checklist" wraps 2 lines; "Cape Coral" in FAQ Q8 heading; "insurance page"). |
| 24 | north-fort-myers | **PASS** | No trust strip. Hero image is an illustration (torn-up floor) — capped/centred. "Where the water is" 3-col 3rd column clipped (swipe). FAQ 8/8, H2 "FAQ". Links green ("first-hour checklist", "mobile home" in FAQ Q3). |
| 25 | fort-myers-beach | **PASS** | No trust strip. "Who handles what" 2-col fits. Steps 01–07 filled. FAQ 8/8, H2 "FAQ". Links green ("Bonita Springs", "Cape Coral" in FAQ Q8; "insurance page"). |
| 26 | estero | **PASS** | No trust strip. "Situation" 3-col 3rd column clipped (swipe). FAQ 8/8, H2 "FAQ". Links green ("first-hour checklist" wraps 2 lines; "Cape Coral" in FAQ Q8; "insurance page"). |
| 27 | bonita-springs | **PASS** | No trust strip. Hero image is an illustration (flooded house) — capped/centred. "What the water touched" 2-col fits. FAQ 8/8, H2 "FAQ". Links green ("first-hour checklist" wraps 2 lines; "Estero" in FAQ Q8 heading; "insurance page"). |
| 28 | first-hour-checklist | **PASS** | No trust strip. "Where to look" 3-col fits fully; "By Situation" 3-col 3rd column ("More on it") clipped in static shot (swipe). Steps 01–10 filled. FAQ 10/10, H2 "Frequently Asked Questions". Links green ("structural drying", "cabinets" in an FAQ answer, "insurance and water damage claims"). |
| 29 | cost | **PASS** | No trust strip. "Three Typical Sizes" + "Same Leak, Two Outcomes" 3-col 3rd column clipped (swipe). Question cards 01–08 filled. FAQ 10/10, H2 "Frequently Asked Questions". Links green ("appliance leaks", "water removal", "structural drying", "flood cleanup", "insurance and water damage claims", "water damage restoration in Fort Myers" wrapping 2 lines in FAQ Q10 heading). |
| 30 | insurance | **PASS** | No trust strip. Hero image is an illustration (moisture meter) — capped/centred. "Where the water came from" + "What to hand the adjuster" 3-col 3rd column clipped (swipe). Deadline cards 01–07 filled. FAQ 10/10, H2 "FAQ". Links green ("floors page", "condo leak", "vacant home", "estimate page"). |
| 31 | how-it-works | **PASS** | No trust strip. "9 steps" 3-col 3rd column clipped (swipe); "Dry in place" 3-col fits fully. FAQ 8/8, H2 "FAQ". Links green ("insurance page", "first-hour checklist", "service areas"). |
| 32 | privacy-policy | **PASS** | No trust strip. No FAQ (correct — legal page). No tables. Lede contains the long domain `fortmyerswaterdamagerestoration.us`, which breaks mid-word ("fortmyerswaterdamagerestoration / .us") rather than overflowing. "Related pages: Terms of Use · Disclaimer · Contact" — green underlined links, wrap cleanly. No final dark CTA block before the footer (design difference, not a defect). |
| 33 | terms | **PASS** | No trust strip. No FAQ (correct). No tables. Lede domain breaks mid-word, no overflow. "Related pages: Privacy Policy · Disclaimer · Contact" — green underlined links, wrap cleanly. |
| 34 | disclaimer | **PASS** | No trust strip. No FAQ (correct). No tables. Lede domain breaks mid-word, no overflow. "Related pages: Privacy Policy · Terms of Use · About" + "Contact page" — green underlined links, wrap cleanly. |

## Lower internal links — spot-check (requirement: ≥5 pages)

Checked far beyond the minimum. Green underlined links that wrap cleanly across lines were seen on: privacy-policy, terms, disclaimer, cape-coral, bonita-springs, lehigh-acres, north-fort-myers, estero, fort-myers-beach, areas, about, contact, cost, insurance, how-it-works, first-hour-checklist, floors, cabinets, commercial, appliance-leak, water-heater-leak, flood-cleanup, mobile-home, burst-pipe, condo-leak, vacant-home, slab-leak. No broken wrapping, no link running off the edge, no unstyled link where a green link was expected. Plain-text "See X" mentions on condo-leak / vacant-home / burst-pipe and the plain "Pine Island" on mobile-home are the link-free-page design (target has no page yet) — not defects.

## Observations (not defects)

- **Home + contact map embeds render as a black rectangle in this VM's Chromium — environmental, not a site defect.** The iframe is correctly implemented (`https://www.google.com/maps?q=3560+Work+Dr,+Fort+Myers,+FL+33916&output=embed`, `loading="lazy"`, with a visible "Open in Google Maps" fallback link). Re-verified with a real viewport scroll + 2.5s and 4s dwell: still black. Cause proven: Chromium in this VM gets `net::ERR_TUNNEL_CONNECTION_FAILED` for google.com/maps, while curl from the same VM reaches google.com (200) and the embed URL (301) — the browser's proxy blocks Google. On a real phone/network the map should load. Re-verify on a real device before treating it as a defect. Evidence: `home-map-390.png` (fresh viewport shot, `/tmp/a2z-slices/home-map-390.png`), `contact-p1.png` (same black box below "Contact Details").
- **Trust strip on only 9/34 pages** — home, water-removal, drying, sewage-cleanup, ac-leak, ceiling-leak (4 items each) and burst-pipe, mobile-home, vacant-home (2 items each). Absent on the other 25 pages. Per-page design difference; not flagged as a defect.
- **Hero images are a mix of photos and illustrations** (illustrations on appliance-leak, lehigh-acres, contact, bonita-springs, insurance, north-fort-myers hero, floors "How Wet Floors Are Dried" image, and several body images). Content choice, not a layout defect — every image is capped/centred and fits its slot.
- **Decorative `hero-rings` SVG extends past the right edge** (measured left 140, right 530 at 390) — clipped by overflow, `scrollWidth` stays == viewport on every page; not a defect.
- **Menu-open screenshots on home and water-removal are byte-identical** (sha256 `ead19244…`) — expected: the open menu covers the viewport identically on both pages.
- **Privacy/terms/disclaimer have no final dark CTA block** before the footer (other pages do). Design difference, not a defect.
