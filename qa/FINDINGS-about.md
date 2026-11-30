# FINDINGS — /about/ (page 30, ABOUT PAGE) — 2026-11-30 ~03:46 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 4 files: `src/pages/about.astro`, `src/data/about-schema.json`,
`qa/verify-about.py`, `qa/FINDINGS-about.md`.
Build is 31 pages.

## Source
`paste-about-2026-11-30.md`, read fully (header notes first). Title "About Fort Myers Water
Damage Restoration Pros | 24/7" (**53** chars), meta 134, H1 "About Fort Myers Water Damage
Restoration Pros: Who Answers the Phone", canonical /about/, breadcrumb visible (**TWO items** —
see below).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly after it — same
  as pages 1–6, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29 and 31; NO separate intro section, NO second
  intro-cta button) + 4 content H2s + FAQ H2 = **5 H2s** (NO closing H2 — see the
  "Call-to-Action" label note below); H3 **14** (6 FAQ + 8 chrome); tables **2** (leave-to-trades
  2×3, areas 2×7); numbered lists **0** (none on this page); bullet lists **3** in `<main>`
  (what-we-do 7 + how-we-work 5 + guides 6).
- Schema: pasted JSON extracted **PROGRAMMATICALLY** from the paste file (regex for the line that
  is exactly `{` → json.loads → `src/data/about-schema.json`, no hand transcription, per the
  page-11 lesson). **Main node is AboutPage (NOT WebPage)** — the only page on the site with
  AboutPage; it carries `"about": {"@id": "https://fortmyerswaterdamagerestoration.us/#org"}`.
  **There is NO Service node on this page** — none added. AboutPage **HAS "name" but NO
  "description"** — no description added. FAQPage keeps `isPartOf` #webpage. **FAQPage has SIX
  questions (not 8)** — gate on 6==6. **BreadcrumbList has TWO items ONLY:** Home (/) > About
  Fort Myers Water Damage Restoration Pros (/about/) — schema verbatim. No address node, no
  byline, no geo-tags.
- **SCHEMA WRAPPER (structural only, no content change):** the pasted JSON arrived as a BARE ARRAY
  (`[{...},{...},{...}]`) with no `{"@context":"https://schema.org","@graph":[...]}` wrapper. The
  saved paste file wraps it in `{"@context","@graph"}` with IDENTICAL nodes/values (a bare array
  is not valid JSON-LD on its own). The verifier compares NODES, not the raw string, and documents
  the wrapper. Caution recorded: the `## JSON-LD schema` section heading line itself contains
  `{"@context","@graph"}` in its text, so a naive `index('{')` grabs the heading, not the JSON —
  the extractor and the verifier both anchor on the line that is exactly `{`.
- NO byline on this paste — it arrived with a date line (no name) at the top, STRIPPED per the
  standing rule; nothing appears on the page or in schema (verifier gates: no "sheza", no "page
  tags", no "nov 30, 2026").
- KEYWORD PLAN (Primary / Secondary / Tertiary) at the top of the paste is SEO METADATA ONLY — NOT
  rendered, NOT in schema, words EXCLUDED from the word-diff (documented in the verifier, same as
  the keyword plan on pages 15, 21, 22, 23, 24, 25, 26, 27, 28, 29 and 31). The labels "Primary
  keyword" / "Secondary keyword" / "Tertiary keyword" occur nowhere in the built page (verifier
  gate). **NOTE (keyword phrases, new on this page): unlike pages 15/21/22, the PRIMARY phrase
  "Fort Myers water damage restoration" DOES occur in the body copy itself (the lede: "Fort Myers
  water damage restoration pros, answered 24/7..."), and the SECONDARY phrase "Lee County water
  damage restoration" DOES occur in the H2 "Lee County Water Damage Restoration: Areas We Serve" —
  so neither is gated absent here. Only the TERTIARY phrase "24/7 water damage help Fort Myers"
  is gated absent.** Documented in the verifier.
- FAQ heading is the single word **"FAQ"** as pasted (NOT "Frequently Asked Questions") — render as pasted.
- This paste HAS a "## H1:" section heading — the H1 words come from it, so no table-derived H1
  addition was needed in the verifier.
- **TWO sub-labels:** "What we do" and "What we leave to other trades" are standalone lines inside
  the first H2 section, introducing a bullet list and a table. Each renders as a BOLD LABEL
  (`<p><strong>...</strong></p>`, NOT a heading tag), following the "At a glance" precedent on
  pages 9–11 and the sub-labels on pages 26, 27 and 29 — the paste gives no heading marker. The
  parenthetical "(bold label, not a heading — see header note)" after each label in the paste file
  is a builder annotation, NOT content — excluded from the word-diff (documented in the verifier,
  same exclusion as page 26). The annotation carries the file's only two em dashes in the content
  region; neither reaches the page (dist has 0 em/en dashes).

## Verifier — `qa/verify-about.py` exit 0, ALL PASS
(75 PASS; sibling verifiers areas + cape-coral + insurance + cost + commercial +
first-hour-checklist also re-run exit 0):
page words 821 vs paste 796; word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste
words only: breadcrumb "Home" ×1, current-item words, H1 words, buttons, "Call 239-356-3708" ×3);
0 em/en dashes; FAQ 6 visible == 6 schema, text == schema 6/6, no `<details>`, no links in FAQ
answers; contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).

## Playwright probe — ALL PASS (own server :8915 serving dist/, killed by PID after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; at 320 the two tables measure 270px
inside their `.table-wrap` swipe containers — page scrollW stays 320, same pattern as
commercial/cabinets/first-hour-checklist/insurance/cape-coral/areas, not a defect. Real tap targets
≥44px (header Call 186×48, hero 277×56, closing 277×56, float-call 301×59). Mobile menu opens at
390 (verified True + screenshot). H1 measures 581×336 at 1440 (5 lines, accent on "Who Answers
the Phone").

## Screenshots viewed with my own eyes
Desktop full in 9 true PIL slices, 7,549px tall; 390 top, 320 top, 390 menu: hero (TWO-item
breadcrumb — Home link white, current plain, NO "Service Areas" crumb; eyebrow; H1 wraps cleanly
to 5 lines, accent on "Who Answers the Phone", phone tel-linked in lede, hero Call button +
"Answered 24/7." note, hero-photo empty state + badge), first H2 (bold label "What we do", all 7
bullets, bold label "What we leave to other trades"), leave-to-trades table (all 3 rows), How We
Work (all 5 bullets + closing paragraph), Guides H2 + intro + all 6 bullets (incl. the long
statutes bullet with FEMA's), areas table (all 7 rows, plain text), FAQ 6 all open ("FAQ" heading,
H3 in the distinct color), closing CTA (paragraph only, centered, + Call button — NO
"Call-to-Action" heading, per the owner's order), footer 4 cols (address once), bottom copyright
line. **Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour,
same as every other page.)

## Own catch (verifier-side, fixed in-round)
First verifier run failed 2 gates: SET removed `['**what', 'do**', 'trades**']`. The Markdown bold
markers `**` around the two sub-labels in the paste file are not page words — the page renders
"What we do" / "What we leave to other trades" as plain bold text without asterisks. Fixed by
stripping `**` in the verifier's content prep (same fix as pages 26/27 — "page correct, tokenizer
wrong"). Page content was correct throughout; re-run exit 0.

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]` annotations. All 11
   mentions were left PLAIN TEXT per the standing rule, counted FROM THIS paste file only
   (grep-verified before building): how it works (1) + the service areas page (1) + the contact
   page (2: "the contact page lists what to have ready" in the areas section + "see the contact
   page" in FAQ 6) + the 7 area names in the areas table's "Local page" column (Fort Myers as
   "Water damage restoration, home page" — no dedicated /fort-myers/ page; Cape Coral, Lehigh
   Acres, North Fort Myers, Fort Myers Beach, Estero, Bonita Springs). Verifier gate enforces it:
   the only internal href inside `<main>` is `/` (breadcrumb Home). Same pending owner decision
   as the twenty-four earlier link-free pages — the link-free pages are now **TWENTY-FIVE**.
   (Running total: the parent's corrected base is 165 mentions at 17 pages; +13 (page 24) +11
   (page 25) = 189 at 19 pages — pages 26–29 and 31 counts are in the parent's records, so no
   grand total is stated here.)
2. **NO trust strip on this page.** The paste carries NO trust line at all, so no trust-strip section
   was invented (same as the other area pages and commercial/cabinets/floors/appliance-leak/cost/
   insurance). Hero still carries the Call button + "Answered 24/7." note + badge.
3. **NO "At a glance" table** — none in the paste, none invented.
4. **"Call-to-Action" heading NOT rendered** — per the owner's order 2026-11-30 ~03:13 PKT ("esi intro
   ctr final ct esi cheezye jo hisa na ho nikal do simple"): paste-structure labels are NOT content.
   The closing CTA is JUST the paragraph inside the closing band with the Call button — NO
   "Call-to-Action" heading above it, and NO separate "Call 239-356-3708 · Answered 24/7..." closing
   line. The words "Call-to-Action" are excluded from the word-diff (documented in the verifier), and
   there is NO closing H2 on this page (H2 count is 5, not 6).
5. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT, "har intro kye baad
   call button lazmi"):** built in from the start on /about/: the intro is ONE paragraph and lives
   in the HERO as the lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29
   and 31. NO separate intro section and NO second intro-cta button (verifier gates both: hero block
   has the btn-call after the lede; "intro-cta" occurs nowhere).
6. **THIS PAGE IS THE FIRST WITH AboutPage SCHEMA.** If the parent folds schema types into any
   sitewide validator, AboutPage (no Service node, "about" → #org) must be allowed alongside
   WebPage — a "WebPage-or-Service on every page" assumption would false-flag this page.

## Verifier note — breadcrumb words ARE paste words here
The paste body DOES contain standalone "home" (2x by the verifier's tokenizer: "Water damage
restoration, home page" in the areas table, plus one more in the body copy), and every
current-item word ("about" 6x, "fort" 11x, "myers" 11x, "water" 18x, "damage" 8x,
"restoration" 4x, "pros" 2x) is a paste word — so NO breadcrumb exclusion is needed, unlike
pages 14 and 20. (The brief's worry that "home" might be 0x was wrong: the areas table's "home
page" cell is a standalone "home" token.) Documented in `qa/verify-about.py` and in the page
source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator: `about-hero.jpg` (hero, 880×660),
  `about-work.jpg` ("Who Handles Water Damage..." section, 1120×640),
  `about-guides.jpg` ("How the Guides on This Site Are Written..." section, 1120×640).
  Hero renders the marked empty state; section figures render only when the file exists. No image
  sourced or installed by this build. Alt texts written with NO em dashes (per the page-19 lesson —
  alts land in dist once images install). Geo-tag: none on this page.

## Files
- `src/pages/about.astro`, `src/data/about-schema.json`, `qa/verify-about.py`,
  `qa/FINDINGS-about.md` — committed locally. Evidence: `qa/shots/about/` (ab-1440-full.png +
  9 slices, ab-1440-top, ab-390-top, ab-320-top, ab-390-menu, probe.json). Probe script
  `qa/probe-about.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image integrator (in-flight);
  editing it now risked clobbering their changes, so the page-30 entry (plus pages 8–29 + Call-button
  rule + labels rule) still needs folding in after the integrator lands. The paste file stays untracked
  (parent batches paste files later). No other coordinator's files touched (pages 25–29 and 31 builders
  were working in parallel; my build saw 31 pages).

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| about-guides.jpg | 640x360 | GUecuymrTVM @ f015 (t≈140) | A technician holding a phone showing a photo of a moisture meter reading | INSTALL as-is |
| about-hero.jpg | 336x252 | 0INQhLXmkCs @ f006 (t≈25) | An orange air mover on a concrete slab floor | INSTALL, alt corrected: no blue dehumidifier visible, orange air mover only (see INSTALL-VERDICTS.md) |
| about-work.jpg | 480x260 | 5Vl67YD38fQ @ f005 (t≈20) | Two workers in a basement room with an orange wet vacuum and a green dehumidifier and flood cut baseboards | INSTALL as-is |

## Images (full-res pilot) — 2026-11-30, local only <!-- images-fullres-pilot -->

Full-resolution photo replaces the round-2 fallback. Source: cloud-browser screenshot of YouTube video 0INQhLXmkCs at 0:25 (1080p), player frame cropped to 4:3 (335,160,1031,682). Old 336x252 → new 696x522 (2.07x linear). Correction to the browser task's report: the shot's player reads 0:25, not 0:24 as claimed. BURNED-IN PHONE/LOGO VERDICT: the source video has "866-869-4167" + a "FLOOD DAMAGE PRO" logo + a "Specialized Equipment" banner burned in throughout — all three are fully legible in the raw screenshot. The installed crop excludes all three (number y95-150, banner top y688, logo x>1240 all outside the crop box); verified absent at 100% zoom. The small "Flood Damage Pro" sticker on the air mover body itself remains, as in the round-2 fallback — equipment branding on the machine, not an overlay. QA by viewed pixels at 100%: sharp, scene matches the alt (orange RIDGID air mover on a concrete slab floor), no captions, no overlays. Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads), nearest aHash dist 19. EXIF: ImageDescription only, no GPS, no XMP. Alt unchanged; img tag width/height set from the real file size. Verifier exit 0; overflow 0 at 1440/390/320; image loads (naturalWidth 696). Install script: `qa/images/install-fullres-pilot.py`. Full pilot report: `qa/FINDINGS-fullres-pilot.md`.

## Images (full-res batch 1) — about-work HELD, 2026-11-30 <!-- images-fullres-batch1 -->

`about-work.jpg` (480x260) was NOT replaced. The batch-1 capture
(5Vl67YD38fQ @ 0:21, 480p max) is not genuinely better by viewed pixels: same
480p source, the crouching worker's arm is motion-blurred mid-swing and the
standing worker's face is a smeared blob, while the installed frame (same
video, t≈20) shows both workers still and clean. The screenshot is a 1.37x
upscale of the 480p source, so there is no honest resolution gain either. The
installed file stays; a better frame needs a different video or a still moment
from this one. Verifier exit 0 (unchanged). Full batch-1 report:
`qa/FINDINGS-fullres-batch1.md`.

## Images (full-res batch 6) — guides figure installed, 2026-11-30 <!-- images-fullres-batch6 -->

`about-guides.jpg` replaced 640x360 with a 1458x820 full-res frame
(GUecuymrTVM @ 143s, 2160p 4K, cloud-browser batch 6). Technician in a
yellow shirt holding a phone showing a photo of a moisture meter reading,
the meter beside the phone; phone screen sharp. The burned-in 'Cat1
water...' overlay at 140-141s was avoided by using 143s. Background dark
but phone screen sharp; no banner/watermark. Staged crop viewed at 100%
before install. Alt unchanged. `width`/`height` on the img tag set from
the real size. Verifier exit 0. Full batch-6 report:
`qa/FINDINGS-fullres-batch6.md`.

## Images (illustration round 2) — 2026-11-30 ~11:10 PKT

`about-work.jpg` ILLUSTRATION INSTALLED: 480x260 (480p round-2 frame,
motion blur, smeared faces) → 1200x650 flat-3D illustration, honestly
labelled (NOT a photo). Two workers in a basement room with an orange wet
vacuum and a green dehumidifier and flood cut baseboards. Two hunt rounds
found no good real frame (primary nRDLMvTDk7g vertical with burned-in text
banners; alternate xwnLqVPS4Bk single-presenter demo). Alt unchanged. EXIF
ImageDescription only, no GPS/XMP, no AI metadata (fresh PIL save). Probe
FAILURES: none (overflow 0 at 1440/390/320; figure loads at 1200x650;
desktop + mobile screenshots viewed, all subjects whole). Full report:
`qa/FINDINGS-illustration-round2.md`.
