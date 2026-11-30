# FINDINGS — Layout round: H1 2 lines + side-by-side body figures + hero alt fix

Date: 2026-11-30. Base: local HEAD 3765c0b (push #4 live at e380b37).
Owner orders 2026-11-30 ~15:02–15:04 PKT: "overall h1 2 lines m akro" + "1 side pr
text ho 1 side pr image agr pagraph brha hye to image sticky krdo" + "ik side pr text
ur ik side pr image go" + "bakwass ki thyei na" (the centred stacked body figures from
design-fix round C were rubbish — owned, not defended) + "baqki na make sure krna koi
techncal blunder matt krana" (double-check EVERYTHING before committing).
Status: DONE, fully verified, committed locally. NOT pushed. No message sent to the user.

## 1. Job 1 — Homepage H1 → exactly 2 lines at 1440px

Words are PASTE-VERBATIM, never changed. Layout-only fix: `h1` font-size 60px → **52px**
in `src/styles/global.css` (comment records the measurement). Hero column ratio untouched
(1.32fr/0.68fr); hero image NOT shrunk (still 363px wide).
Measurement: Playwright, Range.getClientRects() grouped by distinct `top`
(`qa/measure-h1.py`; the h1 has 2 text nodes — plain + `.accent` span — giving 2 rects
per line, so grouping by y is required). Width experiments (real Inter 800 webfont,
confirmed loaded): "Water Damage Restoration" = 789px @60px, 740px @56px, 713px @54px,
**686px @52px**, 659px @50px, vs 705px text column. At 54px it still wraps to 3 lines
(713 > 705); at 52px it fits with 19px spare. A gap reduction was rejected — it would
shrink the photo column (363px → 358px), which the brief forbids. Glyph advances come
from the font file and are platform-independent, so the 19px spare measured in the VM
should hold in his browser; the VM's current-state rendering matched his screenshot
exactly (same 3-line breaks).

### H1 line counts @1440, before (60px) → after (52px)

| page | before | after | H1 |
|---|---:|---:|---|
| / | 3 | **2** | Water Damage Restoration in Fort Myers, FL |
| /about/ | 4 | 3 | About Fort Myers Water Damage Restoration Pros: Who Answers the Phone |
| /ac-leak/ | 2 | 2 | AC Leak Water Damage in Fort Myers, FL |
| /appliance-leak/ | 3 | 2 | Appliance Leak Water Damage in Fort Myers, FL |
| /areas/ | 4 | 3 | Water Damage Restoration Across Lee County, FL: Find Your Area |
| /bonita-springs/ | 5 | 4 | Water Damage Restoration in Bonita Springs, FL: River Flooding, Condos and Seasonal Homes |
| /burst-pipe/ | 3 | 2 | Burst Pipe Water Damage in Fort Myers, FL |
| /cabinets/ | 4 | 3 | Water Damaged Cabinets in Fort Myers, FL: Dry Them or Replace Them |
| /cape-coral/ | 4 | 4 | Water Damage Restoration in Cape Coral, FL: Slab Homes, Canals and Old Drains |
| /cast-iron-pipe/ | 3 | 2 | Cast Iron Pipe Water Damage in Fort Myers, FL |
| /ceiling-leak/ | 3 | 2 | Water Leaking Through the Ceiling in Fort Myers, FL |
| /commercial/ | 5 | 4 | Commercial Water Damage Restoration in Fort Myers, FL: Dry the Building, Protect the Business |
| /condo-leak/ | 3 | 3 | Condo Water Damage in Fort Myers, FL: Leak From the Unit Above |
| /contact/ | 3 | 2 | Contact Fort Myers Water Damage Restoration Pros |
| /cost/ | 5 | 4 | Water Damage Restoration Estimate in Fort Myers, FL: What Goes Into It and What to Ask |
| /disclaimer/ | 1 | 1 | Disclaimer |
| /drying/ | 3 | 3 | Water Mitigation and Structural Drying in Fort Myers, FL |
| /estero/ | 5 | 4 | Water Damage Restoration in Estero, FL: Condos, Coach Homes and Gated Communities |
| /first-hour-checklist/ | 4 | 3 | What to Do After Water Damage in Fort Myers, FL: The First-Hour Checklist |
| /flood-cleanup/ | 2 | 2 | Flood Cleanup in Fort Myers, FL |
| /floors/ | 2 | 2 | Water Damaged Floors in Fort Myers, FL |
| /fort-myers-beach/ | 5 | 3 | Water Damage Restoration on Fort Myers Beach, FL: Surge, Condos and Rentals |
| /how-it-works/ | 5 | 4 | Water Damage Restoration Process in Fort Myers, FL: From First Call to Dry Readings |
| /insurance/ | 5 | 4 | Water Damage Insurance Claim in Fort Myers, FL: What’s Covered and What to Do |
| /lehigh-acres/ | 4 | 3 | Water Damage Restoration in Lehigh Acres, FL: Wells, Septic and Block Homes |
| /mobile-home/ | 3 | 2 | Mobile Home Water Damage in Fort Myers, FL |
| /north-fort-myers/ | 5 | 4 | Water Damage Restoration in North Fort Myers, FL: Manufactured Homes and River Flooding |
| /privacy-policy/ | 1 | 1 | Privacy Policy |
| /sewage-cleanup/ | 3 | 2 | Sewage Backup Cleanup in Fort Myers, FL |
| /slab-leak/ | 3 | 2 | Slab Leak Water Damage in Fort Myers, FL |
| /terms/ | 1 | 1 | Terms of Use |
| /vacant-home/ | 3 | 2 | Vacant Home Water Damage in Fort Myers, FL |
| /water-heater-leak/ | 3 | 2 | Water Heater Leak Cleanup in Fort Myers, FL |
| /water-removal/ | 3 | 2 | Emergency Water Removal in Fort Myers, FL |

Counts before: 1 line ×3, 2 lines ×3, 3 lines ×14, 4 lines ×6, 5 lines ×8.
Counts after: 1 line ×3, 2 lines ×15, 3 lines ×8, 4 lines ×8, 5 lines ×0.
Improved: 25 pages. Worse: 0. Same: 9. Homepage: 3 → **2** ✓ (the order).
Long H1s honestly stay 3–4 lines — no per-page font hacks (per brief).
Mobile (390/320): H1 wraps to more lines — expected and fine; the 2-line target is desktop only.
Data: `qa/layout-h1-baseline.json` (60px), `qa/layout-h1-after.json` (52px).

Side note (open item f — Estero H1 widow): the 52px change IMPROVED it. Estero went
5 → 4 lines and the last line went from "Communities" alone to "Gated Communities"
(2 words). It is still 4 lines — the H1 is long and no word change is possible, so it
stays as-is unless he orders otherwise.

## 2. Job 2 — Body figures sitewide → side-by-side, sticky image

### Pattern
H2 stays full-width on top. Below it a two-column split: text LEFT, figure (image) RIGHT,
matching the hero's text-left/image-right. Same grid as the hero exactly
(`1.32fr/0.68fr`, gap 64px) so the page reads as one rhythm: text column 705px,
figure 363px (measured: text 154–859, figure 923–1286 @1440).
Grid placement (not DOM order) decides the sides, so case-B splits (text first in DOM)
still render text-left / image-right.
CSS: `.split` + `.split-text` + `.split > .figure` in `src/styles/global.css`
(comment records the owner order). The pre-existing dead `.figure--side` class
(defined, never used by any page) was left alone — out of scope.
Sticky: figure column `position: sticky; top: 96px` on desktop. Header is 81px tall
(measured @1440), so the sticky figure clears it by 15px. Sticky only engages when
the text is taller than the figure — that is the point. Verified live: on
Bonita Springs "Imperial River Flooding", scrolled +600px, the figure sat at
figTop=96, position=sticky, top=96px, text spanning −361 to +407 — stuck mid-text,
covering nothing.
Mobile/tablet ≤1199px (same breakpoint as the hero): stack, image ABOVE the text
(figure row 1, text row 2 regardless of DOM order), sticky OFF, figure capped at the
old 760px so it never runs full-width on tablets. ≤1199px was chosen over the brief's
≤768px because it matches the hero's own stacking and is cramp-free.
Tables, cards, lists and the "What we do" group-cards were NOT touched — only
`.figure` + text splits. Tables and group-grids always stay full-width outside the
split, in original position. Lists (`ul` / `ol.steps`) that belong to a section's prose
DO sit inside the split's text column (they ARE the text) — verified readable at
705px (water-heater "How a Water Heater Leak Is Dried": steps 01–06 render as clean
cards beside the figure; Bonita "Imperial River": steps 01–03 beside the figure).

### Transform (script `qa/apply-splits.py`, dry-run default, `--apply` writes)
70 figures total (33 pages × 2 + index × 4), all inside `<section class="section">`,
each section holding exactly 1 figure; 0 `<figcaption>` anywhere; all 70 figures
inside a `{hasX && (...)}` conditional. The script splits each section's container
children into blocks (indent-aware, handles conditionals/elements), classifies them,
and wraps figure + adjacent prose in `<div class="split">` + `<div class="split-text">`
with re-indentation. It asserts tag counts per file identical before/after
(p, ul, ol, figure, table, h2, h3, img) — the assertion passed on apply.
The brief assumed paragraphs follow figures; the survey showed the real split:
figures are followed by a table (~24), a list (~30), paragraphs (~14), a group-grid (2),
or nothing (1). Rule: the split's text column gets the section's prose blocks
(paragraphs + ul/ol) CONTIGUOUS with the figure; tables and group-grids stay
full-width outside the split, in original position.

| case | count | rule |
|---|---|---:|
| F | 43 | Prose directly AFTER the figure → split[figure, text(prose)] |
| B | 16 | No prose after (table/grid/end follows) but prose directly BEFORE the figure → split[text(prose), figure] |
| F2 | 7 | Figure → table → trailing paragraph. Table stays full-width in place; the figure MOVES below it and pairs with the trailing paragraph in a split |
| E | 4 | No prose anywhere in the section (figure + table only) → left UNCHANGED, recorded below |

Converted: 66 of 70 figures. Exceptions (E, 4): the figure illustrates its table and
there is nothing to pair it with — side-by-side would crush the table or invent text:
- areas — "Water Damage Restoration Service Areas in Lee County" (figure + table only)
- cape-coral — "ZIP Codes and Parts of the Cape We Cover" (figure + table only)
- insurance — "What to Hand the Adjuster" (figure + table only)
- water-heater-leak — "Where the Tank Sits Changes What Gets Wet" (figure + table only)
These 4 keep the centred figure above their table — the figure is the table's header
image, not a text illustration. The user's two screenshots were both paragraph
sections, which ARE converted.
F2 (7): cabinets "What the Box Is Made Of Decides the Outcome", commercial "The Building
Type Changes the Plan", contact "Areas Covered Across Lee County", cost "Three Typical
Sizes of Job", drying "What equipment dries a Fort Myers house, and why box fans aren’t
enough", floors "Floor by Floor: What Gets Saved", water-removal "What equipment is used
for water extraction in Fort Myers homes?" — each verified in the diff (table untouched
in place, figure moved below it, split with the trailing paragraph).
Dist check: 66 `class="split"` + 66 `class="split-text"` in dist; 70 `class="figure"`
in dist (all 70 body figures present); 104 `<figure` total (70 body + 34 heroes).

## 3. Hero alt fix (folded in — alt text only, NO image change)
Homepage hero alt said "Standing water on the wood floor of a flooded living room"
but the installed photo shows a DRY living room (confirmed by the user's own hero
screenshot + the live-site check). Corrected in `src/pages/index.astro` to
"Dry living room with a grey sectional sofa, round ottoman, dining table and chairs,
and wood floor" — verified against the viewed pixels at 100% by me (495×371: dark grey
L-shaped sectional with patterned cushion, round ottoman with tray, dining table/chairs
behind, spherical chandelier, two windows with white blinds, glass door left, framed
picture right, wood-look floor; glossy floor sheen but NO visible standing water).
The homepage verifier does NOT gate this alt (no `alt` checks in `qa/verify-homepage.py`)
— no verifier update was needed (the follow-up steer assumed it was gated; it is not).

## 4. PRE-EXISTING DEFECT FOUND + FIXED (not from this round — live since the original build)
While screenshot-verifying the Hurricanes section, the locator matched a 10,666px-tall
element: the homepage "How long has the water been there?" section was MISSING its
`</section>` close tag, so it swallowed every section after it in the DOM (sections
3–11 nested inside it, depth 2). Present in HEAD 3765c0b (verified via
`git show HEAD:src/pages/index.astro` — line 118 opens, line 140 opens with no close
between) and therefore live since push #1. Visually invisible (each nested section
carries its own background/padding), which is why nobody saw it — but it is a real
structural defect: section-scoped queries, the split grid's containing block, and any
future section-level work all saw the wrong tree.
Fix: one line — added the missing `</section>` after the "How long" section's container
close in `src/pages/index.astro`. Words unchanged (structural tag only).
Section-nesting audit (all 34 dist pages + all source pages): ONLY the homepage had
depth 2; every other page was already clean. After the fix the new dist is clean
(max section depth 1 everywhere). Verifiers re-run after the fix: 35/35 PASS (no gate
needed updating — the chrome_depth accounting now reads the correct tree).
The Hurricanes screenshot was re-taken after the fix (the first capture was the whole
page because the locator matched the swallowing outer section — a symptom of this
defect, not a screenshot-script bug).

## 5. Screenshots viewed by me (all in `qa/layout-shots/`, preview :8901)
- home-hero-1440.png — H1 exactly 2 lines ("Water Damage Restoration" / "in Fort Myers, FL", second line mint). Text left, dry living-room image right, Call button + Answered 24/7 below. ✓
- home-who-handles-1440.png — the section he screenshotted: H2 full-width, 3 paragraphs LEFT, moisture-meter illustration RIGHT (363px). ✓
- home-hurricanes-1440.png — the section he screenshotted (re-taken after the §4 fix): H2 full-width, 3 paragraphs LEFT, flood image RIGHT. ✓
- home-who-handles-390.png + home-hurricanes-390.png — mobile stack: image ABOVE the text, full-width, sticky off. ✓
- water-removal-equipment-1440.png — F2: 6-row equipment table full-width, then trailing paragraph LEFT + extractor image RIGHT below it. ✓
- water-heater-drying-1440.png — steps 01–06 in the 705px text column, dehumidifier photo stuck beside step 03, 3 trailing paragraphs below. ✓
- bonita-river-1440.png — B, long text: steps 01–03 LEFT, flooded-street illustration RIGHT (stuck mid-column), table full-width below. ✓
- about-who-handles-1440.png — "What we do" label + illustration split, 7 group-cards untouched below, "What we leave to other trades" table full-width below. ✓
- cape-zip-1440.png — E exception: canal photo centred (760px cap) above the full-width ZIP table — intentional, looks right. ✓
- drying-equipment-390.png — mobile F2: table → image → trailing paragraph. ✓
- menu-open-390.png — mobile menu open: hamburger → X, Services 10, Areas plain link, Resources "How It Works" visible; the call pill is NOT visible (M1 fix intact). ✓
- home-full-1440.png — whole homepage: hero, trust strip, splits, tables, FAQ, closing CTA, footer all coherent. (The "Water damage help across Lee County" map renders as a dark box — known VM Chromium tunnel failure for Google Maps tiles, environmental, not a page defect; tiles were confirmed live earlier via real browser.)
Screenshot artifact note: in element screenshots the sticky header (81px) overlaps the top edge of the captured section (e.g. a half-hidden H2 line or step card) — that is the capture scroll position, not a page defect; in normal browsing the content scrolls under the header.

## 6. Full verification table (owner reinforcement — every item double-checked)

| check | result |
|---|---|
| Build exit 0, 34 pages | PASS — `npm run build`, 34 pages, twice (after restructure + after §4 fix) |
| Verifiers 35/35 exit 0, word-diff 0 | PASS — re-run fresh AFTER the restructure AND after the §4 fix; 35/35 both times; no gate needed updating, none weakened |
| Overflow probe, 0 NEW page overflow | PASS — before 102 checks / 40 failures; after 102 / 40; final (post-fix build) 102 / 40; `diff` of before vs final is EMPTY — identical profile, all 40 are the pre-existing table-only failures inside swipeable wrappers (scrollW==viewport), 0 new |
| Every internal link still resolves | PASS — 36 unique internal paths in dist, all HTTP 200 on the :8901 preview |
| Every page's schema/FAQ still matches visible text | PASS — `qa/schema-audit-aeo.py`: 31 files, 0 parse errors, FAQPage 31/31, 296 FAQ entities, faq_not_visible=0 on every page; verifiers 35/35 |
| Sitemap / robots.txt / llms.txt / IndexNow key still ship in dist | PASS — `dist/sitemap.xml`, `dist/robots.txt`, `dist/llms.txt`, `dist/5aacacd72541e41a25cbc83799292d44.txt` all present |
| No broken HTML from the split restructure | PASS — HTML well-formedness parse of all 34 dist pages: 0 errors (no unclosed/mismatched tags); section-nesting audit: max depth 1 on all 34 pages after the §4 fix |
| Sticky rule does not cover content or break the mobile menu | PASS — sticky figTop=96 (clears the 81px header by 15px), position=sticky, verified in screenshots (figures sit in their own column, never over text); mobile menu check: pill display=none while open, "How It Works" visible, aria-expanded=true; M1 fix intact |
| H1 change does not break the hero on any page | PASS — homepage hero @1440 viewed (H1 exactly 2 lines, image + button intact); H1 line counts all 34 pages (table §1): 25 improved, 0 worse; hero geometry unchanged (text 705px / photo 363px) |
| Hero alt corrected against viewed pixels | PASS — §3, verified at 100% (dry living room, no standing water) |
| Tag counts identical after restructure | PASS — `qa/apply-splits.py` assertion (p, ul, ol, figure, table, h2, h3, img per file) passed on apply |
| No other site touched | PASS — only `~/workspace/fort-myers-astro/` modified |

## 7. Files changed (commit scope)
- `src/styles/global.css` — h1 60px → 52px; new `.split` / `.split-text` / `.split > .figure` rules + ≤1199px stacking rules.
- `src/pages/index.astro` — hero alt fix (§3) + 4 splits + missing `</section>` (§4).
- `src/pages/*.astro` (33 other pages) — splits only (F/B/F2), words verbatim.
- `qa/measure-h1.py`, `qa/apply-splits.py`, `qa/shoot-layout.py` — new QA scripts.
- `qa/layout-h1-baseline.json`, `qa/layout-h1-after.json`, `qa/layout-overflow-before.txt`, `qa/layout-overflow-after.txt`, `qa/layout-overflow-final.txt` — measurements.
- `qa/layout-shots/*.png` — 14 screenshots (12 + 2 re-takes).
- `qa/FINDINGS-layout-side-by-side.md` — this file.
Preview server: `python3 -m http.server 8901 --directory dist`, PID 21062 (left running for
parent verification; stop by verified PID when done).
