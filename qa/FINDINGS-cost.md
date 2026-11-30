# FINDINGS — /cost/ (page 20, Water Damage Restoration Estimate)

- Date: 2026-11-30 ~22:21 PKT. Local only, nothing pushed/deployed.
- Source: `paste-cost-2026-11-30.md` (FINAL paste, saved verbatim; date line + page-tags header stripped per the owner's standing rule; strings verified absent from the saved file, the page, and the schema).
- Commit: (local commit hash recorded at commit time; author Noorullahmian <noorullahchhachher3@gmail.com>).

## Verdict: READY — verifier exit 0 (81 PASS, FAILURES: none)

| Gate | Result |
|---|---|
| word-diff vs paste | 0 inserted / 0 removed (SET); multiset inserted are repeats only (title/H1/phone words) |
| H1 | 1 — "Water Damage Restoration Estimate in Fort Myers, FL: What Goes Into It and What to Ask" |
| title / meta | 58 chars / 151 chars, as pasted |
| canonical | /cost/ |
| FAQ | 10 visible == 10 schema, text == schema 10/10, always open (no `<details>` anywhere) |
| JSON-LD | 1 block, 0 parse errors, == paste @graph verbatim (values) |
| H2 / H3 | 8 (7 content + FAQ; NO closing H2) / 18 (10 FAQ + 8 chrome) |
| tables / lists | 2 tables (three-sizes 3x3 + same-leak 3x3, empty first header cell rendered blank as pasted); 1 numbered list (questions-to-ask, 8 steps, numbered 01-08); 3 bullet lists (what-goes-into 4 + line-items 7 + what-that-means 5) |
| overflow | 0 at 1440 (scrollW 1440, wide []) / 390 (scrollW 390) / 320 (scrollW 320; tables 375/358px inside .table-wrap swipe containers, established pattern) |
| contrast | H2 #14532D 8.36:1 paper / 9.11:1 white; H3 #93380E 6.85:1 / 7.47:1; body 9.45:1 / 10.31:1; hero white 17.51:1; CTA 10.05:1 — all ≥ 4.5:1 |
| tap targets | header 186x48, hero 277x56, closing 277x56, float 301x59 — all ≥ 44px |
| mobile menu | opens at 390 (class `open` confirmed, screenshot viewed) |
| links | 0 internal body links in `<main>` (breadcrumb Home `/` only); 0 self-links; 5 "See X" mentions all plain text |
| byline / date / tags | absent from page and schema (gated) |
| em/en dashes | 0 in dist HTML; 0 in source files after cleanup (see below) |

## Probe (Playwright, own server :8909, killed after)
- `qa/probe-cost.py` exit 0; `qa/shots/cost/probe.json` written.
- Desktop full-page screenshot 1440x10962, 13 slices — all viewed with my own eyes: hero (breadcrumb, eyebrow, H1, lede, hero Call button, empty hero slot + badge, float pill), H2 sections, both tables, 7 line-item bullets, 8 numbered steps 01-08, watch-for-pressure paragraph, mid-job + Florida-insurance sections, 5 practice bullets, 10 FAQ cards always open, closing CTA band (paragraph + Call button, NO heading), footer (address once, services/company/areas columns), bottom line. No defects.
- Mobile 390 top + menu screenshots viewed: header + hamburger, breadcrumb wrap, H1 wraps cleanly, lede readable, menu opens with full services list.

## Structure — as pasted (differences from earlier pages, all deliberate)
- ONE intro paragraph, in the HERO as the lede, hero-cta Call button directly after it — same as pages 1-6. That satisfies the owner's Call-button-after-intro rule; NO separate intro section, NO second intro-cta button (gated: "intro Call button directly follows the intro paragraph in the hero"; "NO separate intro section").
- NO trust line in the paste, so NO trust strip — nothing invented. FLAG for the owner (same as commercial/cabinets).
- NO "At a glance" table — nothing invented.
- Closing CTA heading "Call-to-Action" NOT rendered (owner's standing labels rule 2026-11-30 ~03:13 PKT) — closing band is JUST the CTA paragraph + Call button, NO heading, NO separate closing call line. Word-diff excludes the label (documented, same kind as the "Intro" label exclusion on page 19).
- "Same Leak, Two Outcomes" table: empty first header cell rendered blank as pasted — no label invented (gated).
- FAQ heading is "Frequently Asked Questions" as pasted (not "Common Questions About ...").
- Schema VERBATIM via programmatic extraction from the paste (never hand-transcribed): WebPage HAS name, NO description (do NOT add); Service NO description, NO mainEntityOfPage, serviceType exactly "Water damage restoration estimate and scope"; BreadcrumbList + FAQPage (isPartOf #webpage, 10 Q&As); areaServed all 7 cities incl. Fort Myers Beach; no address node (address lives on the homepage #org only); no geo-tags on this page (sitewide rule: exactly 5, all on homepage).

## Breadcrumb word-diff — exclusion CONFIRMED (like page 14)
- The paste CONTENT contains ZERO standalone "home" (verified programmatically on the content tokens: count 0; only "house", "homeowners"). The breadcrumb "Home" nav label is therefore excluded from the word-diff input ONLY (documented in the verifier + page source comment). The breadcrumb is still verified visible with its current item as paste words. Gate: 'breadcrumb "Home" is NOT a paste word (count 0 — exclusion applies, like page 14)' PASS.

## Flags for the owner (pending decisions, same as earlier pages)
1. LINKS: zero body links — the paste carries NO [link → ...] annotations; 5 mentions ("See appliance leaks", "as described in water removal", "This is the method behind structural drying", "See flood cleanup", "insurance and water damage claims") stay PLAIN TEXT per the standing rule. Links scope is now FOURTEEN pages, 128 mentions (his call; options widget already with him).
2. TRUST STRIP: none on this page (no trust line in the paste). If he wants one, the wording must come from him.
3. Image slots (3, UNFILLED — for the image coordinator): hero `cost-hero.jpg` 880x660 (alt: moisture readings being taken in a wet room before the estimate is written), `cost-sizes.jpg` 1120x640 (three typical job sizes), `cost-questions.jpg` 1120x640 (questions to ask before saying yes). Empty states render "Hero photo slot: real job frame being sourced" / figure placeholders. NO geo-tags on this page.

## Own catches in-round
1. Verifier's first run failed 3 gates (closing CTA paragraph, watch-for-pressure paragraph, what-that-means bullets) — verifier-side string bugs: the check strings used literal curly-quote characters (\u2019 / \u201c / \u201d) but the raw built HTML carries them as entities (&rsquo; / &ldquo; / &rdquo;). The page content was correct (word-diff 0/0 throughout). Fixed the check strings to the entity forms; re-ran to exit 0.
2. Verification race (known pattern): the second verifier run hit FileNotFoundError on dist/cost/index.html — the Call-to-Action-heading removal retrofit rebuilt dist/ mid-check (its commits 8093ecb / dad463a / 98ef505 landed in that window). Rebuilt and re-ran 1 minute later: exit 0. Not a page defect.
3. Alt-text dash flag (from the page-19 builder's catch): my three image alt texts originally used em dashes. They are NOT rendered yet (slots unfilled, so the dist 0-dashes gate passed), but they would trip the gate the moment the image coordinator installs the files. Fixed all three to hyphens BEFORE the coordinator touches them. Also replaced all 11 em dashes in the page's source comments and all 11 in the verifier's comments/check names with hyphens (dist had 0; Astro strips HTML comments in the build output, verified: 0 `<!--` in dist). Source files now 0 em / 0 en dashes.
4. Shared step-numbering fix in effect: the page-19 builder fixed `content: "0" counter(step)` to `counter(step, decimal-leading-zero)` in src/styles/global.css (step 10 rendered "010"). This page's 8 steps render 01-08 correctly (verified in slice 06). That CSS change is NOT mine — it was in the working tree when I built; I did not commit it.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| cost-hero.jpg | 480x360 | jg45cIRuBHM @ t=5 | Three blue air movers and a blue dehumidifier on a tile floor in an office with black floor drying mats | INSTALL as-is |
| cost-questions.jpg | 640x360 | HE9aVU_9D-A @ f010 (t≈90) | A man adjusting a yellow air mover on a hardwood floor with a blue dehumidifier behind him | INSTALL as-is |
| cost-sizes.jpg | 576x280 | 6r1Rs6TcLAQ @ t=30 | Two blue air movers and a blue dehumidifier on a tile floor with plastic sheeting on furniture | INSTALL as-is |

## Images (full-res batch 2) — sizes figure installed, 2026-11-30 <!-- images-fullres-batch2 -->

`cost-sizes.jpg` replaced 576x280 with a 1100x535 full-res frame
(6r1Rs6TcLAQ @ 0:30, 1080p, cloud-browser batch 2). The browser rejected
this video (banner + HOUSTON logo throughout). Measured rows: banner
white-text rows y~620-650 (banner box top ~600), logo white-box x=1244-1274
(y30-110); crop (0,0,1100,535) clears both (85px / 144px margins). Cursor
x~1210 excluded. Crop viewed at 100%: two blue air movers + blue
dehumidifier on tile floor + plastic sheeting, no banner, no logo, no
cursor. Alt unchanged. `width`/`height` on the img tag set from the real
size. Verifier exit 0. Full batch-2 report:
`qa/FINDINGS-fullres-batch2.md`.

## Images (full-res batch 3) — hero installed, 2026-11-30 <!-- images-fullres-batch3 -->

`cost-hero.jpg` replaced 480x360 with a 940x705 full-res frame (jg45cIRuBHM
@ 4s, 1080p, cloud-browser batch 3). The wide frame shows three blue air
movers, but the mouse cursor sits ON the right mover (x~1185) and no 4:3
crop can include all three movers without it. All 7 alternate look.0.jpg
shots were checked (black, quality menu, close-ups, same frame with
controls visible) — the chosen look.1.png frame is the best available.
Installed crop (0,0,940,705) keeps the left + centre movers, black drying
mats and cords, clean of cursor and the Express watermark (bottom-right
corner). ALT CORRECTED: two movers in frame, no dehumidifier visible
("Three blue air movers and a blue dehumidifier" -> "Two blue air movers on
a tile floor in an office with black floor drying mats"). `width`/`height`
on the img tag set from the real size. Crop viewed at 100%. Verifier exit
0. Full batch-3 report: `qa/FINDINGS-fullres-batch3.md`.

## Images (full-res batch 8) — 1 installed, 2026-11-30 <!-- images-fullres-batch8 -->

`cost-questions.jpg` replaced 640x360 with a 1351x760 full-res frame
(HE9aVU_9D-A @ 94s, 1080p max, cloud-browser batch 8). Man adjusting a
yellow air mover on a hardwood floor, blue dehumidifier behind him; sharp,
well-lit; same scene as the installed file, much sharper. No banner or
watermark in the crop. The "ZEUS EXTREME" label on the air mover is
in-scene equipment branding. Alt unchanged. Reuse net: 0 exact md5 vs the
99 PHP images (fresh disk reads), no close aHash flags. `width`/`height` on
the img tag set from the real size. Verifier exit 0. Full batch-8 report:
`qa/FINDINGS-fullres-batch8.md`.
