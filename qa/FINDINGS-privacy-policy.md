# FINDINGS — /privacy-policy/ (page 32, LEGAL PAGE) — 2026-11-30 ~03:55 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 3 files: `src/pages/privacy-policy.astro`,
`qa/verify-privacy-policy.py`, `qa/FINDINGS-privacy-policy.md`. **NO schema file.**
Build is 34 pages (my page + the other coordinators' in-flight pages, incl. /terms/).

## Source
`paste-privacy-policy-2026-11-30.md`, read fully (header notes first). Title
**"Privacy Policy | Fort Myers Water Damage Restoration Pros" (57 chars, DERIVED)**,
meta **141 chars (DERIVED)**, H1 "Privacy Policy", canonical /privacy-policy/,
breadcrumb visible (**TWO items** — see below).

## THIS IS A LEGAL PAGE — it differs from all 31 built pages
- **NO JSON-LD AT ALL.** The paste ends "Schema (JSON-LD)" + "No schema on this
  page (noindex page, by design)" — those two lines are paste-structure markers:
  NOT rendered, excluded from the word-diff (documented in the verifier). There is
  NO `src/data/privacy-policy-schema.json` and ZERO `application/ld+json` blocks
  on the page (verifier gates both, plus no "ld+json" string anywhere).
- **`<meta name="robots" content="noindex, follow">`** — exactly one robots meta
  (verifier gates the exact string + count 1).
- **NO sitemap entry:** `astro.config.mjs` has NO sitemap integration, so there is
  currently no sitemap to exclude this page from (verifier gates: no sitemap.xml
  in dist — or, if one ever appears, privacy-policy must not be in it). No
  sitemap was created.
- **NO field table in this paste** (no title/meta counts), **NO keyword plan**,
  **NO FAQ.** Title + meta are DERIVED CHROME (not paste words, never in the
  word-diff — the word-diff reads `<main>` only, and title/meta live in `<head>`):
  title = page name + brand (57 chars); meta = the first paragraph trimmed to
  141 chars, parenthetical definitions dropped for length, wording otherwise
  verbatim from the first paragraph ("This Privacy Policy explains what
  information Fort Myers Water Damage Restoration Pros collects when you visit
  the Site or call 239-356-3708."). Both documented in the page source comment.
- **NO closing CTA band:** this paste has NO closing CTA paragraph — it ends with
  the "Contact us" section + the "Related pages" line. No closing band and no
  extra Call button were added beyond the hero-cta (verifier gates: no
  `section--dark closing`, exactly ONE btn-call in `<main>`).

## Content
- ONE intro paragraph (goes in the HERO as the lede, hero-cta Call button directly
  after it — same as pages 1–6, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29 and 31;
  NO separate intro section, NO second intro-cta button) + **14 content H2s**
  (NO FAQ H2, NO closing H2); H3 **8** (chrome only: 3 mobile-menu + 5 footer);
  tables **0**; numbered lists **0**; bullet lists **5** in `<main>` (23 items:
  give-us 5 + auto 4 + use 6 + share 5 + choices 3).
- "Answered 24/7" (paste content) renders visibly in the hero as the hero-note
  AND the hero-badge, included in the word-diff. "Last updated: November 19, 2026"
  (paste content) renders visibly as a second hero-note line right under it,
  included in the word-diff.
- "Your choices" renders as 3 bullets + "To make a request, call 239-356-3708."
  as its own paragraph — the same rendering as the live PHP site
  (`site/data/privacy-policy.php`: a `ul` of 3 items, then a `p`). Same pattern
  for the other four colon-led groups (bullets) and their closing paragraphs.
- "Contact us" block renders as pasted (brand line, service-area line, phone line
  with the phone as a tel link — same visible text — plus the "Related pages"
  line as plain text). The contact section closes the page as pasted.
- The header HTML-comment block in the paste file is NOT paste content and is
  excluded from the word-diff input (documented in the verifier).

## Verifier — `qa/verify-privacy-policy.py` exit 0, ALL PASS
(69 PASS; sibling verifiers contact + areas + about + how-it-works also re-run
exit 0):
page words 876 vs paste 868; word-diff SET 0/0, MULTISET removed 0 (inserted =
repeats of paste words only: "privacy" ×1, "policy" ×1, "call" ×2,
"239-356-3708" ×2, "answered" ×1, "24/7" ×1); 0 em/en dashes; contrast all
pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 / 7.47:1).

## Playwright probe — ALL PASS (own server :8915 serving dist/, killed by PID after)
scrollW == viewport at 1440/390/320, wide [] at 1440 and 390; lede box measured
24–366 at 390 and 24–296 at 320, lede scrollWidth == clientWidth at both
(the long domain token breaks via the stylesheet's `overflow-wrap: break-word`,
same rule that covers the disclaimer lede). The only element with
scrollWidth > clientWidth is the hero SECTION (530 at 390, 460 at 320) — the
560px hero-rings SVG clipped by `.hero { overflow: hidden }`, intentional and
identical on every page (document scrollWidth stays == viewport). Real tap
targets ≥44px (header Call 186×48, hero 277×56, float-call 301×59; no closing
button on this page — there is no closing band). Mobile menu opens at 390
(verified True + screenshot). H1 measures 581×67 at 1440 (one line).
Own slip, fixed in-round: the first probe-server start backgrounded the whole
`&&` chain, so `/tmp/pp-server.pid` held the wrong PID and the first kill
missed the server — the real PID (4341, from `ss -ltnp`) was killed after,
server confirmed stopped. Kill-by-PID only, same standing lesson.

## Screenshots viewed with my own eyes
Desktop full in 10 true PIL slices, 8,768px tall; 390 top, 320 top, 390 menu:
hero (TWO-item breadcrumb — Home link white, current plain; eyebrow; H1 one
line; lede with tel-linked phone, hero Call button + "Answered 24/7." +
"Last updated: November 19, 2026" lines, hero-photo empty state + badge),
all 14 sections in order (bullets, closing paragraphs, "Your choices" 3 bullets
+ request paragraph, "Children's privacy", "Links to other websites", "Changes
to this policy", "Contact us" closing the page — NO closing CTA band), footer
4 cols (address once), bottom copyright line. **Defects: NONE.**
(390/320px floating-pill overlap of the hero button while scrolling is the known
fixed-element behaviour, same as every other page.)

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]`
   annotations. All **3 mentions** were left PLAIN TEXT per the standing rule,
   counted FROM THIS paste file only (grep-verified before building): all 3 sit
   in the "Related pages" line — **Terms of Use, Disclaimer, Contact**. External
   names (FEMA, the National Flood Insurance Program, Lee County government
   pages) stay plain text too — the paste carries no URLs for them, so no hrefs
   were added. Verifier gate enforces it: the only internal href inside
   `<main>` is `/` (breadcrumb Home). Same pending owner decision as the
   twenty-five earlier link-free pages — the link-free pages are now
   **TWENTY-SIX**. (Running total: the parent's corrected base is 254 mentions
   across 25 pages — so with this page's 3, **257 mentions across 26
   link-free pages**.)
2. **NO trust strip on this page.** The paste carries NO trust line at all, so no
   trust-strip section was invented (same as the other pages with no trust
   line). Hero still carries the Call button + "Answered 24/7." note + badge.
3. **NO "At a glance" table** — none in the paste, none invented.
4. **NO "Call-to-Action" heading** — there is none in the paste at all; nothing
   was removed and nothing was added.
5. **CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT,
   "har intro kye baad call button lazmi"):** built in from the start on
   /privacy-policy/: the intro is ONE paragraph and lives in the HERO as the
   lede, so the hero-cta Call button ("Call 239-356-3708", `tel:+12393563708`)
   directly after it satisfies the rule — same as pages 1–6, 20, 21, 22, 23,
   24, 25, 26, 27, 28, 29 and 31. NO separate intro section and NO second
   intro-cta button (verifier gates both: hero block has the btn-call after
   the lede; "intro-cta" occurs nowhere; exactly one btn-call in `<main>`).

## NOTE — Layout robots support is NOT my file (do not lose it)
The `robots` prop support in `src/layouts/Layout.astro` (optional `robots?: string`
prop + `{robots && <meta name="robots" content={robots} />}`) was ALREADY in the
working tree, uncommitted, when I started — I did NOT write it and I did NOT
commit it (this commit is only my 3 files). This page is its first user and
depends on it: if the Layout change is ever reverted, the noindex meta silently
disappears (my verifier would fail on the next build, since it gates the exact
robots meta). Whoever commits Layout.astro must carry that hunk.

## Verifier note — breadcrumb words are NOT paste words here
The paste body contains standalone "home" **0x** (verified programmatically on
the content tokens — gate prints the count), so the breadcrumb paragraph is
stripped from the word-diff input ONLY (navigation chrome, established pattern
from pages 14, 20 and 24); the breadcrumb is still verified visible (Home link,
current plain). Documented in `qa/verify-privacy-policy.py` and in the page
source comment.

## Images
- Slots defined, UNFILLED, for the separate image coordinator:
  `privacy-policy-hero.jpg` (hero, 880×660),
  `privacy-policy-sharing.jpg` ("When we share information" section, 1120×640),
  `privacy-policy-choices.jpg` ("Your choices" section, 1120×640).
  Hero renders the marked empty state; section figures render only when the file
  exists. No image sourced or installed by this build. Alt texts written with NO
  em dashes (per the page-19 lesson — alts land in dist once images install).
  Geo-tag: none on this page.

## Files
- `src/pages/privacy-policy.astro`, `qa/verify-privacy-policy.py`,
  `qa/FINDINGS-privacy-policy.md` — committed locally. Evidence:
  `qa/shots/privacy-policy/` (pp-1440-full.png + 10 slices, pp-1440-top,
  pp-390-top, pp-320-top, pp-390-menu, probe.json). Probe script
  `qa/probe-privacy-policy.py` left uncommitted (helper).
- NOT updated: `qa/PROGRESS.md` — it is modified in the working tree by the image
  integrator (in-flight); editing it now risked clobbering their changes, so the
  page-32 entry (plus pages 8–31 + Call-button rule + labels rule) still needs
  folding in after the integrator lands. The paste file stays untracked (parent
  batches paste files later). No other coordinator's files touched
  (`src/layouts/Layout.astro` and `src/pages/index.astro` were already modified
  in the working tree by others — left alone).

## Gates table — privacy-policy page

| Gate | Result |
|---|---|
| word-diff vs paste | **0 inserted / 0 removed** (SET); multiset inserted are repeats only (eyebrow, badge, buttons, phone ×2) |
| H1 | 1 — "Privacy Policy" |
| title / meta | 57 / 141 chars, **derived** (no field table in paste) |
| robots | `<meta name="robots" content="noindex, follow">`, exactly 1 |
| JSON-LD | **0 blocks** (legal page, noindex by design); NO schema data file; no "ld+json" string |
| sitemap | no sitemap.xml in dist (no sitemap integration) |
| FAQ | none (no FAQ in paste) |
| H2 / H3 | 14 (all section headings, NO closing H2) / 8 (chrome only) |
| tables / lists | 0 tables; 0 numbered lists; 5 bullet lists, 23 items |
| overflow | 0 at 1440 / 390 / 320 (hero-rings clip is the intentional `.hero overflow:hidden`, same as all pages) |
| contrast | H2 8.36:1/9.11:1, H3 6.85:1/7.47:1, all pairs ≥ 4.5:1 |
| tap targets | header 186×48, hero 277×56, float 301×59 |
| mobile menu | opens at 390 (verified + screenshot) |
| links | **0 internal body links** in `<main>` (only breadcrumb `/`); 3 mentions all plain text |
| byline/date/tags | none on this paste — nothing to strip (gates still pass) |
| em/en dashes | 0 in dist; 0 in page source |
| form / email | none (as pasted) |
| street address | NOT in `<main>`; footer address exactly once |
| closing CTA band | none (paste has no closing CTA paragraph — none added) |
| **verifier** | **exit 0, 69 PASS, FAILURES: none** (siblings contact + areas + about + how-it-works re-run exit 0) |
| **probe** | exit 0 (own server :8915, killed by PID after) |

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| privacy-policy-choices.jpg | 499x360 | h-YUmmO8ZFs @ f011 (t≈100) | A couple in waders standing in floodwater surveying their flooded home in Bonita Springs | INSTALL as-is |
| privacy-policy-hero.jpg | 480x360 | COvfTSpnWrU @ f002 (t≈10) | A worker in a white protective suit tearing out a bathroom wall in a flooded home | INSTALL as-is |
| privacy-policy-sharing.jpg | 640x360 | GUecuymrTVM @ f007 (t≈60) | Two technicians working together at an electrical panel in an apartment building | INSTALL as-is |

## Images (full-res batch 4) — hero installed, 2026-11-30 <!-- images-fullres-batch4 -->

`privacy-policy-hero.jpg` replaced 480x360 with a 1027x770 full-res frame
(COvfTSpnWrU @ 20s, 1080p, cloud-browser batch 4). The ledger's t≈10 was
WRONG — 0:10 is a black fade-in; the bathroom scene runs ~0:16–0:40, 20s is
the cleanest frame. The browser claimed a small channel watermark
bottom-right — none exists in the pixels at 100%. ALT CORRECTED: the worker
is removing the bathroom vanity, not tearing out a wall. `width`/`height` on
the img tag set from the real size. Verifier exit 0. Full batch-4 report:
`qa/FINDINGS-fullres-batch4.md`.

## Images (full-res batch 5) — choices figure HELD, 2026-11-30 <!-- images-fullres-batch5 -->

`privacy-policy-choices.jpg` HELD (installed 499x360 file stays). The
batch-5 cloud-browser frame (h-YUmmO8ZFs @ 106s) is the same moment from the
same 360p-max video — the browser screenshot is an upscale of a 640x360
frame, so a crop from it has LESS effective detail (~454x360) than the
installed file. Display-size side-by-side
(`qa/images/stage-batch5/privacy-choices-side-by-side.jpg`, 1132x817) proves
no genuine gain; the installed framing (man's face more toward camera) is as
good or better. This slot needs a different (higher-res) video, not another
capture from h-YUmmO8ZFs. Full batch-5 report:
`qa/FINDINGS-fullres-batch5.md`.

## Images (full-res batch 10) — sharing held (no usable frame), 2026-11-30 <!-- images-fullres-batch10 -->

`privacy-policy-sharing.jpg` HELD (640x360 stays). The browser checked
~52s, 60-62s, 120s and 300s of GUecuymrTVM: at 60s the frame is damaged
drywall / two men moisture-mapping an apartment, at 120s a man in a
hallway, at 300s drying equipment. NO frame near 60s shows two
technicians at an electrical panel. The round-2 ledger timestamp was
WRONG - do NOT re-capture at t=60; this slot needs a DIFFERENT video.
Verifier exit 0. Full batch-10 report: `qa/FINDINGS-fullres-batch10.md`.

## Images (illustration round 2) — 2026-11-30 ~11:10 PKT

`privacy-policy-sharing.jpg` ILLUSTRATION INSTALLED: 640x360 (round-2
frame, ledger timestamp WRONG) → 1280x720 flat-3D illustration, honestly
labelled (NOT a photo). Two technicians working together at an electrical
panel in an apartment building. Two hunt rounds found no good real frame
(weak primary owXuIuCCnaw shows men STANDING/TALKING next to a closed SPAN
panel in a single-family new-build garage); round-2 research recommended
illustration fallback. Alt unchanged. Door numbers 101/102 are apartment
unit numbers, not a phone number; the tool bag at the bottom edge is slightly
cut (acceptable framing). EXIF ImageDescription only, no GPS/XMP, no AI
metadata (fresh PIL save). Probe FAILURES: none (overflow 0 at 1440/390/320;
figure loads at 1280x720; desktop + mobile screenshots viewed, technicians
and panel whole and legible). Full report:
`qa/FINDINGS-illustration-round2.md`.

## Images (illustration round 4) — 2026-11-30
- privacy-policy-choices (499x360 round-2 frame replaced) — **1200x866 flat-3D ILLUSTRATION installed**. Honestly labelled as an illustration, NOT a photo. Hunt round 3's browser capture found NO good real frame: primary R7WqzOkbHB0 (boats/interviews/aerials, WP watermark, no couple in waders), alternate VcsWETLR4ag (vlogger selfie/bike/boat/debris, no couple surveying a home). Per the owner's standing order, a 3D illustration was generated instead (couple in waders from behind, standing in brown floodwater, surveying their flooded single-story home, palm trees, overcast sky). Viewed at 100%: faces not visible (from behind), hands natural (on hips), no text, no logos, no phone (the mailbox's red flag is not text). ALT CORRECTED (explicit, areas-permits precedent): OLD "A couple in waders standing in floodwater surveying their flooded home in Bonita Springs" → NEW "A couple in waders standing in floodwater surveying their flooded home" — an illustration cannot show a specific place. EXIF ImageDescription only, no GPS/XMP, no AI metadata (fresh PIL save). Probe FAILURES: none (overflow 0 at 1440/390/320; figure loads at 1200x866, displays 1130x815 @1440, exact 499/360; desktop + mobile screenshots viewed, subjects whole and legible). Full report: `qa/FINDINGS-illustration-round4.md`.
