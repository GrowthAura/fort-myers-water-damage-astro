# FINDINGS — /contact/ (page 31, CONTACT PAGE) — 2026-11-30 ~03:45 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/contact.astro`, `src/data/contact-schema.json`,
`qa/verify-contact.py`, `qa/FINDINGS-contact.md`.
Build is 29 pages.

## Source
`paste-contact-2026-11-30.md`, read fully (header notes first). Title "Contact Fort Myers Water
Damage Restoration Pros | 24/7" (**55** chars), meta 154, H1 "Contact Fort Myers Water Damage
Restoration Pros: Call 239-356-3708", canonical /contact/, breadcrumb visible (**TWO items** —
see below).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly after it — same
  as pages 1–6, 20, 21, 22, 23, 24, 25, 26, 27 and 28; NO separate intro section, NO second
  intro-cta button) + 6 content H2s + FAQ H2 = **7 H2s** (NO closing H2 — see the
  "Call-to-Action" note below); H3 **13** (5 FAQ + 8 chrome); tables **2** (contact details
  2×4, areas covered 3×7); numbered lists **1** (three things, 3 steps, renders 01–03); bullet
  lists **2** in `<main>` (what to have ready 8 + calling about a home 4).
- Schema: pasted @graph extracted **PROGRAMMATICALLY** from the paste file (json.loads →
  `src/data/contact-schema.json`, no hand transcription, per the page-11 lesson). **The main node
  is ContactPage (NOT WebPage)** — the first ContactPage on this site — with `mainEntity` #org;
  **there is NO Service node on this page** — none added. WebPage/ContactPage node HAS "name"
  but NO "description" — no description added. FAQPage keeps `isPartOf` #webpage.
  **BreadcrumbList has TWO items ONLY:** Home (/) > Contact Fort Myers Water Damage Restoration
  Pros (/contact/) — schema verbatim. No address node, no byline, no geo-tags.
- Date line (no name) STRIPPED per the standing byline rule (verified: the strings occur nowhere
  in the saved paste file; JSON parses OK, FAQ 5). No page-tags header on this paste.
- KEYWORD PLAN (Primary / Secondary / Tertiary) at the top of the paste is SEO METADATA ONLY — NOT
  rendered, NOT in schema, words EXCLUDED from the word-diff (documented in the verifier, same as
  the keyword plan on pages 15, 21, 22, 23, 24, 25, 26, 27 and 28). The labels "Primary keyword" /
  "Secondary keyword" / "Tertiary keyword" occur nowhere in the built page (verifier gate), and
  none of the three phrases occurs as a contiguous phrase either (unlike the areas page, whose
  tertiary phrase DOES occur in body copy — here all three are gated absent).
- FAQ heading is the single word **"FAQ"** as pasted (NOT "Frequently Asked Questions") — render as pasted.
- This paste HAS a "## H1:" section heading — the H1 words come from it, so no table-derived H1
  addition was needed in the verifier.
- **NO "Call-to-Action" heading on this page at all** — the paste ends with the closing paragraph
  after the FAQ. There was nothing to remove (unlike pages 12–28, where the label was excluded as
  a rendered-heading removal) and NO word-diff exclusion for it on this page. The closing CTA is
  JUST the paragraph inside the closing band with the Call button — NO heading above it, and NO
  separate "Call 239-356-3708 · Answered 24/7..." closing line. The words "Call-to-Action" occur
  nowhere in the built page (verifier gate). The single em dash in the paste content lives in the
  "## Final CTA (NO heading on this page at all — see header note)" heading line only (verified:
  0 em dashes after stripping that line); the line is stripped before tokenizing, and the built
  page has 0 em/en dashes.
- **PHONE-ONLY page — no form, no email.** The Contact Details table lists Business name / Phone /
  Hours / Service area ONLY — it has NO street address, as pasted, none added. The real street
  address lives in the site footer chrome exactly once (sitewide rule) and nowhere else (verifier
  gates both: footer address exactly once in dist, "3560 Work Dr" absent from `<main>`). No form
  and no email anywhere in the paste — none invented (verifier gates: no `<form>`, no `mailto:`).
  The phone in the Contact Details table is a tel: link (same visible text, click-to-call) — the
  only link in `<main>` besides the breadcrumb Home link and the lede phone link; it is not an
  internal link, so the 0-internal-links gate is unaffected.

## Verifier — `qa/verify-contact.py` exit 0, ALL PASS
(75 PASS; sibling verifiers areas + cape-coral + insurance + cost + commercial +
first-hour-checklist also re-run exit 0):
page words 740 vs paste 715; word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste
words only: breadcrumb "Home" ×1, eyebrow, badge, buttons, "Call 239-356-3708" ×3); 0 em/en
dashes; FAQ 5 visible == 5 schema, text == schema 5/5, no `<details>`, no links in FAQ answers;
contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).

## Playwright probe — ALL PASS (own server :8914 serving dist/, killed by PID after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the two tables measure
270/277px inside their `.table-wrap` swipe containers — page scrollW stays 320, same pattern as
commercial/cabinets/first-hour-checklist/insurance/cape-coral, not a defect. Real tap targets ≥44px
(header Call 186×48, hero 277×56, closing 277×56, float-call 301×59). Mobile menu opens at 390
(verified True + screenshot). H1 measures 581×269 at 1440 (4 lines, accent on "Call 239-356-3708").

## Screenshots viewed with my own eyes
Desktop full in 9 true PIL slices, 7,765px tall; 390 top, 320 top, 390 menu: hero (TWO-item
breadcrumb — Home link white, current plain, NO "Service Areas" crumb; eyebrow; H1 wraps cleanly
to 4 lines, accent on "Call 239-356-3708", phone tel-linked in lede, hero Call button +
"Answered 24/7." note, hero-photo empty state + badge), three-things steps 01–03, contact details
table (all 4 rows, phone tel-linked, NO street address), what-to-have-ready bullets (all 8),
calling-about-a-home bullets (all 4), what-happens paragraph, areas covered table (all 7 rows),
FAQ 5 all open ("FAQ" heading, H3 in the distinct color), closing CTA (paragraph only, centered,
+ Call button — NO heading, per the paste), footer 4 cols (address once), bottom copyright line.
**Defects: NONE.**
(390/320px floating-pill overlap of the hero button while scrolling is the known fixed-element
behaviour, same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 11
   mentions were left PLAIN TEXT per the standing rule, counted FROM THIS paste file only
   (grep-verified before building): the **4 page mentions** ("The full list is the first-hour water
   damage checklist" /first-hour-checklist/, "The full order is on how it works" /how-it-works/,
   "about us explains who we are" /about/, "or see all service areas" /areas/) + the **7 area
   names in the Areas Covered table's "Local page" column** (Home page — homepage, Cape Coral
   /cape-coral/, Lehigh Acres /lehigh-acres/, North Fort Myers /north-fort-myers/, Fort Myers Beach
   /fort-myers-beach/, Estero /estero/, Bonita Springs /bonita-springs/). Verifier gate enforces
   it: the only internal href inside `<main>` is `/` (breadcrumb Home). The Contact Details
   table's "Service area" cell lists the same 7 areas by name, and FAQ answer 6 says "see the
   contact page" (a self-reference, plain text) — covered by the same 0-links gate, not
   double-counted. Same pending owner decision as the twenty-two earlier link-free pages — the
   link-free pages are now **TWENTY-THREE**. (Running total: the parent's corrected base is 165
   mentions at 17 pages; +13 (page 24) +11 (page 25) +11 (page 26) +12 (page 27) +13 (page 28)
   = 225 at 22 pages — so with this page's 11, **236 mentions across 23 link-free pages**.)
2. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as the other area pages and commercial/cabinets/floors/appliance-leak/cost/
   insurance). Hero still carries the Call button + "Answered 24/7." note + badge.
3. **NO "At a glance" table** — none in the paste, none invented.
4. **NO "Call-to-Action" heading** — there is none in the paste at all (see above); nothing was
   removed and nothing was added.
5. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /contact/: the intro is ONE paragraph and lives
   in the HERO as the lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6, 20, 21, 22, 23, 24, 25, 26, 27 and 28.
   NO separate intro section and NO second intro-cta button (verifier gates both: hero block has the
   btn-call after the lede; "intro-cta" occurs nowhere).

## Verifier note — breadcrumb words ARE paste words here
The paste body DOES contain standalone "home" (8x by the verifier's tokenizer), "contact" (4x),
"pros" (2x) and "restoration" (2x), so every breadcrumb word ("Home", "Contact Fort Myers Water
Damage Restoration Pros") is a paste word and NO breadcrumb exclusion is needed — like
floors/cabinets/commercial/first-hour-checklist/insurance/cape-coral/areas, unlike pages 14 and 20.
Documented in `qa/verify-contact.py` and in the page source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `contact-hero.jpg` (hero, 880×660),
  `contact-ready.jpg` ("What to Have Ready When You Call" section, 1120×640),
  `contact-areas.jpg` ("Areas Covered Across Lee County" section, 1120×640).
  Hero renders the marked empty state; section figures render only when the file exists. No image
  sourced or installed by this build. Alt texts written with NO em dashes (per the page-19 lesson —
  alts land in dist once images install). Geo-tag: none on this page.

## Files
- `src/pages/contact.astro`, `src/data/contact-schema.json`, `qa/verify-contact.py`,
  `qa/FINDINGS-contact.md` — committed locally. Evidence: `qa/shots/contact/` (co-1440-full.png +
  9 slices, co-1440-top, co-390-top, co-320-top, co-390-menu, probe.json). Probe script
  `qa/probe-contact.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-31 entry (plus pages 8–30 + Call-button
  rule + labels rule) still needs folding in after the integrator lands. The paste file stays untracked
  (parent batches paste files later). No other coordinator's files touched (pages 29/30 builders were
  working in parallel; my build saw 29 pages).

## Gates table — contact page

| Gate | Result |
|---|---|
| word-diff vs paste | **0 inserted / 0 removed** (SET); multiset inserted are repeats only (breadcrumb "Home" ×1, eyebrow, badge, buttons, phone ×3) |
| H1 | 1 — "Contact Fort Myers Water Damage Restoration Pros: Call 239-356-3708" |
| title / meta | 55 / 154 chars, as pasted |
| FAQ | **5 visible == 5 schema, text == schema 5/5**, always open (no `<details>`) |
| JSON-LD | 1 block, 0 parse errors, **== paste @graph verbatim** (programmatic extraction; ContactPage mainEntity #org, NO Service node, breadcrumb 2 items) |
| H2 / H3 | 7 (6 content + FAQ, NO closing H2) / 13 (5 FAQ + 8 chrome) |
| tables / lists | 2 tables (contact details 2×4 + areas covered 3×7); 1 numbered list (3 steps, 01–03); 2 bullet lists (ready 8 + calling-about-a-home 4) |
| overflow | 0 at 1440 / 390 / 320 (tables 270/277px inside .table-wrap swipe containers, established pattern) |
| contrast | H2 8.36:1/9.11:1, H3 6.85:1/7.47:1, all pairs ≥ 4.5:1 |
| tap targets | header 186×48, hero 277×56, closing 277×56, float 301×59 |
| mobile menu | opens at 390 (verified + screenshot) |
| links | **0 internal body links** in `<main>` (only breadcrumb `/`); 11 mentions all plain text |
| byline/date/tags | none on this paste — date line stripped, nothing to render (gates still pass) |
| em/en dashes | 0 in dist; 0 in source files |
| form / email | none (phone-only page, as pasted) |
| street address | NOT in `<main>`; footer address exactly once |
| **verifier** | **exit 0, 75 PASS, FAILURES: none** (re-run exit 0 after commit, on the current dist) |
| **probe** | exit 0 (own server :8914, killed by PID after) |

## MAP ADDED 2026-11-30 ~04:50 PKT (owner's order: "contact us page pr bhi map add krdena") — UNCOMMITTED

Google Maps embed added to /contact/, directly after the "Contact Details" table
(before "What to Have Ready When You Call"). Same embed as the homepage
(`src/pages/index.astro`, "SERVICE AREAS + MAP"): `https://www.google.com/maps?q=3560+Work+Dr,+Fort+Myers,+FL+33916&output=embed`,
same `.map-wrap[data-chrome]` responsive wrapper (iframe width 100%, height 420px,
CSS already in `global.css` — no CSS change needed; `.table-wrap` already carries
`margin-bottom: 28px`, so the map sits 28px below the table). NO heading above it,
NO caption, NO "Open in Google Maps" link — the homepage carries that link, but it
adds visible words ("Open in Google Maps"), so it is deliberately OMITTED here per
the task's "no new visible words" instruction. The iframe adds zero visible words
(no text content; `title` is an attribute, not copy) and `data-chrome` excludes the
whole block from the word-diff input.

| Map gate | Result |
|---|---|
| iframe present exactly once in `<main>` | 1 |
| src EXACTLY the homepage embed URL | byte-identical to `dist/index.html` map src (Astro renders the source `&amp;` as raw `&` in dist — the first verifier run failed on the `&amp;` string; fixed to compare the actual URL + equality against the homepage dist src) |
| title | "Map: 3560 Work Dr, Fort Myers, FL 33916" (attribute, not visible copy) |
| wrapper | `.map-wrap[data-chrome]` (same as homepage) |
| placement | after Contact Details `</table>`, before "What to Have Ready When You Call" |
| "Open in Google Maps" link | absent (deliberate, see above) |
| zero visible words | iframe title not in visible text (tags stripped) |
| lazy-loaded | `loading="lazy"` (same as homepage) |
| Contact Details table | UNCHANGED — still 4 rows, NO street address row (gates now measure VISIBLE text, not raw markup, because the iframe title attribute legitimately carries the address) |
| phone-only | still NO form, NO email |
| schema | UNCHANGED (ContactPage, NO Service node) |
| word-diff | still SET 0/0 (verifier now 83 PASS, was 75; +8 map gates) |
| **verifier** | **exit 0, 83 PASS, FAILURES: none** (re-run twice after the map edit) |
| sibling re-run | about verifier exit 0, FAILURES: none |

Overflow (probe `qa/probe-contact-map.py`, own server :8915, killed by PID after;
results in `qa/shots/contact-map/probe.json`): iframe rects measured by the
LINE-RECT method, NOT scrollW alone (standing lesson from the disclaimer 320px
catch): 1440 → iframe [155, 1285] 1130×420, wrap right 1286; 390 → iframe
[25, 365] 340×420, wrap right 366; 320 → iframe [25, 295] 270×420, wrap right 296.
Right edge inside the viewport at all three sizes; scrollW == viewport at all
three sizes. The only element with a right edge past the viewport is the hero-rings
SVG (1580/530/460) — clipped by intentional `.hero { overflow: hidden }`, same as
every page, not a defect. Tap targets unchanged (header 186×48, hero 277×56,
closing 277×56, float 301×59); mobile menu opens at 390.

Screenshots viewed with my own eyes (`qa/shots/contact-map/`: cm-1440-full +
cm-1440-top, cm-390-top, cm-320-top, cm-390-menu, cm-390-map, cm-320-map,
cm-1440-map-slice): Contact Details table intact (4 rows, no address row); map
block directly below it, full container width, rounded corners, 420px tall, NO
heading above it; "What to Have Ready" follows with the integrator-installed
technician photo rendering. Hero clean at 390/320, menu opens.

**HONEST LIMIT — map tiles NOT renderable in this VM's headless Chromium:**
the map box renders DARK (the `.map-wrap` ink background) in every local
screenshot because headless Chromium cannot reach google.com here — direct
navigation to the embed URL fails with `net::ERR_TUNNEL_CONNECTION_FAILED`
(proven), while curl reaches it (301/200). The HOMEPAGE map — the already-accepted
reference embed, same iframe, same src — renders as the EXACT SAME dark box in
this environment (`qa/shots/contact-map/home-map-check.png`), so the dark box is
the environment's network block, NOT an embed defect. The embed itself is proven
correct (src byte-identical to the homepage's, rects inside the viewport, iframe
present). **Live tile rendering still needs one real-browser check (parent's
cloud-browser route) before anyone calls the map visually confirmed.**

Concurrency note: the image integrator is LIVE with uncommitted edits in this
very file (its 3 image hunks: alt text + width/height on the hero/ready/areas
imgs). Pre-edit diff captured (`/tmp/contact-diff-before.txt`): only the
integrator's 3 hunks. Post-edit diff: those 3 hunks UNCHANGED (only line numbers
shifted) + my 1 map hunk as the only NEW hunk. Re-read after the build: map edit
still present at lines 150-151, NOT clobbered. NOTHING committed (parent commits
after the integrator lands). `qa/PROGRESS.md`, `src/pages/index.astro` and all
other coordinators' files untouched. Probe script `qa/probe-contact-map.py` left
uncommitted (helper).

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| contact-areas.jpg | 480x273 | x2cECG1pOBg @ f006 (t≈25) | A flooded deck and lounge chair at a home in North Fort Myers | INSTALL as-is |
| contact-hero.jpg | 480x360 | ANsiGdDGyT8 @ f007 (t≈30) | A SERVPRO technician holding a tablet beside a Sunbelt Rentals truck and a SERVPRO wrapped truck at a Fort Myers home | INSTALL as-is |
| contact-ready.jpg | 640x360 | GUecuymrTVM @ f009 (t≈80) | An empty apartment being dried with a technician, dehumidifiers and air movers | INSTALL as-is |

## Images (full-res batch 2) — areas figure HELD, 2026-11-30 <!-- images-fullres-batch2 -->

`contact-areas.jpg` (480x273) HELD — the new cloud-browser frame
(x2cECG1pOBg @ 0:25, 360p max) is the WRONG scene: a flooded street
between mobile homes, no deck and no lounge chair, so it cannot match the
alt ("A flooded deck and lounge chair at a home in North Fort Myers"). The
installed 480x273 IS the correct scene (flooded deck + lounge chair, white
frame, floral cushion, wooden table) and is already watermark-free — the
round-2 crop excluded the FOX 4 bug (verified by viewing the installed file
at 100%). NO illustration installed: the slot already holds a correct real
photo (the owner's illustration order covers slots with NO good real frame;
pilot precedent — areas-hero standby not installed for the same reason).
FLAGGED for the parent: if a sharper deck/chair frame is ever wanted, it
needs a different moment/video — or the parent's explicit call to illustrate
over a correct real photo. The installed file stays. Verifier re-run exit 0.
Full batch-2 report: `qa/FINDINGS-fullres-batch2.md`.

## Images (full-res batch 3) — hero FLAGGED (not changed), 2026-11-30 <!-- images-fullres-batch3 -->

`contact-hero.jpg` FLAGGED, NOT changed. The INSTALLED 480x360 frame IS the
dissolve-ghosted frame: the technician's face is doubled and the truck
scene shows through him — a real defect, live since the round-2 install.
The video ANsiGdDGyT8 has NO clean frame of the intended scene (tech +
tablet + Sunbelt truck + SERVPRO truck): 30s loads black, ~32s is the
ghosted dissolve (checked across all 10 look.0.jpg shots). The clean 28s
frame shows only the SERVPRO wrapped truck + tech walking, and the truck
door carries a third-party phone number "480-503-2090" (Phoenix area code)
legibly. A phone-free tight crop IS possible ((0,0,850,638) of the 022807
player frame: truck front + tech, phone at x~880 excluded) but it changes
the scene and drops the "Fort Myers home" claim — the parent's call (tight
crop / illustration / new-video hunt). The ghosted frame stays until he
decides. Full batch-3 report: `qa/FINDINGS-fullres-batch3.md`.

## Contact-hero fix — ghosted frame replaced, 2026-11-30 <!-- images-contact-hero-fix -->

Parent's decision (option i): install the phone-free tight crop of the clean
28s frame. Installed 2026-11-30 ~02:45 PKT: `public/images/contact-hero.jpg`
480x360 ghosted frame replaced with the (0,0,850,638) crop of the 022807
player frame (ANsiGdDGyT8 @ 28s, 1080p) — SERVPRO wrapped truck front with
the technician walking beside it, 850x638, JPG q85, no upscaling.
Third-party phone "480-503-2090" (x~880 in the player frame) excluded by
measured rows (30px margin); verified at 100% on the installed file: NO
phone digits anywhere, no player chrome, no cursor, no watermark, no banner.
The SERVPRO logo on the truck hood is visible — vehicle branding inherent
to the photo, same class as the batch-2 TRAMEX and batch-3 Dri-Eaz equipment
labels (disclosed, not a channel watermark).
ALT CORRECTED to match the photo: "A SERVPRO wrapped truck with a
technician walking beside it" (was: "A SERVPRO technician holding a tablet
beside a Sunbelt Rentals truck and a SERVPRO wrapped truck at a Fort Myers
home" — no tablet, no Sunbelt truck, no Fort Myers home in the new scene).
width/height updated to 850/638 in `src/pages/contact.astro`.
Reuse: 0 exact md5 vs the 99 PHP images (nearest aHash 20) and vs the 106
installed Astro images (nearest 15). EXIF ImageDescription only, no GPS,
no XMP.
Verification: `npm run build` exit 0 (34 pages); `qa/verify-contact.py`
exit 0, FAILURES: none; Playwright probe (server :8934, killed by PID):
overflow 0 at 1440/390/320, hero loads complete at natural size 850x638;
desktop hero-zone + mobile-390 top viewed — hero renders sharp, no
ghosting, no defects. Full record: `qa/FINDINGS-contact-hero-fix.md`.

## Images (full-res batch 8) — 1 installed, 2026-11-30 <!-- images-fullres-batch8 -->

`contact-ready.jpg` replaced 640x360 with a 1351x760 full-res frame
(GUecuymrTVM @ 83s, 2160p 4K, cloud-browser batch 8). Empty apartment being
dried, technician in a yellow shirt, blue dehumidifier + two air movers at
right; sharp, well-lit; same scene as the installed file, much sharper. The
80s frame carried hover-state player chrome (progress bar, "Day 6 - Drying"
chapter pill, play button), so 83s was used; the crop (62,0,1413,760) ends
above the bottom-edge progress bar (seek dot y~762, verified by viewing the
bottom 40 rows at 2x). RCR branding on the cap + shirt (same video as
how-it-works-hero — already disclosed there); DRI-EAZ branding on the
dehumidifier (in-scene equipment branding). Alt unchanged. Reuse net: 0
exact md5 vs the 99 PHP images (fresh disk reads), no close aHash flags.
`width`/`height` on the img tag set from the real size. Verifier exit 0.
Full batch-8 report: `qa/FINDINGS-fullres-batch8.md`.
