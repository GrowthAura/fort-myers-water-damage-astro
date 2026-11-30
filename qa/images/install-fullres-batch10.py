#!/usr/bin/env python3
"""Install YouTube full-res batch-10 frames (cloud browser, 2026-11-30) for 3 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:d3aecc21-1a2e-50f5-af11-3b66b5e610e8/ (look.1.png player crops,
  1476x832, no player chrome - bottom 12 rows verified 0 red samples, i.e.
  no progress bar). Each crop is cut to exact 16:9 (0,0,1476,830), with
  watermarks / banners / player chrome excluded by MEASURED rows (see
  qa/FINDINGS-fullres-batch10.md for the per-slot proof; every staged crop
  was viewed at 100% before install, bottom-right corners viewed at 100%,
  and the 2 close calls were proven by display-size side-by-sides in
  qa/images/stage-batch10/):
  * mobile-home-layers: shot 051242 (GfT_viEHN7M @ 100s exact, 1080p60).
    Floor joists and pink insulation, decking removed under a manufactured
    home floor; sharp, well-lit. The burned-in 'Most of the blocking is
    finished' banner at ~1:44 was avoided by using 1:40. Slight
    fisheye/warm tone, as in the source. The installed 640x360 file is a
    DIFFERENT moment (a foot in a shoe + plaid shirt intrude on the
    joists); the new frame is the cleaner view of the same subject.
  * water-heater-leak-locations: shot 051713 (wxrlIFlKaIk @ 9s, 1080p).
    Laundry/utility sink left, water heater centre, furnace right; sharp,
    well-lit. The exact 18s frame is a blurry close-up of the heater pan
    with no sink/furnace visible - the 9s wide utility-room frame in the
    same room was used instead. Same moment/room as the installed file,
    wider and sharper (the furnace is fully visible). The furnace's
    'American Standard' label and the heater's yellow spec label are
    in-scene equipment labeling.
  * terms-use: shot 052102 (DZI6TnF-fK4 @ 22s, 1080p). Man standing in a
    doorway holding a pole/tool, blue pump at his feet in the crawlspace
    opening; same moment as the installed file, much sharper. The
    burned-in 'REMOVE WATER FROM CRAWLSPACE' banner at ~27s was avoided
    at 22s - verified by viewing the staged crop at 100%. The top of the
    frame is slightly overexposed (a plain white wall, same in the
    installed file) and does not hurt the photo at display size.
- HELD (not installed, see FINDINGS-fullres-batch10.md):
  * north-fort-myers-floor (iCNdHRoCags @ 91s, 1080p): the new frame is
    the same moment as the installed file but a giant out-of-focus bare
    arm dominates ~40% of the frame and hides the floor. The INSTALLED
    640x360 wide shot shows the opened floor, soaked yellow insulation,
    rotten decking and the new joist being fitted far more clearly.
    Display-size side-by-side
    (qa/images/stage-batch10/north-fort-myers-floor-side-by-side.jpg)
    proves the installed file is better. Installed file stays; no
    re-capture needed (the installed photo is the good wide view).
  * fort-myers-beach-reentry (COvfTSpnWrU @ 47s, 1080p): the new frame is
    a DIFFERENT scene - a man in a white protective SUIT removing drywall
    in a gutted interior, small and door-framed. The installed alt says
    'a man in a white shirt ... with storm debris and a damaged home
    behind him', which the new frame does NOT show (no white shirt, no
    outdoor storm debris). The INSTALLED 640x360 file matches its alt
    exactly and carries the reentry/storm context the slot is about.
    Display-size side-by-side
    (qa/images/stage-batch10/fort-myers-beach-reentry-side-by-side.jpg)
    proves the installed file is the better photo for this slot.
    Installed file stays; no re-capture needed.
  * privacy-policy-sharing, sewage-cleanup-containment,
    water-removal-equipment, water-removal-surge: the browser found NO
    usable frame (wrong ledger timestamps / no good frame in the segment)
    - recorded as HELD in the ledger, different videos needed. See
    FINDINGS-fullres-batch10.md.
- Alt corrections: 0 - every alt matches its new frame.
- Reuse net (qa/images/reuse_check.py, fresh disk reads vs the 99 PHP
  images): run on the staged crops before install; 0 exact md5 on all 3,
  nearest aHash dist 11-22 (no close flags at all). Re-run on installed
  files after; see FINDINGS-fullres-batch10.md for the result.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:d3aecc21-1a2e-50f5-af11-3b66b5e610e8")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "mobile-home-layers.jpg": ("mobile-home.astro", "20261130T051242.192031167Z",
   (0, 0, 1476, 830), 640 / 360,
   "Floor joists and pink insulation with decking removed under a manufactured home floor",
   "GfT_viEHN7M @ 100s exact, 1080p60"),
 "terms-use.jpg": ("terms.astro", "20261130T052102.252569764Z",
   (0, 0, 1476, 830), 640 / 360,
   "A man standing in a doorway holding a tool with a blue pump at his feet and water on the floor",
   "DZI6TnF-fK4 @ 22s, 1080p"),
 "water-heater-leak-locations.jpg": ("water-heater-leak.astro", "20261130T051713.945977872Z",
   (0, 0, 1476, 830), 640 / 360,
   "A water heater in a utility room with a laundry sink beside it and a furnace on the right",
   "wxrlIFlKaIk @ 9s, 1080p"),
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
    # Re-run escape hatch: after a partial run (e.g. a ratio assert mid-way),
    # the page files are dirty with THIS script's own img-tag edits only.
    # Verify that with `git diff` first, then re-run with FULLRES_ALLOW_DIRTY=1.
    if os.environ.get("FULLRES_ALLOW_DIRTY") != "1":
        assert not clash, f"my page files dirty, refusing: {clash}"
    else:
        print(f"FULLRES_ALLOW_DIRTY=1: proceeding despite dirty own pages: {clash}")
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
