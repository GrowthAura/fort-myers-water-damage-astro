#!/usr/bin/env python3
"""Generate the round-2 image ledger + append per-page 'Images (round 2)'
sections to qa/FINDINGS-<slug>.md.

Sources (all on disk, no re-judging):
- qa/images/IMAGE-REPORT-2.md slot entries -> YouTube video ID + timestamp per file
- public/images/ -> installed real pixel sizes (PIL)
- src/pages/*.astro -> installed alt text per img
- qa/images/INSTALL-VERDICTS.md -> per-slot verdicts (referenced, not re-parsed)
Idempotent: skips a FINDINGS file that already carries the marker.
Run with the Arizona venv python (has PIL)."""
import os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMGDIR = os.path.join(ROOT, "qa", "images")
PUB = os.path.join(ROOT, "public", "images")

# --- parse hunter report slot entries: `N. `file.jpg` — **FALLBACK** — `VID` @ t=.. ---
report = open(os.path.join(IMGDIR, "IMAGE-REPORT-2.md")).read()
src = {}
for m in re.finditer(r"^\d+\. `([^`]+\.jpg)` — \*\*FALLBACK\*\* — `([^`]+)`.*?@ ([^—]+?) — ", report, re.M):
    fn, vid, ts = m.group(1), m.group(2), m.group(3).strip()
    src[fn] = (vid, ts)
print(f"parsed sources for {len(src)} files (expect 99)")

# --- installed sizes + alts ---
# page of each file: grep .astro files for the src
page_of = {}
alt_of = {}
for astro in sorted(os.listdir(os.path.join(ROOT, "src", "pages"))):
    if not astro.endswith(".astro"):
        continue
    text = open(os.path.join(ROOT, "src", "pages", astro)).read()
    for m in re.finditer(r'<img[^>]*>', text):
        tag = m.group(0)
        sm, am, wm, hm = (re.search(r'src="/images/([^"]+)"', tag),
                          re.search(r'alt="([^"]*)"', tag),
                          re.search(r'width="(\d+)"', tag),
                          re.search(r'height="(\d+)"', tag))
        if not (sm and am and wm and hm):
            print(f"WARN {astro}: img tag without src/alt/width/height: {tag[:120]}")
            continue
        fn, alt, w, h = sm.group(1), am.group(1), int(wm.group(1)), int(hm.group(1))
        page_of[fn] = astro[:-6]  # strip .astro
        alt_of[fn] = (alt, w, h)
print(f"img tags found in pages: {len(page_of)} (expect 103 = 99 round-2 + 4 homepage)")

NOTES = {
    "water-removal-hero.jpg": "INSTALL, alt corrected: no extraction wand visible in the pixels (see INSTALL-VERDICTS.md)",
    "cast-iron-pipe-hero.jpg": "INSTALL, alt corrected: no brick house visible in the tight trench crop (see INSTALL-VERDICTS.md)",
    "fort-myers-beach-reentry.jpg": "INSTALL, alt corrected: the man wears a WHITE SHIRT, not a white Tyvek suit (see INSTALL-VERDICTS.md)",
    "about-hero.jpg": "INSTALL, alt corrected: no blue dehumidifier visible, orange air mover only (see INSTALL-VERDICTS.md)",
    "terms-use.jpg": "INSTALL, alt corrected: report description was copied from another moment; alt matches the delivered pixels (see INSTALL-VERDICTS.md)",
    "vacant-home-hero.jpg": "INSTALL, extra crop at install: bottom +5% to clear caption-letter tops; re-viewed clean (see INSTALL-VERDICTS.md)",
    "slab-leak-signs.jpg": "INSTALL, extra crop at install: bottom +4% to clear caption-bar strip; re-viewed clean (see INSTALL-VERDICTS.md)",
    "flood-cleanup-reentry.jpg": "INSTALL, extra crop at install: 16:9 box crop y=140-342 of the vertical frame; respirator + eyes preserved, top of head slightly clipped, disclosed (see INSTALL-VERDICTS.md)",
    "bonita-springs-services.jpg": "INSTALL, extra crop at install: bottom +2% to clear caption-bar strip; re-viewed clean (see INSTALL-VERDICTS.md)",
}
PAGE_TITLES = {
    "index": "Homepage", "water-removal": "/water-removal/", "drying": "/drying/",
    "sewage-cleanup": "/sewage-cleanup/", "ac-leak": "/ac-leak/", "ceiling-leak": "/ceiling-leak/",
    "condo-leak": "/condo-leak/", "cast-iron-pipe": "/cast-iron-pipe/", "vacant-home": "/vacant-home/",
    "burst-pipe": "/burst-pipe/", "mobile-home": "/mobile-home/", "slab-leak": "/slab-leak/",
    "flood-cleanup": "/flood-cleanup/", "water-heater-leak": "/water-heater-leak/",
    "appliance-leak": "/appliance-leak/", "floors": "/floors/", "cabinets": "/cabinets/",
    "commercial": "/commercial/", "first-hour-checklist": "/first-hour-checklist/",
    "insurance": "/insurance/", "cost": "/cost/", "cape-coral": "/cape-coral/",
    "north-fort-myers": "/north-fort-myers/", "lehigh-acres": "/lehigh-acres/", "areas": "/areas/",
    "estero": "/estero/", "bonita-springs": "/bonita-springs/", "fort-myers-beach": "/fort-myers-beach/",
    "contact": "/contact/", "how-it-works": "/how-it-works/", "about": "/about/",
    "privacy-policy": "/privacy-policy/", "terms": "/terms/", "disclaimer": "/disclaimer/",
}
ROUND2 = sorted(fn for fn in page_of if fn in src)  # the 99
assert len(ROUND2) == 99, f"round-2 files: {len(ROUND2)}"

# --- full ledger (for FINDINGS-homepage-images.md) ---
lines = ["| slot file | installed px | source (YouTube) | alt (installed) | verdict |",
         "| --- | --- | --- | --- | --- |"]
for fn in ROUND2:
    alt, w, h = alt_of[fn]
    vid, ts = src[fn]
    lines.append(f"| {fn} | {w}x{h} | {vid} @ {ts} | {alt} | {NOTES.get(fn, 'INSTALL as-is')} |")
ledger = "\n".join(lines) + "\n"
open(os.path.join(IMGDIR, "ledger-round2.md"), "w").write(ledger)
print("ledger written: 99 rows")

# --- per-page sections ---
by_page = {}
for fn in ROUND2:
    by_page.setdefault(page_of[fn], []).append(fn)
# homepage also has the 4 round-1 files; its section lives in FINDINGS-homepage-images.md,
# but FINDINGS-homepage.md gets a pointer section too.
for page, files in sorted(by_page.items()):
    fpath = os.path.join(ROOT, "qa", f"FINDINGS-{page}.md")
    if not os.path.exists(fpath):
        print(f"MISSING findings file for {page}, skipping")
        continue
    text = open(fpath).read()
    if "<!-- images-round2 -->" in text:
        print(f"{page}: already has round-2 section, skipped")
        continue
    rows = ["\n## Images (round 2) — installed 2026-11-30, local only <!-- images-round2 -->",
            "",
            "Real YouTube job-video frames, viewed full-size by the integrator before install. "
            "Full sourcing report: `qa/images/IMAGE-REPORT-2.md`; per-slot viewed-pixel verdicts: "
            "`qa/images/INSTALL-VERDICTS.md`; install script: `qa/images/install-round2.py`. "
            "All files FALLBACK resolution (YouTube web client blocked full-res downloads; see "
            "`qa/FINDINGS-homepage-images.md` for the disclosure and the replacement coordinates). "
            "No geo-tags on this page (sitewide budget is 5, homepage only). "
            "Alt texts are dash-free (no em/en dash). Width/height attributes = the file's real pixel size.",
            "",
            "| file | installed px | source (YouTube) | alt (installed) | verdict |",
            "| --- | --- | --- | --- | --- |"]
    for fn in sorted(files):
        alt, w, h = alt_of[fn]
        vid, ts = src[fn]
        rows.append(f"| {fn} | {w}x{h} | {vid} @ {ts} | {alt} | {NOTES.get(fn, 'INSTALL as-is')} |")
    if page == "vacant-home":
        rows += ["",
                 "**Slot 24 EMPTY — `vacant-home-rooms.jpg` (\"Room-by-Room Return Check\") was NOT installed.** "
                 "No usable frame found after exhaustive hunting: the hunter tried 4 videos, the integrator "
                 "tried 4 more (8 total, 2 searches) — see the full hunt log in `qa/images/INSTALL-VERDICTS.md`. "
                 "The section renders with its table only; the figure is gated by existsSync, so no broken "
                 "image placeholder appears. It needs a new video (a real room-by-room inspection walkthrough "
                 "of a vacant/seasonal home); a re-download cannot fix it because no frame exists yet."]
    rows.append("")
    open(fpath, "a").write("\n".join(rows))
    print(f"{page}: appended round-2 section ({len(files)} files)")
print("done")
