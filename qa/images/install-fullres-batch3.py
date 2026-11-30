#!/usr/bin/env python3
"""Install YouTube full-res batch-3 frames (cloud browser, 2026-11-30) for 7 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:93c5c759-c399-5245-bb00-dad45db1d244/ (look.1.png player crops,
  all 1348x705). Each crop is the video PLAYER FRAME ONLY, cut to the hero
  4:3 ratio (940x705), with mouse cursors / watermarks / buttons excluded by
  MEASURED rows (see qa/FINDINGS-fullres-batch3.md for the per-slot proof;
  every staged crop was viewed at 100% before install):
  * cape-coral-hero: shot 022607 (gF-M9Kx5ojA @ 104s), 1080p60. Square hole
    through tile into slab with muddy water; fisheye wide-angle. Cursor
    x~1170 + red Subscribe button bottom-right corner excluded by the right
    edge (1140). Worker's shoe-cover foot at bottom is part of the scene.
  * ceiling-leak-hero: shot 022638 (kMcbTJaVPuU @ 235s), 1080p. Ceiling with
    dark square hole + peeling water-stained paint. Cursor x~1160 + red
    button excluded by the right edge (1120). ALT CORRECTED: the ceiling is
    beige/tan, NOT white ("white" -> "beige").
  * cost-hero: shot 022928 (jg45cIRuBHM @ 4s), 1080p. Three blue air movers
    in the wide frame, but the mouse cursor sits ON the right mover
    (x~1185) and no 4:3 crop can include all three movers without it (the
    7 alternate look.0.jpg shots were checked: black, quality menu,
    close-ups, or the same frame with controls visible). Installed crop
    (0,0,940,705) keeps the left + centre movers, clean of cursor and the
    Express watermark. ALT CORRECTED: two movers, no dehumidifier visible
    in this frame ("Three blue air movers and a blue dehumidifier" ->
    "Two blue air movers on a tile floor in an office with black floor
    drying mats").
  * disclaimer-hero: shot 023019 (COvfTSpnWrU @ 125s), 1080p. Gutted room,
    pink insulation piles, exposed ceiling joists, worker clearing debris;
    sharp/well-lit. Cursor x~1255 excluded by the right edge (1100). ALT
    CORRECTED: the exposed framing is ceiling joists, not wall studs
    ("exposed studs" -> "exposed ceiling joists").
  * drying-hero: shot 023044 (8R7hLGBumgU @ 38s), 720p max. Two blue air
    movers + yellow hose + flood-cut walls with exposed studs. Cursor
    x~1290 excluded by the right edge (1040). ALT CORRECTED: two movers,
    and the dehumidifier at bottom-left is BLACK, not blue ("A blue air
    mover and a blue dehumidifier" -> "Two blue air movers and a black
    dehumidifier drying a room with flood cut walls"). The dehumidifier
    carries a small Dri-Eaz equipment label (disclosed, same class as the
    batch-2 TRAMEX label).
  * first-hour-checklist-hero: shot 023112 (4fD6fy2PNM0 @ 8s exact), 1080p.
    Hand turning a blue washer supply valve on a green wall, second blue
    valve beside it; exact match. Cursor x~1210 + tiny channel watermark
    bottom-right excluded by the right edge (1120).
  * floors-hero: shot 023137 (lX8-FL29btU @ 59s), 1080p. Vinyl planks with
    a section removed, black underlayment with water beading, lifted plank;
    exact match, sharp/well-lit. Cursor x~1255 excluded by the right edge
    (1100).
- HELD (not installed, see FINDINGS-fullres-batch3.md):
  * condo-leak-hero (A5ADFInxg4s @ 17s, 2160p 4K): the new frame is NOT
    genuinely better than the installed 480x360 at display size (495x371)
    - same washed-out gray low-contrast scene, looser framing, the
    installed frame is tighter. Proven by a display-size side-by-side
    (qa/images/stage-batch3/condo-side-by-side.jpg, left=new, right=
    installed). 4K of a soft source adds no detail. A better hero needs a
    different video. Same bar as batch 2's burst-pipe-hero hold.
  * contact-hero (ANsiGdDGyT8 @ 30s): FLAGGED, not changed. The INSTALLED
    480x360 frame IS the dissolve-ghosted frame - the technician's face is
    doubled and the truck scene shows through him (a real defect, live
    since round 2). The video has NO clean frame of the intended scene
    (tech + tablet + Sunbelt truck + SERVPRO truck): 30s loads black, ~32s
    is the ghosted dissolve, and the clean 28s frame shows only the
    SERVPRO wrapped truck + tech walking - and the truck door carries a
    third-party phone number "480-503-2090" (Phoenix area code) legibly.
    A phone-free tight crop of the 28s frame IS possible ((0,0,850,638) of
    the 022807 player frame: truck front + tech, phone at x~880 excluded)
    but it changes the scene and drops the "Fort Myers home" claim - the
    parent's call (tight crop / illustration / new-video hunt). The
    ghosted frame stays until he decides.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text: corrected ONLY where the crop excludes an element the old alt
  named (cost-hero) or the old alt misidentified something (ceiling-leak
  colour, disclaimer framing, drying count + dehumidifier colour);
  unchanged elsewhere. All alts dash-free. width/height set from real size.
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:93c5c759-c399-5245-bb00-dad45db1d244")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "cape-coral-hero.jpg": ("cape-coral.astro", "20261130T022607.441736841Z",
   (200, 0, 1140, 705), 4 / 3,
   "A square hole cut through tile flooring into a concrete slab with muddy water at the bottom",
   "gF-M9Kx5ojA @ 104s, 1080p60"),
 "ceiling-leak-hero.jpg": ("ceiling-leak.astro", "20261130T022638.916069310Z",
   (180, 0, 1120, 705), 4 / 3,
   "A beige ceiling with a dark square hole and brown water stains around it",
   "kMcbTJaVPuU @ 235s, 1080p"),
 "cost-hero.jpg": ("cost.astro", "20261130T022928.929757660Z",
   (0, 0, 940, 705), 4 / 3,
   "Two blue air movers on a tile floor in an office with black floor drying mats",
   "jg45cIRuBHM @ 4s, 1080p"),
 "disclaimer-hero.jpg": ("disclaimer.astro", "20261130T023019.172057862Z",
   (160, 0, 1100, 705), 4 / 3,
   "A gutted room with exposed ceiling joists and piles of insulation after a flood",
   "COvfTSpnWrU @ 125s, 1080p"),
 "drying-hero.jpg": ("drying.astro", "20261130T023044.142809381Z",
   (100, 0, 1040, 705), 4 / 3,
   "Two blue air movers and a black dehumidifier drying a room with flood cut walls",
   "8R7hLGBumgU @ 38s, 720p"),
 "first-hour-checklist-hero.jpg": ("first-hour-checklist.astro", "20261130T023112.447844322Z",
   (180, 0, 1120, 705), 4 / 3,
   "A hand turning a blue washer supply valve on a green wall with a second blue valve beside it",
   "4fD6fy2PNM0 @ 8s, 1080p"),
 "floors-hero.jpg": ("floors.astro", "20261130T023137.320712394Z",
   (160, 0, 1100, 705), 4 / 3,
   "Vinyl planks with a section removed, black underlayment exposed with water beading on it and a lifted plank",
   "lX8-FL29btU @ 59s, 1080p"),
}

def set_exif(path):
    exif = piexif.load(path)
    exif["0th"][piexif.ImageIFD.ImageDescription] = SITE.encode("utf-8")
    exif["GPS"] = {}
    piexif.insert(piexif.dump(exif), path)

def main():
    for name, (_, _, _, _, alt, _) in JOBS.items():
        assert "\u2014" not in alt and "\u2013" not in alt, f"dash in alt: {alt}"
    dirty = subprocess.run(["git", "status", "--porcelain", "src/pages/"], cwd=ROOT,
                           capture_output=True, text=True).stdout
    dirty_pages = [l[3:] for l in dirty.splitlines() if l.strip()]
    mine = {v[0] for v in JOBS.values()}
    clash = [p for p in dirty_pages if os.path.basename(p) in mine]
    assert not clash, f"my page files dirty, refusing: {clash}"
    print(f"note: other dirty page files left alone: {[p for p in dirty_pages if os.path.basename(p) not in mine]}")
    for name, (page, shot, box, ratio, alt, src) in sorted(JOBS.items()):
        src_path = os.path.join(SNAP, shot, "look.1.png")
        assert os.path.exists(src_path), f"missing screenshot: {src_path}"
        im = Image.open(src_path).convert("RGB").crop(box)
        assert abs(im.size[0] / im.size[1] - ratio) < 0.005, f"not {ratio:.3f}: {name} {im.size}"
        dst = os.path.join(PUB, name)
        im.save(dst, quality=85)
        set_exif(dst)
        ex = piexif.load(dst)
        assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, name
        assert not ex.get("GPS", {}), f"GPS leaked onto {name}"
        assert b"http://ns.adobe.com/xap/1.0/" not in open(dst, "rb").read(), f"XMP in {name}"
        w, h = Image.open(dst).size
        # update the img tag in the page: alt + width + height, matched by src
        ppath = os.path.join(PAGES, page)
        text = open(ppath).read()
        pat = re.compile(r'(<img src="/images/' + re.escape(name) + r'" alt=")[^"]*(" width=")\d+(" height=")\d+')
        new, n = pat.subn(lambda m: m.group(1) + alt + m.group(2) + str(w) + m.group(3) + str(h), text)
        assert n == 1, f"img tag not found exactly once in {page}: {n}"
        open(ppath, "w").write(new)
        print(f"  {name}: {w}x{h} from {src} -> {page}")

if __name__ == "__main__":
    main()
