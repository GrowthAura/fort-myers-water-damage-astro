# FINDINGS — /terms/ (page 32, LEGAL PAGE) — 2026-11-30 ~04:00 PKT

**Verdict: READY — all gates pass, zero defects. Nothing pushed, nothing deployed. Local only.**
Commit: (see git log) — exactly 3 files: `src/pages/terms.astro`,
`qa/verify-terms.py`, `qa/FINDINGS-terms.md`. NO schema file (by design).
Build is 34 pages (dist/terms/index.html present).

## Source
`paste-terms-2026-11-30.md`, read fully (header notes first). The paste
arrived with NO byline, NO page-tags header, NO field table (no title/meta
counts supplied), NO keyword plan, NO FAQ. Paste word count: 687 by plain
split (that count includes the two schema-marker lines); 673 content words
by the verifier tokenizer after stripping the header comment block and the
two schema-marker lines (the 2 middle-dot tokens account for 675 vs 673).

## Legal page — how this page differs from all 31 built pages
- **NO JSON-LD AT ALL.** The paste ends "Schema (JSON-LD)" + "No schema on
  this page (noindex page, by design)" — those two lines are paste-structure
  markers: NOT rendered, excluded from the word-diff (documented in the
  verifier). There is NO `src/data/terms-schema.json` (verifier gates on its
  absence) and 0 JSON-LD script blocks on the page.
- **`<meta name="robots" content="noindex, follow">`** via the Layout
  `robots` prop. The prop support (`robots?: string`, conditional meta at
  Layout line 69) was ALREADY in the working tree, uncommitted, when this
  build started (a sibling coordinator's in-flight work — most likely the
  privacy-policy builder) — this page only USES the prop; `Layout.astro`
  was NOT edited here. Verified: no robots meta leaked onto any other page
  (contact/about/areas dist files: 0 matches; their verifiers re-run exit 0).
- **NO sitemap entry:** `astro.config.mjs` has NO sitemap integration
  (site + trailingSlash only), so there is currently no sitemap to exclude
  this page from — recorded here, no sitemap created. Verifier gates on
  `sitemap` being absent from the config and on no sitemap.xml existing in
  public/ or dist/.
- **Title + meta are DERIVED CHROME (not paste words), documented in the
  page source comment:** title "Terms of Use | Fort Myers Water Damage
  Restoration Pros" (**55** chars); meta is a verbatim prefix of the first
  paragraph cut at a word boundary, **151** chars ("These Terms of Use
  ("Terms") apply to your use of fortmyerswaterdamagerestoration.us (the
  "Site"), operated by Fort Myers Water Damage Restoration Pros"). Neither
  is in the word-diff.
- **H1 = the title line ("Terms of Use"), exactly 1.**
- **"Answered 24/7" renders visibly** as the first hero-note line (paste
  content, no period as pasted, in the word-diff). **"Last updated:
  November 19, 2026" renders visibly** as the second hero-note line (paste
  content, in the word-diff).
- First paragraph in the HERO as the lede, hero-cta Call button directly
  after it (standing call-button-after-intro rule, hero-lede pattern). NO
  separate intro section, NO second intro-cta button.
- **NO closing CTA band:** this paste has NO closing CTA paragraph (it ends
  with the "Contact us" section + the "Related pages" line) — no closing
  band added, no extra Call button beyond hero-cta. Exactly ONE btn-call in
  `<main>` (the hero one). The contact section closes the page as pasted.
- **"Related pages:" line renders as PLAIN TEXT** (paste carries NO link
  annotations — never infer links). See the flags section for the mention
  count. External names (FEMA, FloodSmart, Lee County pages) stay plain
  text too — no hrefs; the paste carries no URLs (verifier gates: no
  external ANCHOR hrefs).
- NO trust strip (none in paste, none invented). No "Call-to-Action"
  heading (none in paste). NO form, NO email.
- **Breadcrumb:** TWO items only (Home link, current "Terms of Use" plain).
  The paste body has standalone "home" **0x** (verified programmatically),
  so the breadcrumb paragraph is excluded from the word-diff input ONLY
  (navigation chrome, established pattern from pages 14/20/24); breadcrumb
  still gated visible. The header HTML-comment block in the paste file is
  NOT paste content — excluded from the word-diff input (documented).
- **Structure counted PROGRAMMATICALLY from the paste: H2 13** (What the
  Site is for; Services are agreed separately; Information on the Site;
  Acceptable use; Phone calls and messages; Intellectual property; Links to
  other websites; No warranties; Limitation of liability; Indemnity;
  Governing law; Changes to these Terms; Contact us — all 13 present
  verbatim, NO closing H2, NO FAQ H2); **H3 8** (chrome only: 3 mobile-menu
  + 5 footer; NO content H3, NO FAQ on this page); **bullet lists 1**
  (Acceptable use, 5 items); **tables 0; numbered lists 0.**
- The "Contact us" block renders as pasted: brand line, service-area line,
  phone as a tel link (same visible text, click-to-call), "Related pages"
  line. NO street address in it (as pasted — the real address lives in the
  footer chrome exactly once, nowhere in `<main>`).

## Verifier — `qa/verify-terms.py` exit 0, ALL PASS (70 PASS)
page words 676 vs paste 673; word-diff SET 0/0, MULTISET removed 0
(inserted = repeats of paste words only: eyebrow "Terms of Use" ×1);
0 em/en dashes (dist page AND page source, incl. comments); robots meta
present; 0 JSON-LD; H1 1; H2 13; H3 8; tables 0; numbered lists 0;
bullet lists 1; contrast all pairs ≥4.5:1 (H2 8.36:1 paper / 9.11:1 white;
H3 6.85:1 / 7.47:1). Sibling verifiers contact + about + areas re-run
exit 0 (FAILURES: none).

## Own catches (all verifier/probe-side, fixed in-round, nothing shipped wrong)
1. **"call" is 0x in this paste (only "calling" 2x) — NEW chrome-word
   exclusion.** The brief assumed the "Call 239-356-3708" button text was
   repeats of paste words, but standalone "call" never occurs in this paste,
   so the owner-ordered Call button + hero badge would have read as a false
   SET insertion. The button MUST stay (standing rule), so the verifier
   strips the hero btn-call anchor and the hero-badge div from the
   word-diff input ONLY (same kind as the breadcrumb exclusion); the phone
   number itself IS a paste word. Both elements are still gated visible.
   Documented in the verifier + page comment.
2. **External-href gate matched the canonical link.** The first run failed
   1 gate: `href="http` matched `<link rel="canonical"
   href="https://...">` (present on every page). Page was correct; the gate
   was fixed to anchor-only (`<a ... href="http`), re-ran exit 0.
3. **DIST RACE (known lesson):** the first probe run's 390/320 screenshots
   were 404 pages — a parallel coordinator's `astro build` wiped dist/
   mid-probe (the menu-toggle click then timed out: no toggle on a 404
   page). NOT a page defect. Waited for dist to be whole again (37 entries,
   no build running), re-ran the probe: exit 0, all real-page shots.

## Playwright probe — ALL PASS (own server :8914 serving dist/, killed by PID after)
scrollW == viewport at 1440/390/320, wide [] at all three; H1 measures
581×67 at 1440 (one line). Real tap targets ≥44px (header Call 186×48,
hero 277×56, float-call 301×59). Mobile menu opens at 390 (verified True
+ screenshot). No tables on this page, so no swipe-container note applies.

## Screenshots viewed with my own eyes
Desktop full in 6 true PIL slices, 7,461px tall; 390 top, 320 top,
390 menu: hero (TWO-item breadcrumb — Home link white, current plain;
eyebrow; H1 one line; lede verbatim; hero Call button + "Answered 24/7"
and "Last updated: November 19, 2026" lines; hero-photo empty state +
badge), all 13 sections with H2s in the distinct deep green and wide
lines, Acceptable use bullets (all 5), Contact us closing the page
(brand, service area, phone tel-linked, "Related pages: Privacy Policy ·
Disclaimer · Contact" plain text — NO closing CTA band), footer 4 cols
(address once), bottom copyright line. **Defects: NONE.**
(390/320px floating-pill overlap of body text while scrolling is the known
fixed-element behaviour, same as every other page. At 320 the long domain
in the lede wraps mid-word — normal long-word wrapping, scrollW stays 320.)

## Image slots — UNFILLED, for the image coordinator
- `terms-hero.jpg` 880×660 (hero)
- `terms-use.jpg` 1120×640 (Acceptable use section)
- `terms-contact.jpg` 1120×640 (Contact us section)
Alt texts hyphen-only, zero em/en dashes. NO geo-tags on this page
(sitewide rule: exactly 5 geo-tagged images overall, all 5 on the
homepage).

## Flags for the owner's call (NOT fixed — deliberately left for him)
1. **ZERO body links on this page.** The paste carries NO `[link → ...]`
   annotations. All **6 mentions were left PLAIN TEXT** per the standing
   rule, counted FROM THIS PASTE ONLY (grep-verified before building):
   Disclaimer ×2 ("See our Disclaimer for more" + Related pages), Privacy
   Policy ×2 ("explained in our Privacy Policy" + Related pages), Cost
   Guide ×1 ("Any cost ranges on the Cost Guide"), Contact ×1 (Related
   pages). Running links scope (from the parent's last known total of 254
   mentions across 25 link-free pages): **260 mentions across 26
   link-free pages** with this page added.
2. **"Related pages" names pages that may not exist yet** (Privacy Policy
   and Disclaimer are being built in parallel by sibling coordinators;
   Contact exists). No links invented — when the owner decides, these
   plain-text names are the link targets.
3. **No FAQ, no trust strip, no closing CTA band** — none in the paste,
   none invented. If he wants any of those here, wording must come from him.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| terms-contact.jpg | 640x224 | 0INQhLXmkCs @ f002 (t≈5) | Wet wood floors with black underlayment exposed and a section of planks removed | INSTALL as-is |
| terms-hero.jpg | 480x360 | ANsiGdDGyT8 @ f001 (t≈0) | A red building standing in floodwater in Fort Myers | INSTALL as-is |
| terms-use.jpg | 640x360 | DZI6TnF-fK4 @ f003 (t≈20) | A man standing in a doorway holding a tool with a blue pump at his feet and water on the floor | INSTALL, alt corrected: report description was copied from another moment; alt matches the delivered pixels (see INSTALL-VERDICTS.md) |

## Images (full-res batch 2) — contact figure installed, 2026-11-30 <!-- images-fullres-batch2 -->

`terms-contact.jpg` replaced 640x224 with a 1170x410 full-res frame
(0INQhLXmkCs @ 0:05, 1080p, cloud-browser batch 2). The browser rejected
this video (burned-in phone + logo throughout); the measured crop proves
otherwise: phone "866-869-4167" glyphs end y~74, FLOOD DAMAGE PRO logo
bottom y~101; crop (0,110,1170,520) starts below both (9px margin). Cursor
x~1230 excluded by the right edge (1170). Crop viewed at 100%: wet wood
floors + black underlayment + planks removed, no phone, no logo, no cursor.
Alt unchanged. `width`/`height` on the img tag set from the real size.
Verifier exit 0. Full batch-2 report: `qa/FINDINGS-fullres-batch2.md`.

## Images (full-res batch 4) — hero HELD, 2026-11-30 <!-- images-fullres-batch4 -->

`terms-hero.jpg` NOT changed. The new cloud-browser frame (ANsiGdDGyT8 @ 0s,
1080p) is a DIFFERENT scene from the installed frame: a red LOG CABIN in a
mountain valley with pines, unambiguously not Fort Myers. The installed
480x360 frame is a maroon street building standing in floodwater — a better
place fit. A genuinely Fort Myers flood shot needs a different video.
Verifier re-run exit 0. Full batch-4 report: `qa/FINDINGS-fullres-batch4.md`.

## Images (full-res batch 10) — use installed, 2026-11-30 <!-- images-fullres-batch10 -->

`terms-use.jpg` replaced 640x360 with a 1476x830 full-res frame
(DZI6TnF-fK4 @ 22s, 1080p, cloud-browser batch 10). Man standing in a
doorway holding a pole/tool, blue pump at his feet in the crawlspace
opening; same moment as the installed file, much sharper. The burned-in
'REMOVE WATER FROM CRAWLSPACE' banner at ~27s was avoided at 22s
(verified by viewing the staged crop at 100%). The top of the frame is
slightly overexposed (a plain white wall, same in the installed file)
and does not hurt the photo at display size. Bottom-right corner viewed
at 100%: no watermark. Alt unchanged. `width`/`height` on the img tag
set from the real size. Verifier exit 0. Full batch-10 report:
`qa/FINDINGS-fullres-batch10.md`.

## Images (hunt round 1) — 2026-11-30
- terms-hero (480x360 stays) — HELD. New video Wt9_L-6OxMc @ 50s (720p60 MAX, whole 1:03 clip checked): buildings standing in floodwater on a flat Florida street with palm trees, verified Fort Myers Ian footage. BUT the main building is BLUE with a white roof; the second building at right has an orange-red roof with beige walls — the alt's red building is only partially present as a roof. The frame is a hazy/foggy aerial/elevated view, not ground street level, 720p max. The delivered crop excludes the burned-in news banners (top/bottom strips viewed at 100%: no legible text). Display-size side-by-side (qa/images/stage-hunt1/terms-hero-side-by-side.jpg, 495x371) proves the installed file is the better hero: a sharp ground-level maroon street building standing in floodwater, exactly the alt. Alternate fieq9XD0CnI: dry post-storm aerials + a POST-STORM polaroid card with a small blurry red building — no clean floodwater street-building frame. Installed file stays; no re-capture needed.
