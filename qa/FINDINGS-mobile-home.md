# FINDINGS — /mobile-home/ (page 11)

Page 11 of the Fort Myers Astro rebuild, built from `paste-mobile-home-2026-11-30.md`.
Local only. No push, no GitHub, no Cloudflare, no DNS change.

## Verdict: READY

`qa/verify-mobile-home.py` exits 0 (all gates PASS). Desktop full-page screenshot
(1440×14619) sliced into 17 true 900px chunks and viewed with my own eyes, all 17
clean. Mobile 390/320 tops + 390 menu viewed, all clean.

## Gates

| Gate | Result |
|---|---|
| Word-diff vs paste | SET inserted 0, SET removed 0, MULTISET removed 0; inserted are repeats of paste words only (eyebrow, breadcrumb, trust sub-line "Readings logged daily", call buttons) |
| H1 | 1 — "Mobile Home Water Damage in Fort Myers, FL" (accent on "in Fort Myers, FL") |
| H2 | 13 (11 content + FAQ + closing) |
| H3 | 18 (10 FAQ + 8 chrome) |
| Title | 58 chars — "Mobile Home Water Damage in Fort Myers, FL \| Floor & Belly" |
| Meta | 143 chars |
| FAQ visible == schema | 10 == 10, text == schema 10/10, always open (no `<details>` anywhere) |
| JSON-LD | 1 block, 0 parse errors, == paste @graph verbatim |
| Tables | 4 (at-a-glance 2×7, layers 3×6, causes 2×10, decking 4×3) |
| Numbered lists | 2 (do-this-first 6, drying/repair 7) |
| Overflow | 0 at 1440 (scrollW 1440), 0 at 390 (scrollW 390), 0 at 320 (scrollW 320) |
| Contrast | H2 #14532D 8.36:1 paper / 9.11:1 white; H3 #93380E 6.85:1 / 7.47:1; all 11 measured pairs ≥4.5:1 |
| Tap targets | header 186×48, hero 277×56, closing 277×56, float 301×59 (all ≥44px) |
| Mobile menu | opens at 390 (class "open" confirmed + screenshot) |
| Broken / self links | 0; all internal hrefs in known route set |
| No byline | "sheza" and "page tags" occur nowhere in dist (stripped at paste save, never re-added) |
| No em/en dashes | 0 in dist |
| Footer address | "3560 Work Dr, Fort Myers, FL 33916, USA" exactly once (footer, per owner order) |
| Breadcrumb | visible, Home link + current item plain (not a link) |

## Schema — paste is the authority, verbatim

- WebPage HAS "name" but NO "description" — kept exactly as pasted, nothing added.
- Service has NO "description" and NO "mainEntityOfPage" — kept exactly as pasted.
  Service DOES keep "url" (as pasted) and references homepage #org as provider.
- FAQPage isPartOf #webpage, 10 Q&As. BreadcrumbList has "item" on both ListItems.
- areaServed: all 7 cities incl. Fort Myers Beach.
- No address node, no byline, no geo-tags on this page (sitewide rule: exactly 5
  geo-tagged images overall, all on homepage).

## Paste-fidelity notes (verified, not defects)

- "At a glance" rendered as a bold label paragraph, NOT a heading tag (same as
  vacant-home/burst-pipe). Facts table 7 rows incl. Help row with tel-linked
  239-356-3708.
- Trust strip has EXACTLY 2 items — "Answered 24/7" and "Moisture readings logged" —
  the paste's trust line. Nothing invented. (Sub-line "Readings logged daily" is
  chrome text from the trust-strip pattern, same as other pages.)
- Closing CTA keeps the "·" separator exactly as pasted: "Call 239-356-3708 · Answered
  24/7, including holidays and the days after a storm".
- Double period "Ask before you plan the rebuild.." is on the HOME page, not this one.

## Own catch during this build (fixed, verifier proved it)

The first build's verifier run FAILED one gate: visible FAQ text == schema text.
My transcription of the last FAQ answer ("Who handles mobile home water damage in
Fort Myers?") read "Call 239-356-3708. The line is answered 24/7 for mobile and
manufactured homes..." — I had copied the pattern from the earlier pages instead
of the paste. The paste (and schema) read "Call 239-356-3708, answered 24/7, for
mobile and manufactured homes in Fort Myers, North Fort Myers, Pine Island, Lehigh
Acres, Estero and Bonita Springs." Fixed to the paste verbatim, rebuilt, verifier
now exits 0. The word-diff had NOT caught it (every word in my sentence already
occurs in the paste) — the FAQ text==schema gate is what caught it. Lesson, same
as the page-8 lesson: never trust a long transcription unchecked; the schema
comparison is the safety net.

## FLAG — zero internal body links (owner decision pending)

This paste carries NO `[link → ...]` annotations, so per the standing rule (links
only from annotations, never inferred) this page has ZERO internal body links.
The 10 "See X" / "see ..." mentions are PLAIN TEXT, verified by the verifier
(all 10 present as plain text, none linked):

1. "See water heater leak cleanup" 2. "See burst pipe water damage"
3. "See ceiling leak water damage" 4. "See AC leak water damage"
5. "See flood and storm cleanup" 6. "See emergency water removal"
7. "See structural drying" 8. "water damage insurance in Florida"
9. "See water damage in vacant homes" 10. "the first-hour water damage checklist"

This is the FIFTH link-free page (condo-leak 9 + cast-iron-pipe 7 + vacant-home 11 +
burst-pipe 11 + mobile-home 10 = 48 mentions). Same pending owner decision as the
four earlier pages — a live options widget for the links question still stands with
the parent. Do NOT link them without the owner's word.

## Images — slots defined, UNFILLED (image coordinator's job)

- `mobile-home-hero.jpg` 880×660 (hero slot; currently the marked empty-state div,
  `data-chrome="true"`, excluded from the word-diff)
- `mobile-home-layers.jpg` 1120×640 ("Why Water Damage Is Different" section)
- `mobile-home-drying.jpg` 1120×640 ("How a Mobile Home Is Dried and Repaired" section)

No image sourced or installed by this builder. No geo-tags on this page.

## Probe notes

- Own server :8905 (dist/), killed after the run. Probe: `qa/probe-mobile-home.py`
  (left untracked, same as burst-pipe's probe). Screenshots in
  `qa/shots/mobile-home/` (mh-1440-full.png + 17 slices + mh-1440-top.png,
  mh-390-top.png, mh-320-top.png, mh-390-menu.png).
- 390/320 "wide" flags are the 4-col decking table (491px) inside its `.table-wrap`
  swipe container — same established pattern as burst-pipe's pipe-types table
  (479px). Page scrollWidth stays 390/320. Not a defect.
- H1 measured 581×202 at 1440 (3 lines, wide as ordered). At 390 it wraps to 3
  lines, at 320 to 4 lines, no overflow.

## Files

- `src/pages/mobile-home.astro`
- `src/data/mobile-home-schema.json` (extracted programmatically from the paste)
- `qa/verify-mobile-home.py` (exit 0)
- `qa/probe-mobile-home.py` (untracked, same as burst-pipe)
- `qa/FINDINGS-mobile-home.md` (this file)

## PROGRESS.md

NOT updated: `qa/PROGRESS.md` is currently modified in the working tree by the
image integrator (in-flight, with `src/pages/index.astro`). Per the brief, the
page-11 entry is left for the parent to fold in after the integrator lands.

## Call button after intro - retrofit 2026-11-30 (owner's standing rule)
- Owner's order 2026-11-30 ~02:54 PKT ("har intro kye baad call button lazmi"): a real Call button MUST follow every intro. Retrofit: a `btn-call` button ("Call 239-356-3708", tel:+12393563708, exact hero markup, no hero-note) added inside the INTRO section, immediately after the 4 intro bullets (the intro's last element, below the "At a glance" table) and before the first content H2. No paste words changed; the button text repeats paste words only, so the word-diff still passes (verifier exit 0, no verifier change needed).
- Verified: rebuild + qa/verify-mobile-home.py exit 0; retrofit probe (qa/probe-cta.py) PASS - intro button 277x56 at 1440 (tap target >=44px), scrollW 1440/390/320. Screenshots viewed (desktop intro crop): button styled like the hero button, correct spacing below the bullets, no overflow.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| mobile-home-drying.jpg | 640x360 | lu1JR4I_9xg @ f013 (t≈120) | The underbelly of a manufactured home with black vapor barrier, a white drain pipe and a concrete pier block | INSTALL as-is |
| mobile-home-hero.jpg | 480x360 | 67ANuMRcjJo @ f003 (t≈20) | A water stained rotten mobile home floor with a hole and pink insulation, seen through a doorway | INSTALL as-is |
| mobile-home-layers.jpg | 640x360 | GfT_viEHN7M @ f010 (t≈100) | Floor joists and pink insulation with decking removed under a manufactured home floor | INSTALL as-is |

## Images (full-res batch 4) — hero installed, 2026-11-30 <!-- images-fullres-batch4 -->

`mobile-home-hero.jpg` replaced 480x360 with a 1027x770 full-res frame
(67ANuMRcjJo @ 24s, 1080p, cloud-browser batch 4). Rotten water-stained
mobile-home floor with a hole and pink insulation through a doorway; slight
softness in the dark hole area only. The browser claimed a small Drew's
channel watermark bottom-right — none exists in the pixels at 100%.
Display-size side-by-side proves genuinely better than the installed 480x360.
Alt unchanged. `width`/`height` on the img tag set from the real size.
Verifier exit 0. Full batch-4 report: `qa/FINDINGS-fullres-batch4.md`.

## Images (full-res batch 9) — drying installed, 2026-11-30 <!-- images-fullres-batch9 -->

`mobile-home-drying.jpg` replaced 640x360 with a 1351x760 full-res frame
(lu1JR4I_9xg @ 121s, 1080p, cloud-browser batch 9). Underbelly of a
manufactured home: black/silver vapor barrier on the ground, white drain
pipe with elbow middle-right, concrete pier block left, insulation above;
flashlight glare centre and dark edges, but sharp and recognisable. The
rusty steel beam across the top is real underbelly structure, not a
defect. The Drew's Roofing watermark bottom-right in the full frame is NOT
in the crop (corner viewed at 100%). Alt unchanged. `width`/`height` on
the img tag set from the real size. Display-size side-by-side proves it
(`qa/images/stage-batch9/mobile-home-drying-side-by-side.jpg`). Verifier
exit 0. Full batch-9 report: `qa/FINDINGS-fullres-batch9.md`.

## Images (full-res batch 10) — layers installed, 2026-11-30 <!-- images-fullres-batch10 -->

`mobile-home-layers.jpg` replaced 640x360 with a 1476x830 full-res frame
(GfT_viEHN7M @ 100s exact, 1080p60, cloud-browser batch 10). Floor joists
and pink insulation with decking removed under a manufactured home floor;
sharp, well-lit. The burned-in 'Most of the blocking is finished' banner
at ~1:44 was avoided by using 1:40. Slight fisheye/warm tone, as in the
source. The installed file was a different moment (a foot in a shoe and a
plaid shirt intrude on the joists); the new frame is the cleaner view of
the same subject. Bottom-right corner viewed at 100%: no watermark. Alt
unchanged. `width`/`height` on the img tag set from the real size.
Verifier exit 0. Full batch-10 report: `qa/FINDINGS-fullres-batch10.md`.
