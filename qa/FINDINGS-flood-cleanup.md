# FINDINGS — /flood-cleanup/ (page 13)

Page 13 of the Fort Myers Astro rebuild, built from `paste-flood-cleanup-2026-11-30.md`.
Local only. No push, no GitHub, no Cloudflare, no DNS change.

## Verdict: READY

`qa/verify-flood-cleanup.py` exits 0 (all gates PASS, first run). Desktop full-page
screenshot (1440×12997) sliced into 15 true 900px chunks and viewed with my own
eyes, all 15 clean. Mobile 390/320 tops + 390 menu viewed, all clean.

## Gates

| Gate | Result |
|---|---|
| Word-diff vs paste | SET inserted 0, SET removed 0, MULTISET removed 0; inserted are repeats of paste words only (eyebrow, breadcrumb, hero badge/note, call buttons) |
| H1 | 1 — "Flood Cleanup in Fort Myers, FL" (581×134 at 1440, 2 lines) |
| H2 | 10 (9 content + FAQ, no closing heading) |
| H3 | 18 (10 FAQ + 8 chrome) |
| Title | 58 chars — "Flood Cleanup in Fort Myers, FL \| 24/7 Flood Water Removal" |
| Meta | 151 chars |
| FAQ visible == schema | 10 == 10, text == schema 10/10, always open (no `<details>` anywhere) |
| JSON-LD | 1 block, 0 parse errors, == paste @graph verbatim |
| Tables | 2 (saved-vs-pile 2×10, three ways 3×3) |
| Numbered lists | 2 (safe re-entry 7, cleaning/drying 8) |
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

- Extracted PROGRAMMATICALLY from the paste file (json.loads of the pasted
  @graph, written to `src/data/flood-cleanup-schema.json`) — never hand-transcribed,
  per the page-11 lesson.
- WebPage HAS "name" but NO "description" — kept exactly as pasted, nothing added.
- Service has NO "description" and NO "mainEntityOfPage" — kept exactly as pasted.
  Service DOES keep "url" (as pasted) and references homepage #org as provider.
- FAQPage isPartOf #webpage, 10 Q&As. BreadcrumbList has "item" on both ListItems.
- areaServed: all 7 cities incl. Fort Myers Beach.
- No address node, no byline, no geo-tags on this page (sitewide rule: exactly 5
  geo-tagged images overall, all on homepage).

## Paste-fidelity notes (verified, not defects)

- NO trust strip: this paste carries NO trust line at all, so the page has no
  trust-strip section — nothing invented (same as slab-leak/cast-iron-pipe). The
  hero still carries the Call button + "Answered 24/7." note + "Answered 24/7 /
  Call 239-356-3708" badge (chrome words, all from the paste).
- NO "At a glance" table: none in the paste, none invented.
- Intro is TWO lede paragraphs: paragraph 1 is the hero lede, paragraph 2
  ("Flood damage restoration in Fort Myers starts...") is the intro section, with
  the phone tel-linked.
- NO "Call-to-Action" heading — the heading line in the paste is a structure label, not
  visible copy; removed per the owner's 2026-11-30 order. The CTA is ONE paragraph with
  the phone inside
  ("Water in the house from outside? Call 239-356-3708, answered 24/7. We'll
  walk you through safe re-entry, remove the water and silt, sort what stays and
  what goes, and dry the structure to readings.") plus the Call button. There is
  NO separate "Call 239-356-3708 · Answered 24/7..." closing line on this page —
  none added.

## FLAG — zero internal body links (owner decision pending)

This paste carries NO `[link → ...]` annotations, so per the standing rule (links
only from annotations, never inferred) this page has ZERO internal body links.
The 9 "See X" / "see ..." mentions are PLAIN TEXT, verified by the verifier
(all 9 present as plain text, none linked):

1. "the first-hour water damage checklist" 2. "see water damaged floors"
3. "water damaged kitchen cabinets" 4. "see sewage cleanup"
5. "See mobile home water damage" 6. "See vacant home water damage"
7. "See emergency water removal." 8. "See structural drying."
9. "water damage insurance in Florida"

This is the SEVENTH link-free page (condo-leak 9 + cast-iron-pipe 7 + vacant-home
11 + burst-pipe 11 + mobile-home 10 + slab-leak 8 + flood-cleanup 9 = 65
mentions). Same pending owner decision as the six earlier pages — a live options
widget for the links question still stands with the parent. Do NOT link them
without the owner's word.

## Images — slots defined, UNFILLED (image coordinator's job)

- `flood-cleanup-hero.jpg` 880×660 (hero slot; currently the marked empty-state
  div, `data-chrome="true"`, excluded from the word-diff)
- `flood-cleanup-reentry.jpg` 1120×640 ("Flooded Home Cleanup in Fort Myers:
  Safe Re-Entry First" section)
- `flood-cleanup-drying.jpg` 1120×640 ("How a Flooded House Gets Cleaned and
  Dried" section)

No image sourced or installed by this builder. No geo-tags on this page.

## Probe notes

- Own server :8907 (dist/), killed after the run. Probe: `qa/probe-flood-cleanup.py`
  (left untracked, same as slab-leak/mobile-home). Screenshots in
  `qa/shots/flood-cleanup/` (fc-1440-full.png + 15 slices + fc-1440-top.png,
  fc-390-top.png, fc-320-top.png, fc-390-menu.png).
- 390/320 "wide" flags are the 3-col three-ways table (406px) inside its
  `.table-wrap` swipe container — same established pattern as slab-leak's
  repair-options table (460px), burst-pipe's pipe-types table (479px) and
  mobile-home's decking table (491px). Page scrollWidth stays 390/320. Not a
  defect.
- H1 measured 581×134 at 1440 (2 lines, wide as ordered). At 390 it wraps to 3
  lines, at 320 to 4 lines, no overflow.
- 390/320px floating-pill overlap of body text while scrolling is the known
  fixed-element behaviour, same as every other page.

## Files

- `src/pages/flood-cleanup.astro`
- `src/data/flood-cleanup-schema.json` (extracted programmatically from the paste)
- `qa/verify-flood-cleanup.py` (exit 0)
- `qa/probe-flood-cleanup.py` (untracked, same as slab-leak/mobile-home)
- `qa/FINDINGS-flood-cleanup.md` (this file)

## PROGRESS.md

NOT updated: `qa/PROGRESS.md` is currently modified in the working tree by the
image integrator (in-flight, with `src/pages/index.astro`). Per the brief, the
page-13 entry is left for the parent to fold in after the integrator lands.

## Call button after intro - retrofit 2026-11-30 (owner's standing rule)
- Owner's order 2026-11-30 ~02:54 PKT ("har intro kye baad call button lazmi"): a real Call button MUST follow every intro. Retrofit: a `btn-call` button ("Call 239-356-3708", tel:+12393563708, exact hero markup, no hero-note) added inside the INTRO section, immediately after the lede paragraph 2 and before the first content H2. No paste words changed; the button text repeats paste words only, so the word-diff still passes (verifier exit 0, no verifier change needed).
- Verified: rebuild + qa/verify-flood-cleanup.py exit 0; retrofit probe (qa/probe-cta.py, corrected gate) PASS - intro button 277x56 at 1440 (tap target >=44px), scrollW 1440/390/320; the 390 "wide" flags are the pre-existing three-ways table (406px) inside its `.table-wrap` swipe container, documented in this file already - page scrollWidth stays 390, not a defect. Screenshots viewed (desktop intro crop): button styled like the hero button, correct spacing, no overflow.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| flood-cleanup-drying.jpg | 480x260 | 5Vl67YD38fQ @ t=80 | Two workers in a flood cut room with a hose, a wet vacuum and a dehumidifier | INSTALL as-is |
| flood-cleanup-hero.jpg | 345x259 | DZI6TnF-fK4 @ f004 (t≈30) | A blue submersible pump being lowered into a hole in a wood floor | INSTALL as-is |
| flood-cleanup-reentry.jpg | 360x202 | U6lEVpn-SzQ @ f002 (t≈10) | A man in a blue protective suit and a full face respirator entering a home | INSTALL, extra crop at install: 16:9 box crop y=140-342 of the vertical frame; respirator + eyes preserved, top of head slightly clipped, disclosed (see INSTALL-VERDICTS.md) |

## Images (full-res pilot) — 2026-11-30, local only <!-- images-fullres-pilot -->

Full-resolution photo replaces the round-2 fallback. Source: cloud-browser screenshot of YouTube video DZI6TnF-fK4 at 0:31 (1080p), player frame cropped to 4:3 (229,68,1138,750). Old 345x259 → new 909x682 (2.63x linear). Note: the 0:30 frame carries a burned-in title ("REMOVE WATER FROM CRAWL SPACE") — the capture was taken at 0:31 to avoid it; the installed crop has no burned-in text. QA by viewed pixels at 100%: sharp, scene matches the alt (blue submersible pump into a hole in a wood floor), no captions, no overlays, no progress bar in the crop (bar top row measured y=759, crop ends y=750). Reuse net: 0 exact md5 vs the 99 PHP images (fresh disk reads), nearest aHash dist 21. EXIF: ImageDescription only, no GPS, no XMP. Alt unchanged; img tag width/height set from the real file size. Verifier exit 0; overflow 0 at 1440/390/320; image loads (naturalWidth 909). Install script: `qa/images/install-fullres-pilot.py`. Full pilot report: `qa/FINDINGS-fullres-pilot.md`.

## Images (full-res batch 1) — re-entry figure installed, 2026-11-30 <!-- images-fullres-batch1 -->

`flood-cleanup-reentry.jpg` replaced 360x202 with a 495x278 full-res frame
(U6lEVpn-SzQ @ 0:10, 1080p, cloud-browser batch 1). 16:9 crop (436,250,931,528)
of the vertical player frame; respirator + eyes preserved, head top clipped
(as in round 2); the window glare top-right is the real scene. Alt unchanged.
`width`/`height` on the img tag set from the real size. The figure slot
displays at 1132px wide on desktop, so the file is still upscaled ~2.29x in
display — a wider re-entry frame would need a different video. Verifier exit 0.
Full batch-1 report: `qa/FINDINGS-fullres-batch1.md`.

## Images (illustration round 2) — 2026-11-30 ~11:10 PKT

`flood-cleanup-drying.jpg` ILLUSTRATION INSTALLED: 480x260 (480p round-2
frame) → 1200x650 flat-3D illustration, honestly labelled (NOT a photo). Two
workers in a flood cut room with a hose, a wet vacuum and a dehumidifier. Two
hunt rounds found no good real frame (primary TNxT6CxEpfI carries a legible
third-party phone "(425) 279-7097" + HelpMeNow.com banners in every frame;
alternate f1M2QKvYh7Y flood-cut kitchen at 1:32 is EMPTY). Alt unchanged
(the left worker's hose is spraying water — reads as rinsing the studs; the
alt claims only "with a hose"). EXIF ImageDescription only, no GPS/XMP, no
AI metadata (fresh PIL save). Probe FAILURES: none (overflow 0 at 1440/390/
320; figure loads at 1200x650; desktop + mobile screenshots viewed, all
subjects whole). Full report: `qa/FINDINGS-illustration-round2.md`.
