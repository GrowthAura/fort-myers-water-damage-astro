# FINDINGS — Header restructure: Services 10 + Resources 4

Owner-confirmed 2026-11-30 ~05:00 PKT (his tap "Haan, yehi 10 rakh lo").
Local only, nothing pushed/deployed.

## What changed (Layout.astro + global.css only)

Header order is now **Services (10) / Areas (7) / About / Resources (4) / Contact**.

- New `HEADER_SERVICES` array: exactly the 10 owner-confirmed services, in this
  order, with the existing labels — Emergency water removal, Drying and
  dehumidification, Sewage backup cleanup, Burst pipe water damage, Flood and
  storm cleanup, Slab leak water damage, AC leak water damage, Ceiling leak water
  damage, Water heater leak cleanup, Appliance leak water damage. The `SERVICES`
  array keeps all 17 — the footer renders it, and the footer is untouched.
- New `RESOURCES` array: How It Works, Cost Guide, Insurance Claims,
  First-Hour Checklist — in a new header dropdown after About, before Contact
  (same `<button class="nav-top">` pattern as Services/Areas). The old plain
  top-level Cost / Insurance / How It Works links are gone, folded into this
  dropdown.
- Mobile menu: Services (10), Areas (7), Resources (4), Company (About, Contact,
  FAQ). The Resources section label is a `<p class="menu-label">`, NOT an `<h3>`:
  an extra h3 would change the chrome H3 count on every page (verifiers gate
  H3 == 8 chrome). The mobile Company list is `COMPANY` minus the 4 Resources
  links (new `MOBILE_COMPANY` constant) so those 4 links are not listed twice in
  the mobile menu; the footer `COMPANY` array is untouched.
- global.css: `.mobile-menu h3` rule extended to `.mobile-menu h3, .mobile-menu
  .menu-label` with font-weight 700 + line-height 1.12 added. Those two values
  are what the h3 labels already compute from the base h3 rules, so the h3
  rendering is unchanged; the `<p>` label now matches it exactly (proven by
  computed-style comparison, see below).

## The 7 services out of the header menu only

condo-leak, cast-iron-pipe, vacant-home, mobile-home, floors, cabinets,
commercial. They stay live pages, linked from the footer (all 17) + body +
sitemap. They appear NOWHERE in the desktop/mobile nav (gated).

## Verification

- `qa/verify-header.py`: **exit 0, 84 PASS, FAILURES: none.** Gates: desktop
  Services == 10 exact links in order; Resources == 4; Areas == 7; dropdown
  buttons in order; plain top-level links == About then Contact only; top-level
  order Services/Areas/About/Resources/Contact; Cost/Insurance/How-It-Works not
  plain links; phone pill + brand unchanged; mobile Services 10 / Areas 7 /
  Resources 4 / Company 3; mobile has exactly 3 h3 labels, no h3 Resources,
  exactly one `<p class="menu-label">Resources</p>`; the 7 dropped services
  absent from nav, present in footer; footer byte-identical (sha256
  `cf74091040feae2e627821bfac564a8ae70bfbeb18e8814f9f0f614bcb8a0424`, captured
  from dist/index.html BEFORE the Layout edit) on home, cape-coral, contact and
  privacy-policy; footer Services == 17, Company == 7, Areas == 7 on all four;
  address exactly once per page; homepage H3 total == 22, privacy-policy == 8.
- **All 34 page verifiers: exit 0, FAILURES: none — unmodified.** The header
  change altered no page's word-diff, H-counts, FAQ or schema.
- Footer byte-identical proof: footer block sha256 `cf740910...` matches the
  pre-change baseline on home, cape-coral, contact, privacy-policy, terms and
  disclaimer (6 pages sampled).

## Probe (Playwright, bundled Chromium; server :8921, killed by PID)

- Desktop 1440: scrollWidth == viewport (no overflow). Services dropdown opens
  on hover, 10 links 278x47 each (min height 47). Resources dropdown opens on
  hover, 4 links 278x47 each (min height 47). Nav-top buttons 95x48 / 75x48 /
  111x48 (all >= 44px).
- Mobile 390: scrollWidth == viewport. Menu opens. All 25 mobile-menu links
  >= 44px high (24 at 53px, 1 at 44px). Computed style of the Resources
  `<p class="menu-label">` is IDENTICAL to the Services `<h3>` on all 8
  properties (15px, 700, rgb(21,128,61), uppercase, 1.2px letter-spacing,
  20px/8px margins, 16.8px line-height).
- Screenshots viewed with my own eyes (`qa/shots/header/`): d1440-header,
  d1440-services-open (all 10 links), d1440-resources-open (all 4 links),
  m390-menu-top, m390-menu-resources (Resources label visually identical to the
  COMPANY label), d1440-footer (full 17-service footer list incl. the 7
  dropped-from-header services, Areas column, copyright line). No layout
  breakage anywhere. (The floating Call pill overlaps the "Contact" link in the
  scrolled mobile-menu shot — the fixed pill, present on all pages by design,
  not a defect of this change.)

## Own catches (fixed in-round, nothing shipped wrong)

1. My first HTML comment in the mobile menu contained literal `<h3>` strings
   ("NOT an `<h3>`", "an extra `<h3>`") — the verifiers count h3s with a raw-HTML
   regex, so the comment itself registered as 2 phantom h3s (homepage 22 -> 24,
   legal pages 8 -> 10). Rewrote the comment without angle-bracket tag names;
   counts back to 22 / 8. Lesson: never write a literal `<h3>` (or any tag) inside
   an HTML comment in a Layout — the regex-based verifiers count comment text.
2. First verifier run had 5 FAILs, all verifier-side: the top-level order check
   did not strip the trailing space before the dropdown chevron `<span>`, and
   the footer "Areas We Serve" h3 carries `style="margin-top:28px;"` so the bare
   `<h3>Areas We Serve</h3>` marker never matched. Both fixed in the verifier;
   the page was correct throughout.
3. First probe run failed on a selector mistake of mine: Resources is the 4th
   `<li>` child of the desktop nav `<ul>` (About is 3rd), not the 3rd — the
   `:nth-child(3)` query returned null. Switched to querySelectorAll index.
   (Same class of mistake as the earlier nth-child lesson: count ALL siblings,
   not just the matching class.)
4. First footer screenshot was unusable (blank viewport + sticky header with the
   Resources dropdown still open from the hover). Re-shot after moving the mouse
   off the nav and scrolling to the bottom.

## Files

- `src/layouts/Layout.astro` (HEADER_SERVICES, RESOURCES, MOBILE_COMPANY, desktop
  nav, mobile menu)
- `src/styles/global.css` (`.mobile-menu .menu-label` rule)
- `qa/verify-header.py` (84 PASS, exit 0)
- `qa/FINDINGS-header.md` (this file)
- `qa/probe-header.py` + `qa/shots/header/` — helpers, NOT committed.
