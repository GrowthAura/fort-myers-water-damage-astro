# FINDINGS — /slab-leak/ (page 12)

Page 12 of the Fort Myers Astro rebuild, built from `paste-slab-leak-2026-11-30.md`.
Local only. No push, no GitHub, no Cloudflare, no DNS change.

## Verdict: READY

`qa/verify-slab-leak.py` exits 0 (all gates PASS). Desktop full-page screenshot
(1440×14038) sliced into 16 true 900px chunks and viewed with my own eyes, all 16
clean. Mobile 390/320 tops + 390 menu viewed, all clean.

## Gates

| Gate | Result |
|---|---|
| Word-diff vs paste | SET inserted 0, SET removed 0, MULTISET removed 0; inserted are repeats of paste words only (eyebrow, breadcrumb, hero badge/note, call buttons) |
| H1 | 1 — "Slab Leak Water Damage in Fort Myers, FL" (581×202 at 1440, 3 lines) |
| H2 | 12 (11 content + FAQ, no closing heading) |
| H3 | 18 (10 FAQ + 8 chrome) |
| Title | 55 chars — "Slab Leak Water Damage in Fort Myers, FL \| Dry the Slab" |
| Meta | 152 chars |
| FAQ visible == schema | 10 == 10, text == schema 10/10, always open (no `<details>` anywhere) |
| JSON-LD | 1 block, 0 parse errors, == paste @graph verbatim |
| Tables | 4 (signs 2×9, pinpoint 2×4, repair options 4×3, materials 2×8) |
| Numbered lists | 2 (meter test 5, drying 6) |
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
  @graph, written to `src/data/slab-leak-schema.json`) — never hand-transcribed,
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
  trust-strip section — nothing invented (same as cast-iron-pipe). The hero
  still carries the Call button + "Answered 24/7." note + "Answered 24/7 / Call
  239-356-3708" badge (chrome words, all from the paste).
- NO "At a glance" table: none in the paste, none invented.
- Intro is TWO lede paragraphs: paragraph 1 is the hero lede, paragraph 2
  ("Slab leak restoration in Fort Myers starts...") is the intro section, with
  the phone tel-linked.
- NO "Call-to-Action" heading — the heading line in the paste is a structure label, not
  visible copy; removed per the owner's 2026-11-30 order. The CTA is ONE paragraph with
  the phone inside
  ("Pipe fixed but the floor still warm, damp or lifting? Call 239-356-3708,
  answered 24/7, and we'll map the moisture, dry the slab and walls, and tell
  you which flooring can stay.") plus the Call button. There is NO separate
  "Call 239-356-3708 · Answered 24/7..." closing line on this page — none
  added.

## FLAG — zero internal body links (owner decision pending)

This paste carries NO `[link → ...]` annotations, so per the standing rule (links
only from annotations, never inferred) this page has ZERO internal body links.
The 8 "See X" / "see ..." mentions are PLAIN TEXT, verified by the verifier
(all 8 present as plain text, none linked):

1. "the first-hour water damage checklist" 2. "see cast iron pipe water damage"
3. "see burst pipe water damage" 4. "see water damaged floors"
5. "water damaged kitchen cabinets" 6. "See emergency water removal."
7. "See structural drying." 8. "water damage insurance in Florida"

This is the SIXTH link-free page (condo-leak 9 + cast-iron-pipe 7 + vacant-home 11
+ burst-pipe 11 + mobile-home 10 + slab-leak 8 = 56 mentions). Same pending owner
decision as the five earlier pages — a live options widget for the links question
still stands with the parent. Do NOT link them without the owner's word.

## Images — slots defined, UNFILLED (image coordinator's job)

- `slab-leak-hero.jpg` 880×660 (hero slot; currently the marked empty-state div,
  `data-chrome="true"`, excluded from the word-diff)
- `slab-leak-signs.jpg` 1120×640 ("Slab Leak Signs..." / meter-test section)
- `slab-leak-drying.jpg` 1120×640 ("How Slab Leak Water Damage Is Dried" section)

No image sourced or installed by this builder. No geo-tags on this page.

## Probe notes

- Own server :8906 (dist/), killed after the run. Probe: `qa/probe-slab-leak.py`
  (left untracked, same as burst-pipe/mobile-home). Screenshots in
  `qa/shots/slab-leak/` (sl-1440-full.png + 16 slices + sl-1440-top.png,
  sl-390-top.png, sl-320-top.png, sl-390-menu.png).
- 390/320 "wide" flags are the 4-col repair-options table (460px) inside its
  `.table-wrap` swipe container — same established pattern as burst-pipe's
  pipe-types table (479px) and mobile-home's decking table (491px). Page
  scrollWidth stays 390/320. Not a defect.
- H1 measured 581×202 at 1440 (3 lines, wide as ordered). At 390 it wraps to 3
  lines, at 320 to 4 lines, no overflow.
- 390/320px floating-pill overlap of body text while scrolling is the known
  fixed-element behaviour, same as every other page.

## Verifier fixes during this build (verifier bugs, NOT page bugs)

1. First run: `SyntaxError` — the meta string contains "plumber's", which broke
   the single-quoted literal copied from the mobile-home verifier. Fixed by
   using double quotes for that check.
2. First run (after the syntax fix): 2 FAILs. (a) The closing-CTA verbatim check
   expected U+2019 for "we'll", but Astro emits `&rsquo;` literally in dist —
   check now matches the entity form (the FAQ text==schema gate, which
   unescapes, already passed). (b) The known-route set had lost '/mobile-home/'
   — the global mobile-home→slab-leak rename had clobbered that entry
   (duplicated '/slab-leak/'). Restored. Verifier now exits 0.

## Files

- `src/pages/slab-leak.astro`
- `src/data/slab-leak-schema.json` (extracted programmatically from the paste)
- `qa/verify-slab-leak.py` (exit 0)
- `qa/probe-slab-leak.py` (untracked, same as burst-pipe/mobile-home)
- `qa/FINDINGS-slab-leak.md` (this file)

## PROGRESS.md

NOT updated: `qa/PROGRESS.md` is currently modified in the working tree by the
image integrator (in-flight, with `src/pages/index.astro`). Per the brief, the
page-12 entry is left for the parent to fold in after the integrator lands.

## Call button after intro - retrofit 2026-11-30 (owner's standing rule)
- Owner's order 2026-11-30 ~02:54 PKT ("har intro kye baad call button lazmi"): a real Call button MUST follow every intro. Retrofit: a `btn-call` button ("Call 239-356-3708", tel:+12393563708, exact hero markup, no hero-note) added inside the INTRO section, immediately after the lede paragraph 2 and before the first content H2. No paste words changed; the button text repeats paste words only, so the word-diff still passes (verifier exit 0, no verifier change needed).
- Verified: rebuild + qa/verify-slab-leak.py exit 0; retrofit probe (qa/probe-cta.py, corrected gate) PASS - intro button 277x56 at 1440 (tap target >=44px), scrollW 1440/390/320; the 390 "wide" flags are the pre-existing repair-options table (460px) inside its `.table-wrap` swipe container, documented in this file already - page scrollWidth stays 390, not a defect. Screenshots viewed (desktop intro crop): button styled like the hero button, correct spacing, no overflow.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| slab-leak-drying.jpg | 640x299 | 0INQhLXmkCs @ f004 (t≈15) | A flood cut wall with exposed studs and insulation and a blue dehumidifier drying a tile floor | INSTALL as-is |
| slab-leak-hero.jpg | 480x360 | NJWss4WGBHA @ f018 (t≈170) | A hole cut in a concrete slab with muddy water at the bottom and a pipe fitting visible | INSTALL as-is |
| slab-leak-signs.jpg | 588x283 | 6r1Rs6TcLAQ @ t=5 | A gloved hand holding an infrared thermometer against a tile floor at the baseboard | INSTALL, extra crop at install: bottom +4% to clear caption-bar strip; re-viewed clean (see INSTALL-VERDICTS.md) |

## Images (full-res batch 2) — signs figure installed (alt corrected), 2026-11-30 <!-- images-fullres-batch2 -->

`slab-leak-signs.jpg` replaced 588x283 with a 1100x529 full-res frame
(6r1Rs6TcLAQ @ 0:05, 1080p, cloud-browser batch 2). The browser reported a
mismatch — confirmed by viewed pixels: the device is a DIGITAL moisture
meter reading "006%", NOT an infrared thermometer. **Alt CORRECTED** from
"A gloved hand holding an infrared thermometer against a tile floor at the
baseboard" to "A gloved hand holding a digital moisture meter against a tile
floor at the baseboard". The browser also rejected the video (banner +
HOUSTON logo). Measured rows: banner white-text rows y~620-640, logo
white-box x=1221-1300; crop (0,0,1100,529) clears both (91px / 121px
margins). Cursor at (30,725) is below the crop. Crop viewed at 100%:
gloved hand + digital meter at the baseboard, no banner, no logo, no
cursor. `width`/`height` on the img tag set from the real size. Verifier
exit 0. Full batch-2 report: `qa/FINDINGS-fullres-batch2.md`.

## Images (full-res batch 4) — hero HELD, 2026-11-30 <!-- images-fullres-batch4 -->

`slab-leak-hero.jpg` NOT changed. The new cloud-browser frame (NJWss4WGBHA @
204s, 2160p 4K) is a muddy close-up — blue-gloved hand + trowel + mud clods,
examined at 100%: NO concrete slab edge, NO identifiable pipe fitting, NO
muddy water (0/3 of the installed alt's claims visible). The installed
480x360 frame DOES show the hole + a pipe fitting + the white slab edge at
left, so it is better for the page. A better hero needs a different video or
a re-capture of the wider hole view at ~3:17. Verifier re-run exit 0.
Full batch-4 report: `qa/FINDINGS-fullres-batch4.md`.

## Images (full-res batch 5) — drying figure installed, hero re-capture HELD, 2026-11-30 <!-- images-fullres-batch5 -->

`slab-leak-drying.jpg` replaced 640x299 with a 1201x561 full-res frame
(0INQhLXmkCs @ 14s, 1080p, cloud-browser batch 5). Flood-cut wall with
exposed studs and CertainTeed insulation, blue dehumidifier on a tile floor.
Phone "866-869-4167" (white-text bottom y=108), "FLOOD DAMAGE PRO" and the
"Available 24/7" blue banner (top y=682) are ALL excluded by the crop
(200,120,1401,681). The left windowsill is cut by this crop (disclosed).
`width`/`height` on the img tag set from the real size. Verifier exit 0.
HERO HELD: the batch-5 re-capture (NJWss4WGBHA @ 199s, 2160p 4K, wider view)
IS sharper, but the worker's head is cut at the top edge and the pipe fitting
is obscured by the plastic sheet the worker is holding over the hole's
centre; display-size side-by-side
(`qa/images/stage-batch5/slab-leak-hero-side-by-side.jpg`, 495x371) proves
it. The installed 480x360 hero (hole + fitting + muddy water + white slab
edge, clean, no people) stays. Needs a different video. Full batch-5 report:
`qa/FINDINGS-fullres-batch5.md`.

## Images (hunt round 1) — 2026-11-30
- slab-leak-hero (480x360 stays) — HELD. New video n9OeKQFLGsk @ 60s (2160p 4K): open muddy trench/hole with two white pipe fittings/caps visible, workers backfilling/shovelling and hose spraying, sharp and well-lit, no banner or phone number in the crop (bottom-right corner viewed at 100%: no watermark; the small mouse cursor at the shot's right edge is outside the 4:3 crop). BUT it is an OUTDOOR garden trench/backfill scene — NO concrete slab anywhere, so it fails the alt's slab claim. Display-size side-by-side (qa/images/stage-hunt1/slab-leak-hero-side-by-side.jpg, 495x371) proves the installed file is the better photo: a close-up of the hole with the fitting + muddy water + white slab edge, exactly the alt. Primary z1gHGeuXrfY was vertical phone video, talking-head + distant blurry time-lapse. Installed file stays; no re-capture needed. A further hunt for a real slab-hole close-up could still beat it one day — this candidate does not.
