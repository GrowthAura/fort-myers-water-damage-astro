# FINDINGS — Internal links, 1–2 per link-free page (owner order 2026-11-30 ~13:02 PKT)

## Order (his words)
"Ur jitnye pages sye links nahi ja rha waha koi 1-2 internal linking nechye khyei lazmi kr
besg ever anchor text ur relvant services pr ya homepage kye kesi variation pr agr nazr aye"
+ "Ya un kye lye hye Jin sye koi link nahi ja rua" + "Baqki ua sab set krdye" + "Baqki all good".
Translation: on whichever pages NO links go out, add 1–2 internal linkings somewhere below,
necessarily, with best-ever anchor text, on relevant services or on some variation of the
homepage if it looks right. For the pages from which no link goes out. Set all the rest too.

This order is NARROW: 1–2 links per link-free page ONLY. The full 268-mention linking was
NEVER ordered and was NOT done. (An earlier coordinator spawned on a misreading of
"Links do" was closed before doing anything.)

## How the link-free set was determined
Scanned all 34 `src/pages/*.astro` for `<a href="/...">` in body copy AFTER removing the
hero section (breadcrumb + hero CTA are chrome, not body links; header/footer live in
`Layout.astro`, not in page files).
- **6 pages already have outgoing body links — UNTOUCHED:** index (26), water-removal (18),
  drying (11), ac-leak (7), ceiling-leak (6), sewage-cleanup (6).
- **28 pages were link-free.** **about.astro SKIPPED** — the design round's item D (About
  "What We Do" cards) is adding that page's outgoing links; this round does not touch
  about.astro at all.
- **27 pages changed, exactly 2 links each = 54 links.** No page was left without a
  suitable link (none — every page had at least 2 good mentions in its lower part).

## Rules applied
- Exactly 2 links per page, in a LOWER section (FAQ, closing section, or last content
  sections — never hero/intro). Measured positions on the 3 sampled pages: links sit
  58–90% down the page.
- Anchor = the page's own existing plain-text mention (best-ever anchor text). Targets:
  relevant SERVICE pages first; homepage (/) only where a homepage variation fits
  ("water damage restoration in Fort Myers" — commercial + cost FAQ questions).
- One link per target per page. NO self-links. Only the 34 existing live pages.
- Words VERBATIM — existing mention text wrapped in `<a>` tags; no new sentences, no
  word changes, no invented anchor text. Word-diff 0 on all 27 pages (verifiers pass).

## The 54 links (page → anchor → target → section)
| Page | Anchor | Target | Section |
|---|---|---|---|
| appliance-leak | cabinets | /cabinets/ | FAQ (question) |
| appliance-leak | North Fort Myers | /north-fort-myers/ | FAQ (answer) |
| areas | Cape Coral | /cape-coral/ | FAQ (answer) |
| areas | Lehigh Acres | /lehigh-acres/ | FAQ (answer) |
| bonita-springs | first-hour checklist | /first-hour-checklist/ | The First Hour (bullet) |
| bonita-springs | Estero | /estero/ | FAQ (question) |
| burst-pipe | Lehigh Acres | /lehigh-acres/ | FAQ (answer) |
| burst-pipe | North Fort Myers | /north-fort-myers/ | FAQ (answer) |
| cabinets | burst pipe | /burst-pipe/ | Before the Next Leak |
| cabinets | North Fort Myers | /north-fort-myers/ | FAQ (answer) |
| cape-coral | first-hour checklist | /first-hour-checklist/ | First Hour (bullet) |
| cape-coral | cast iron pipes | /cast-iron-pipe/ | FAQ (question) |
| cast-iron-pipe | Lehigh Acres | /lehigh-acres/ | closing (after Cast Iron Drain Stacks in Condo Buildings) |
| cast-iron-pipe | North Fort Myers | /north-fort-myers/ | FAQ (answer) |
| commercial | vacant home | /vacant-home/ | Prevention for Managers |
| commercial | water damage restoration in Fort Myers | / (homepage) | FAQ (question) |
| condo-leak | vacant homes | /vacant-home/ | Seasonal Buildings |
| condo-leak | Estero | /estero/ | FAQ (question) |
| contact | service areas | /areas/ | Areas Covered |
| contact | emergency water removal | /water-removal/ | FAQ (answer) |
| cost | flood cleanup | /flood-cleanup/ | Florida Insurance (bullet) |
| cost | water damage restoration in Fort Myers | / (homepage) | FAQ (question) |
| disclaimer | Contact page | /contact/ | Questions |
| disclaimer | Privacy Policy | /privacy-policy/ | Related pages line |
| estero | first-hour checklist | /first-hour-checklist/ | First Hour (bullet) |
| estero | Cape Coral | /cape-coral/ | FAQ (answer) |
| first-hour-checklist | structural drying | /drying/ | 24 to 48 Hour Clock |
| first-hour-checklist | cabinets | /cabinets/ | FAQ (answer) |
| flood-cleanup | burst pipe | /burst-pipe/ | Flood Insurance |
| flood-cleanup | North Fort Myers | /north-fort-myers/ | FAQ (answer) |
| floors | North Fort Myers | /north-fort-myers/ | FAQ (answer) |
| floors | Lehigh Acres | /lehigh-acres/ | FAQ (answer) |
| fort-myers-beach | Bonita Springs | /bonita-springs/ | FAQ (answer) |
| fort-myers-beach | Cape Coral | /cape-coral/ | FAQ (answer) |
| how-it-works | first-hour checklist | /first-hour-checklist/ | After a Hurricane |
| how-it-works | service areas | /areas/ | After a Hurricane |
| insurance | condo leak | /condo-leak/ | Condos, Mortgages and Second Homes |
| insurance | vacant home | /vacant-home/ | Condos, Mortgages and Second Homes |
| lehigh-acres | first-hour checklist | /first-hour-checklist/ | First Hour (bullet) |
| lehigh-acres | Cape Coral | /cape-coral/ | FAQ (question) |
| mobile-home | North Fort Myers | /north-fort-myers/ | FAQ (answer) |
| mobile-home | Lehigh Acres | /lehigh-acres/ | FAQ (answer) |
| north-fort-myers | first-hour checklist | /first-hour-checklist/ | First Hour (bullet) |
| north-fort-myers | mobile home | /mobile-home/ | FAQ (answer) |
| privacy-policy | Terms of Use | /terms/ | Related pages line |
| privacy-policy | Disclaimer | /disclaimer/ | Related pages line |
| slab-leak | North Fort Myers | /north-fort-myers/ | FAQ (answer) |
| slab-leak | Lehigh Acres | /lehigh-acres/ | FAQ (answer) |
| terms | Privacy Policy | /privacy-policy/ | Related pages line |
| terms | Disclaimer | /disclaimer/ | Related pages line |
| vacant-home | flood and storm cleanup | /flood-cleanup/ | If a Storm Hits |
| vacant-home | cabinets | /cabinets/ | FAQ (answer) |
| water-heater-leak | appliance leak water damage | /appliance-leak/ | Keeping the Next Heater |
| water-heater-leak | cabinets | /cabinets/ | FAQ (answer) |

Note on placement: 11 of the 54 links landed in FAQ <h3> QUESTIONS rather than answers
(e.g. "Do you also cover Estero and Fort Myers?", "Do older Cape Coral homes have cast iron
pipes?", "Who handles commercial water damage restoration in Fort Myers?"). Those are still
lower-part, natural anchors (the area/service name inside the question). The other 43 are
in body paragraphs, bullets, or FAQ answers. No link is in a hero or intro.

## Verification — verifiers: 27/27 exit 0, FAILURES: none, word-diff 0
Build exit 0 (34 pages). All 27 changed pages' verifiers re-run fresh after the verifier
updates below: exit 0, FAILURES: none. Word-diff 0 on every page (link tags do not change
words). Re-scan after the edits: 33 pages now have outgoing body links; only about.astro
is link-free (intentionally skipped). Each changed page has exactly 2 links to the intended
targets; no self-links.

### The verifier gates had to be updated (owner order supersedes the old rule)
The verifiers encoded the OLD standing rule (ZERO body links / mentions stay plain). The
owner's 13:02 order overrides that rule for exactly these 54 links, so the gates were
updated in the 27 verifier files to assert the INTENDED links instead of zero links.
Three failure classes, all diagnosed and fixed:

1. **"ZERO internal body links in <main>" (all 27 pages)** — obsolete. Replaced with a
   gate asserting body links are EXACTLY the breadcrumb Home "/" (+ "/areas/" on the 6
   area pages) plus the page's 2 intended links (sorted set, e.g. cost:
   `['/', '/flood-cleanup/']`).
2. **"no links inside FAQ answers" (16 pages)** — obsolete where a link sits in an FAQ
   answer. Replaced with a gate asserting the FAQ answers contain ONLY the intended
   links for that page (measured from the built HTML, e.g. areas:
   `['/cape-coral/', '/lehigh-acres/']`). The 8 FAQ pages whose links are in <h3>
   questions or non-FAQ sections kept the original gate (still passes — no links in
   their answers).
3. **"mentions present as plain text, none linked" (20 pages)** — the entries whose slug
   is now an intended target were removed from the plain list (e.g. cost lost
   `('see flood cleanup', '/flood-cleanup/')`; cape-coral lost 3 entries; terms lost 4);
   the gate label count was updated to match; the remaining mentions still must stay
   plain. The 7 pages whose mention lists contain none of their targets kept the
   original gate untouched (burst-pipe, cast-iron-pipe, flood-cleanup, floors,
   fort-myers-beach, mobile-home, slab-leak).
4. **Verbatim-substring gates spanning a linked phrase (11 gates)** — these did NOT fail
   because words changed; they failed because they match a RAW substring that an inline
   `<a>` tag now interrupts. Diagnosed on cost first ("what-that-means bullets present":
   the 5th bullet's expected string is `... See flood cleanup for how storm water is
   handled ...` — the `<a href="/flood-cleanup/">` tag breaks the raw substring, while
   the visible words are unchanged). Fixed by checking the TAG-STRIPPED text instead of
   raw for those gates: cost what-that-means bullets; bonita-springs / cape-coral /
   estero / lehigh-acres / north-fort-myers first-hour bullets; contact areas-covered
   closing line; disclaimer questions paragraph; insurance condos paragraph.
5. **Related-pages lines (disclaimer, privacy-policy, terms)** — the "present as PLAIN
   TEXT (no links)" gates were replaced with gates asserting the intended links are
   present and the remaining names stay plain (e.g. privacy-policy: Terms of Use +
   Disclaimer linked, Contact still plain).
6. **Known-route sets (disclaimer, privacy-policy)** — the "all internal hrefs in known
   route set" gate failed because those verifiers' sets were missing the newly linked
   legal routes: added `/privacy-policy/` to disclaimer's set and `/terms/` to
   privacy-policy's set. Pre-existing quirk found while doing this: privacy-policy's
   verifier used the slug `/terms-of-use/` (not a real route — the real route is
   `/terms/`); its mentions list was corrected to `/terms/` and that entry removed
   (now linked). The stale `/terms-of-use/` entry remains in the known set (harmless
   superset).

Two verifier-edit bugs of mine, caught by compile-check before any run: (a) a comment
injected mid-expression after `for x in [` in the 5 area first-hour-bullet gates + cost
what-that-means gate commented out the list items on that line (SyntaxError on the area
files; cost compiled but silently dropped its first bullet) — repaired by moving the
comment above the gate; (b) a missing closing paren on contact's closing-line gate —
repaired. All 27 verifiers compile clean and exit 0 after the repairs.

## Verification — overflow probe: 0 NEW overflow
Scoped sweep (`/tmp/overflow-sweep-links.py`, same probe JS as qa/overflow-sweep.py) on
the worktree preview (:8911): **81 checks (27 pages × 1440/390/320), 30 failures.**
Baseline control — the SAME sweep against the pristine 812fe88 build (:8912):
**81 checks, 30 failures. The failure SETS are IDENTICAL** (same 30 page@viewport
combinations). Every failure has scrollW == viewport (no page-level horizontal
overflow) and every wide element is a TABLE/THEAD/TR/TBODY inside the swipeable
`.table-wrap` — the pre-existing table behaviour, not caused by this round (my links
are in paragraphs/bullets/FAQ items, never in tables). **0 new overflow introduced.**

## Verification — screenshots VIEWED (3 pages, desktop + mobile)
Full-page screenshots against the worktree preview (:8911), crops around the links
viewed by eye:
- **cost** (desktop 1440 + mobile 390): "flood cleanup" underlined green inside the
  bullet "Standard homeowners policies generally do not cover flood water. See flood
  cleanup for how storm water is handled..." — reads naturally. FAQ below is open.
  Links at 67% / 87% down (desktop), 60% / 84% down (mobile).
- **bonita-springs** (desktop + mobile): "first-hour checklist" underlined green in
  the bullet "Start drying the same day. The order is on the first-hour checklist."
  Mobile wraps cleanly across two lines, no overflow. Links at 67% / 84% down
  (desktop), 58% / 78% down (mobile).
- **privacy-policy** (desktop + mobile): "Related pages: Terms of Use · Disclaimer ·
  Contact" — Terms of Use + Disclaimer underlined green links, Contact plain. Mobile
  wraps cleanly. Links at 90% down (desktop), 82–83% down (mobile).
All links sit in the lower part and look natural (green underlined, matching the site's
link style). No layout breakage. Shots: /tmp/links-shots/ (full page) + /tmp/links-crops/.

## Worktree / branch / merge note
Work done in a separate git worktree `/tmp/links-1-2` on branch `links-1-2-per-page`
(HEAD 812fe88), because the design coordinator has uncommitted changes in all 34 page
files in the main working tree. `node_modules` is symlinked from the main repo.
Diff: 27 page files + 27 verifier files + `qa/link-plan-1-2-per-page.md` + this file.
Merge note for the parent: merge this branch onto master AFTER the design round
commits — expected clean (different hunks: eyebrow removal in the hero vs link
additions in lower sections + verifier-gate updates). DO NOT push — a live push always
waits on the owner's word + token.

## Files
- Plan: `qa/link-plan-1-2-per-page.md` (54-link table, determination method, rules)
- This findings file: `qa/FINDINGS-links-1-2-per-page.md`
- Edit script (fixed version): `/tmp/do_links2.py`; mention finder: `/tmp/mention_finder.py`
- Verifier updater: `/tmp/update_verifiers.py`; overflow sweeps: `/tmp/overflow-sweep-links.py`,
  `/tmp/overflow-sweep-baseline.py`; sweep outputs: `/tmp/sweep-links.txt`, `/tmp/sweep-baseline.txt`
