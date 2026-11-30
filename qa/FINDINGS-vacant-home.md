# FINDINGS — /vacant-home/ (Page 9) — Fort Myers Astro rebuild

Date: 2026-11-30 ~02:15–02:30 PKT. Local only. No push/deploy.

## Source
`paste-vacant-home-2026-11-30.md` (FINAL paste, read fully). Byline line + "Page tags" header were stripped from the saved file per the standing rule; verified: neither string occurs anywhere in the saved file, the built page, or the schema (verifier gates).

## SEO
- Title: "Vacant Home Water Damage in Fort Myers, FL | Seasonal Homes" (59 chars)
- Meta: 141 chars, as given.
- H1: "Vacant Home Water Damage in Fort Myers, FL" (1 per page).
- Canonical: https://fortmyerswaterdamagerestoration.us/vacant-home/
- Breadcrumb: Home > Vacant Home Water Damage in Fort Myers, FL, rendered visibly; current page plain text, not a link.
- Final CTA: "Came Back to Water Damage in Your Home? / Shut off the water, photograph everything and call. The sooner drying starts, the more of your home can be saved. / Call 239-356-3708 · Answered 24/7, including holidays and the days after a storm." (closing CTA band with Call button; the call line keeps the "·" separator exactly as pasted, merged into the closing paragraph, same pattern as ceiling-leak/condo-leak — words identical).

## Content
- 11 content H2s + FAQ H2 + closing H2 = 13 H2s; H3 17 (9 FAQ + 8 chrome).
- Intro: "If you come back to water damage..." paragraph + "At a glance" facts table (2-col x 5 rows: Phone / Empty season / What usually fails / What changes after weeks of water / What helps a claim). "At a glance" is rendered as a bold label paragraph, NOT a heading tag, so the H2 count stays 13 as in the paste. Phone value is a tel: link, same as the condo-leak facts list.
- Trust strip: exactly 2 items, as pasted — "Answered 24/7" (sub-line "Call 239-356-3708") and "Moisture readings logged" (sub-line "Daily readings decide when it is done", verbatim from the drying intro). Nothing invented.
- Tables: 3 — at-a-glance 2-col x 5 rows; room-by-room 2-col x 9 rows; smart devices 3-col x 4 rows. (First-column cells bold via CSS `td:first-child`, same as ceiling-leak/condo-leak.)
- Numbered lists: 3 — do-this-first 6, musty-smell 5, drying 5 (all ol.steps numbered cards, bold-lead pattern as on ceiling-leak). Counted from the paste, not the brief.
- Schema: pasted @graph VERBATIM (WebPage, BreadcrumbList, Service, FAQPage). WebPage node has NO `name` and NO `description` — exactly as pasted, nothing added. Service node has NO `description` — exactly as pasted, nothing added. Service keeps `url`, has NO `mainEntityOfPage` — as pasted. FAQPage keeps `isPartOf` #webpage — as pasted. No address node, no byline, no geo-tags.

## Links — ZERO body links, by rule (FLAGGED, not fixed)
- This paste carries NO `[link → ...]` annotations. The 11 mentions are PLAIN TEXT and were left plain, per the standing rule (links only from annotations, never inferred from pasted text):
  1. "See AC leak water damage." (would be /ac-leak/)
  2. "See water heater leak cleanup." (would be /water-heater-leak/)
  3. "See burst pipe water damage." (would be /burst-pipe/)
  4. "See appliance leak water damage." (would be /appliance-leak/)
  5. "See ceiling leak water damage." (would be /ceiling-leak/)
  6. "See condo water damage." (would be /condo-leak/)
  7. "See emergency water removal." (would be /water-removal/)
  8. "See structural drying." (would be /drying/)
  9. "More on how claims work: water damage insurance in Florida." (would be /insurance/)
  10. "If water came in from outside, see flood and storm cleanup." (would be /flood-cleanup/)
  11. "the first-hour water damage checklist" (would be /first-hour-checklist/)
- Verifier gate: the only internal href inside `<main>` is `/` (breadcrumb Home); all 11 mentions present as plain text, none linked. Owner's call whether any of these should become links — NOT added by the builder. Same pending decision as condo-leak / cast-iron-pipe.

## Rules honoured
- FAQs ALWAYS OPEN: 9 visible == 9 schema, visible text == schema text 9/9; no `<details>`; no links inside FAQ answers.
- GEO-TAG: NONE on this page (sitewide rule: only 5 total, all on homepage).
- No byline words anywhere ("sheza" / "page tags" gates pass). No address in schema (address lives on homepage #org only). Footer address exactly once.
- 0 em/en dashes in the paste and 0 in the page.

## Images
- Slots defined, UNFILLED (separate image coordinator fills sitewide afterward, per the brief): `vacant-home-hero.jpg` (hero card, 880x660), `vacant-home-rooms.jpg` (Room-by-Room Return Check section, 1120x640), `vacant-home-drying.jpg` (How a Vacant Home Gets Dried section, 1120x640).
- Hero renders the marked empty state ("Hero photo slot: real job frame being sourced", data-chrome, excluded from word-diff); section figures render only when the file exists.
- No image was sourced or installed by this build.

## Verification
- `qa/verify-vacant-home.py` exit 0, ALL PASS first run: page words 2230 vs paste 2195; word-diff SET 0/0, MULTISET removed 0 (inserted = repeats of paste words only: eyebrow, breadcrumb, badge, buttons, trust-strip sub-lines); H1=1, H2=13, H3=17; FAQ 9 visible == 9 schema, text == schema 9/9; schema == paste @graph verbatim (incl. WebPage without name/description, Service without description); tables 3; numbered lists 3; contrast all pairs >= 4.5:1 (H2 8.36:1 paper / 9.11:1 white; H3 6.85:1 paper / 7.47:1 white).
- Playwright probe (own server :8903 serving dist/, killed after): scrollW == viewport at 1440/390/320, wide [] at 1440; at 320/390 the smart-devices table measures 387px but sits inside `.table-wrap` (overflow-x:auto) — page scrollW stays 320/390, table swipes inside its wrapper, same pattern as ceiling-leak/condo-leak, not a defect. H1 581px at 1440. Real tap targets >= 44px (header/hero/closing/float Call buttons); the probe's "small" list is only inline text links (header nav, footer links) — exempt-size text links, same chrome as every other page. Mobile menu opens at 390 (verified True + screenshot).
- Screenshots viewed with my own eyes (desktop full in 11 slices, 390 top, 320 top, 390 menu): hero (H1 wraps cleanly to 3 lines, accent on "in Fort Myers, FL"), trust strip 2 items, at-a-glance table, steps 01-06, what-fails bullets, room-by-room table, musty steps 01-05, long-running bullets, drying steps 01-05, insurance bullets, home-watch bullets, smart-devices table, protect-next-time bullets, storm bullets, FAQ 9 all open, closing CTA (middle-dot call line intact), footer 4 cols (address once). **Defects: NONE.** (390/320px floating-pill overlap of body text while scrolling is the known fixed-element behaviour, same as ac-leak/ceiling-leak/condo-leak.)

## Files
- `src/pages/vacant-home.astro`, `src/data/vacant-home-schema.json`, `qa/verify-vacant-home.py`, `qa/FINDINGS-vacant-home.md`
- Evidence: `qa/shots/vacant-home/` (vh-1440-full.png + 11 slices, vh-1440-top.png, vh-390-top.png, vh-320-top.png, vh-390-menu.png)
- NOTE: `qa/PROGRESS.md` was updated in the working tree but NOT committed with this page — it carries the image integrator's in-flight edits, same as the page-8 precedent. The page-9 entry must be folded into the commit after the integrator lands.

## Call button after intro - retrofit 2026-11-30 (owner's standing rule)
- Owner's order 2026-11-30 ~02:54 PKT ("har intro kye baad call button lazmi"): a real Call button MUST follow every intro. Retrofit: a `btn-call` button ("Call 239-356-3708", tel:+12393563708, exact hero markup, no hero-note) added inside the INTRO section, immediately after the "At a glance" facts table (the intro's last element) and before the first content H2. No paste words changed; the button text repeats paste words only, so the word-diff still passes (verifier exit 0, no verifier change needed).
- Verified: rebuild + qa/verify-vacant-home.py exit 0; retrofit probe (qa/probe-cta.py) PASS - intro button 277x56 at 1440 (tap target >=44px), overflow 0 at 1440/390/320. Screenshots viewed (desktop intro crop): button styled like the hero button, correct spacing below the table, no overflow.

## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->

Real YouTube job-video frames, viewed full-size by the integrator before install. Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: `qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. All files FALLBACK resolution (YouTube web client blocked full-res downloads; see `qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). No geo-tags on this page (sitewide budget is 5, homepage only). Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.

| file | installed px | source (YouTube) | alt (installed) | verdict |
| --- | --- | --- | --- | --- |
| vacant-home-drying.jpg | 480x260 | 5Vl67YD38fQ @ t=100 | A flood cut room with exposed studs, a worker crouching and a wet vacuum and dehumidifier | INSTALL as-is |
| vacant-home-hero.jpg | 421x300 | DZI6TnF-fK4 @ f005 (t≈40) | A man standing in a muddy living room with a futon, a dresser and debris on the floor after a flood | INSTALL, extra crop at install: bottom +5% to clear caption-letter tops; re-viewed clean (see INSTALL-VERDICTS.md) |

**Slot 24 EMPTY — `vacant-home-rooms.jpg` ("Room-by-Room Return Check") was NOT installed.** No usable frame found after exhaustive hunting: the hunter tried 4 videos, the integrator tried 4 more (8 total, 2 searches) — see the full hunt log in `qa/images/INSTALL-VERDICTS.md`. The section renders with its table only; the figure is gated by existsSync, so no broken image placeholder appears. It needs a new video (a real room-by-room inspection walkthrough of a vacant/seasonal home); a re-download cannot fix it because no frame exists yet.

## Images (full-res pilot) — ILLUSTRATION installed 2026-11-30, slot 24 FILLED, local only <!-- images-fullres-pilot -->

Slot 24 (`vacant-home-rooms.jpg`, "Room-by-Room Return Check") is FILLED — it was EMPTY since round 2 (no usable real frame after 8 videos + 2 searches). Per the owner's order (2026-11-30 ~05:37 PKT) it now holds an ILLUSTRATION, not a photo: a flat-3D isometric cutaway of an empty home — an inspector with a flashlight in the bare living room, open doorways to the kitchen and bathroom, bare floors, no furniture. Generated 1920x1280, cropped to the slot ratio and resized to exactly 1120x640. Viewed at 100%: clean, no text anywhere. The figure is existsSync-gated, so it simply appears now; no .astro edit was needed (the tag already carried width 1120 height 640, alt unchanged). Metadata: the generated source carried no EXIF at all; the installed file has ImageDescription "fortmyerswaterdamagerestoration.us" only, no GPS, no XMP (asserted). Verifier exit 0; overflow 0 at 1440/390/320; image loads (naturalWidth 1120). Install script: `qa/images/install-illustrations.py`. Full pilot report: `qa/FINDINGS-fullres-pilot.md`.

## Images (full-res batch 1) — hero installed (banner cropped out), 2026-11-30 <!-- images-fullres-batch1 -->

`vacant-home-hero.jpg` replaced 421x300 with an 856x642 full-res frame
(DZI6TnF-fK4 @ 0:44, 1080p, cloud-browser batch 1). The burned-in banner
"REMOVE WET OR DAMP BELONGINGS" (text top row y=724) is present at 0:41, 0:44
and 0:46 — no banner-free frame in this scene — so the crop (499,68,1355,710)
sits above the banner and keeps the man + futon + debris; the dresser is out
of frame, so the alt drops it: "A man standing in a muddy living room with a
futon and debris on the floor after a flood". Disclosed: the man's feet are
slightly clipped at the bottom edge. `width`/`height` on the img tag set from
the real size. Crop viewed at 100%: no banner pixels. Verifier exit 0. Full
batch-1 report: `qa/FINDINGS-fullres-batch1.md`.

## Images (illustration round 2) — 2026-11-30 ~11:10 PKT

`vacant-home-drying.jpg` ILLUSTRATION INSTALLED: 480x260 (480p round-2
frame) → 1200x650 flat-3D illustration, honestly labelled (NOT a photo). A
flood cut room with exposed studs, a worker crouching and a wet vacuum and a
dehumidifier. Two hunt rounds found no good real frame (primary jTmQ3hdhGG0's
closest frame at 0:24-0:29 has exposed studs + dehumidifier + air movers but
NO crouching worker and NO wet vacuum, plus burned-in "Step 2: Dry it out"
text and an EnduraFlood logo watermark). Alt unchanged. Ledger note: this
row's alt in the ledger drops the word "a" before "dehumidifier" (a
pre-existing round-2 ledger transcription); the page alt reads "...and a wet
vacuum and a dehumidifier" and that is what the illustration shows. EXIF
ImageDescription only, no GPS/XMP, no AI metadata (fresh PIL save). Probe
FAILURES: none (overflow 0 at 1440/390/320; figure loads at 1200x650;
desktop + mobile screenshots viewed, all subjects whole). Full report:
`qa/FINDINGS-illustration-round2.md`.
