# FINDINGS — /condo-leak/ (Page 7) — Fort Myers Astro rebuild

Date: 2026-11-30 ~02:05–02:20 PKT. Local only. No push/deploy.

## Source
`paste-condo-leak-2026-11-30.md` (FINAL paste, read fully).

## SEO
- Title: "Condo Water Damage in Fort Myers, FL | Leak From Above" (54 chars)
- Meta: 150 chars, as given.
- H1: "Condo Water Damage in Fort Myers, FL: Leak From the Unit Above" (1 per page).
- Canonical: https://fortmyerswaterdamagerestoration.us/condo-leak/
- Breadcrumb: Home > Condo Water Damage in Fort Myers, FL: Leak From the Unit Above, rendered visibly; current page plain text, not a link.
- Final CTA: "Water Coming From the Condo Above Right Now? / Alert the neighbor and management, photograph everything and call. Drying your unit can start while the parties sort out who pays. / Call 239-356-3708, answered 24/7, including holidays and the days after a storm." (closing CTA band with Call button; the call line is merged into the closing paragraph, same pattern as ceiling-leak — words identical).

## Content
- 10 content H2s + FAQ H2 + closing H2 = 12 H2s; H3 20 (12 FAQ + 8 chrome).
- Intro: Florida-condo paragraph + 6-bullet facts list (Phone / Who is involved / Florida law / Where it usually starts / Drying / What each owner gets) with NO heading, exactly as in the paste, in its own section before the first H2.
- Tables: 3 — how-water-travels 3-col x 3 rows; who-pays 3-col x 5 rows; paper-trail 3-col x 7 rows. (First-column cells bold via CSS `td:first-child`, same as ceiling-leak.)
- Numbered lists: 2 — do-this-first 8, how-condo-drying 5 (both ol.steps numbered cards, bold-lead pattern as on ceiling-leak).
- Schema: pasted @graph VERBATIM (WebPage, BreadcrumbList, Service, FAQPage). Service node keeps `url` + `description` and has NO `mainEntityOfPage` — exactly as pasted, nothing added. FAQPage keeps `isPartOf` #webpage — exactly as pasted.
- "First H2 (local)" / "Primary intent" / "Secondary intents" are SEO metadata, NOT rendered. "Page copy, part 2: who pays, access, records, drying, HO-6, seasonal units" is a paste-structure marker, NOT rendered. Verifier asserts all three absent from the page.
- The paste's hero line "Call 239-356-3708 answered 24/7." is rendered as the hero Call button + "Answered 24/7." note (same pattern as ceiling-leak's bare button-label line).

## Links — ZERO body links, by rule (FLAGGED, not fixed)
- This paste carries NO `[link → ...]` annotations. The 9 mentions are PLAIN TEXT and were left plain, per the standing rule (links only from annotations, never inferred from pasted text):
  1. "See AC leak water damage." (would be /ac-leak/)
  2. "See burst pipe cleanup." (would be /burst-pipe/)
  3. "See sewage backup cleanup." (would be /sewage-cleanup/)
  4. "See emergency water removal." (would be /water-removal/)
  5. "See structural drying." (would be /drying/)
  6. "Read how insurance handles water damage in Florida." (would be /insurance/)
  7. "See water damage in vacant homes." (would be /vacant-home/)
  8. "the first-hour water damage checklist" (would be /first-hour-checklist/)
  9. "the ceiling leak page" (would be /ceiling-leak/)
- Verifier gate: the only internal href inside `<main>` is `/` (breadcrumb Home); all 9 mentions present as plain text, none linked. Owner's call whether any of these should become links — NOT added by the builder.
- Note the contrast with ceiling-leak, whose 6 links existed because its paste carried annotations. The condo paste's mentions look link-shaped but the paste file itself states they are plain text.

## Rules honoured
- FAQs ALWAYS OPEN: 12 visible == 12 schema, visible text == schema text 12/12; no `<details>`; no links inside FAQ answers.
- NO trust strip on this page: the paste carries NO trust line, so no trust strip was invented. The hero already carries the Call button + "Answered 24/7." note. If the owner wants a trust strip here, its wording must come from him.
- GEO-TAG: NONE on this page (sitewide rule: only 5 total, all on homepage; 4/5 used by the homepage integration).
- No byline words anywhere. No address in schema (address lives on homepage #org only). Footer address exactly once.
- 0 em/en dashes in the paste and 0 in the page.

## Images
- Slots defined, UNFILLED (separate image coordinator fills sitewide afterward, per the brief): `condo-leak-hero.jpg` (hero card, 880x660), `condo-leak-units.jpg` (How Water Travels section, 1120x640), `condo-leak-drying.jpg` (How Condo Water Damage Is Dried section, 1120x640).
- Hero renders the marked empty state ("Hero photo slot: real job frame being sourced", data-chrome, excluded from word-diff); section figures render only when the file exists.
- No image was sourced or installed by this build.

## Verification
- `qa/verify-condo-leak.py` exit 0, ALL PASS first run: word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste words only: eyebrow, breadcrumb, badge, buttons); H1=1, H2=12, H3=20; FAQ 12 visible == 12 schema, text == schema 12/12; schema == paste @graph verbatim; tables 3; numbered lists 2; contrast all pairs >= 4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 paper / 7.47:1 white).
- Playwright probe (own preview server :8902, killed after): scrollW == viewport at 1440/390/320, wide [] at 1440/390. At 320 the 3 tables measure 369/375px wide but sit inside `.table-wrap` (overflow-x:auto) — page scrollW stays 320, tables swipe inside their wrapper, same pattern as ceiling-leak, not a defect.
- Real tap targets >= 44px: header Call 186x48, hero Call 277x56, closing Call 219x56, float-call 301x59. (The probe's first "small" list was links inside `display:none` dropdowns/mobile menu — verified hidden, not defects; inline text links such as breadcrumb Home are exempt-size text links, same chrome as every other page.)
- Mobile menu opens at 390 (verified True + screenshot).
- Screenshots viewed with my own eyes (desktop full in 6 slices, 390 top, 320 top, 390 menu): hero (long H1 wraps cleanly to 5 lines, accent on "in Fort Myers, FL"), facts list, steps 01-08, all 3 tables, drying steps, HO-6, seasonal, FAQ 12 all open, closing CTA, footer 4 cols (address once). **Defects: NONE.** (390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour, same as ac-leak/ceiling-leak.)

## Files
- `src/pages/condo-leak.astro`, `src/data/condo-leak-schema.json`, `qa/verify-condo-leak.py`, `qa/FINDINGS-condo-leak.md`
- Evidence: `qa/shots/condo-leak/` (desktop-full.png + 6 slices, desktop-top.png, mobile-390-top.png, mobile-320-top.png, mobile-390-menu.png)

## Call button after intro - retrofit 2026-11-30 (owner's standing rule)
- Owner's order 2026-11-30 ~02:54 PKT ("har intro kye baad call button lazmi"): a real Call button MUST follow every intro. Retrofit: a `btn-call` button ("Call 239-356-3708", tel:+12393563708, exact hero markup, no hero-note) added inside the INTRO section, immediately after the 6-bullet facts list (the intro's last element) and before the first content H2. No paste words changed; the button text repeats paste words only, so the word-diff still passes (verifier exit 0, no verifier change needed).
- Verified: rebuild + qa/verify-condo-leak.py exit 0; retrofit probe (qa/probe-cta.py) PASS - intro button 277x56 at 1440 (tap target >=44px), scrollW 1440/390/320. Screenshots viewed (desktop intro crop): button styled like the hero button, correct spacing below the bullets, no overflow.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| condo-leak-drying.jpg | 640x331 | uSr-cdld2Sc @ f013 (t≈120) | A blue dehumidifier in a bathroom with a toilet and bathtub behind it | INSTALL as-is |
| condo-leak-hero.jpg | 480x360 | A5ADFInxg4s @ t=12 | A wet ceiling bulge with a water droplet forming and running down | INSTALL as-is |
| condo-leak-units.jpg | 640x360 | kMcbTJaVPuU @ t=210 | An opened wall cavity with a black cast iron drain pipe and wet stained studs | INSTALL as-is |

## Images (full-res batch 3) — hero HELD, 2026-11-30 <!-- images-fullres-batch3 -->

`condo-leak-hero.jpg` HELD at 480x360. The new cloud-browser frame
(A5ADFInxg4s @ 17s, 2160p 4K) is NOT genuinely better than the installed
frame at display size (495x371): same washed-out gray low-contrast scene,
looser framing, the installed frame is tighter. Proven by a display-size
side-by-side (`qa/images/stage-batch3/condo-side-by-side.jpg`, left=new,
right=installed). 4K of a soft source adds no detail; the DIY ELIE
watermark (bottom-right) was excludable by crop, but sharpness is the
blocker, not the watermark. A better hero needs a different video. Full
batch-3 report: `qa/FINDINGS-fullres-batch3.md`.

## Images (full-res batch 6) — drying figure installed (watermark removed), 2026-11-30 <!-- images-fullres-batch6 -->

`condo-leak-drying.jpg` replaced 640x331 with a 1372x710 full-res frame
(uSr-cdld2Sc @ 127s, 1080p, cloud-browser batch 6). Blue Dri-Eaz Evolution
LGR dehumidifier in a bathroom, toilet at left, bathtub behind; exact
match, sharp. The channel watermark box (white rectangle, purple
circle-slash icon, black top edge; x~1326-1476, y~715-830, located by
viewing the bottom-right corner at 100% + PIL near-white scan) is excluded
by the crop (0,0,1372,710): 0 near-white pixels in the staged crop's
bottom-right 200x120, and the corner viewed at 100% shows only the door
handle + wallpaper. The INSTALLED 640x331 file itself carried a watermark
sliver at its bottom-right corner — the new crop removes it. Trade-off: the
crop cuts the dehumidifier's base at the bottom edge; the unit, toilet and
tub stay fully legible. Display-size side-by-side proves the gain
(`qa/images/stage-batch6/condo-leak-drying-side-by-side.jpg`, 1132x586).
'Evolution LGR' branding on the unit is in-scene equipment branding.
`width`/`height` on the img tag set from the real size. Verifier exit 0.
Full batch-6 report: `qa/FINDINGS-fullres-batch6.md`.

## Images (full-res batch 7) — 1 installed, 2026-11-30 <!-- images-fullres-batch7 -->

`condo-leak-units.jpg` replaced 640x360 with a 1475x830 full-res frame
(kMcbTJaVPuU @ 209s, 1080p, cloud-browser batch 7). Opened wall cavity with
a black cast-iron drain pipe and metal clamp, wet stained studs; excellent,
sharp, well-lit. No banner or watermark in the crop. Alt unchanged. Reuse
net: 0 exact md5 vs the 99 PHP images (fresh disk reads), nearest aHash
dist 20. `width`/`height` on the img tag set from the real size. Verifier
exit 0. Full batch-7 report: `qa/FINDINGS-fullres-batch7.md`.

## Images (hunt round 1) — 2026-11-30
- condo-leak-hero (480x360 stays) — HELD. New video y3_ijbovMwo @ 0:00 (720p MAX) DOES show a wet ceiling bulge with 3 droplets forming/falling — but the entire video is an ANIMATION/CARTOON (flat beige room, blue stain blob, cartoon droplets, hard black outlines), not a real photograph. An animated frame must NOT be installed as a real-photo hero. Alternate ymIVPknM_A0 (2160p) was studio talking-head, no ceiling bulge. Installed file stays — it IS a real photo of a wet ceiling bulge with a droplet trail running down (viewed at 100%), soft/low-contrast but real. This slot is now an ILLUSTRATION candidate (3D illustration, honestly labelled).
