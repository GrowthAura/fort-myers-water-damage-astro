#!/usr/bin/env python3
"""Install YouTube full-res batch-6 frames (cloud browser, 2026-11-30) for 8 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:5b749d3c-fcb7-5e09-bbe2-4cdaf6c68629/ (look.1.png player crops,
  1476x820/830). Each crop is the video PLAYER FRAME ONLY, cut to the
  slot ratio, with watermarks / banners / player chrome excluded by
  MEASURED rows (see qa/FINDINGS-fullres-batch6.md for the per-slot proof;
  every staged crop was viewed at 100% before install, and the 6 close
  calls were proven by display-size side-by-sides in qa/images/stage-batch6/):
  * condo-leak-drying: shot 034756 (uSr-cdld2Sc @ 127s, 1080p). Blue Dri-Eaz
    Evolution LGR dehumidifier in a bathroom, toilet at left, bathtub
    behind; exact match, sharp. The channel watermark box (white, purple
    circle-slash icon, black top edge; x~1326-1476, y~715-830, located by
    viewing the bottom-right corner at 100% + PIL near-white scan) is
    excluded by the crop (0,0,1372,710), which ends above the box top;
    0 near-white pixels in the staged crop's bottom-right 200x120, and
    the corner viewed at 100% shows only the door handle + wallpaper.
    The INSTALLED 640x331 file itself carries a watermark sliver at its
    bottom-right corner (proven by viewing its corner at 100%) - the new
    crop REMOVES it. Trade-off: the crop cuts the dehumidifier's base at
    the bottom edge; the unit, toilet and tub stay fully legible.
    'Evolution LGR' branding on the unit is in-scene equipment branding.
  * insurance-adjuster: shot 034811 (uSr-cdld2Sc @ 103s, 1080p). Hand
    holding a TRAMEX Moisture Encounter Plus analog meter horizontal
    against a wall; the gauge dial, needle and brand are crisp and
    legible in the new crop (illegible in the installed file). Same
    watermark box excluded by the same (0,0,1372,710) crop; the installed
    file carries the same bottom-right sliver. TRAMEX brand legible -
    equipment label, disclosed.
  * water-heater-leak-drying: shot 034823 (uSr-cdld2Sc @ 142s, 1080p).
    White home dehumidifier on a carpeted bedroom floor, outlet + plug +
    cord visible at right, "50" reading on the control panel; much
    sharper than the installed file. Same watermark box excluded by
    (0,0,1372,710); installed file carries the same sliver. Trade-off:
    the crop cuts the unit's base at the bottom edge; plug/cord/outlet
    stay fully visible.
  * commercial-arrival: shot 034939 (CtNsrCV_R3k @ 28s exact, 2160p 4K).
    Crew member pulling drywall in an office hallway, plastic containment
    at right, grey/black air mover in the foreground bottom; sharp,
    well-lit (GoPro wide-angle, slight hand motion); no banner/watermark
    visible in the crop.
  * commercial-buildings: shot 035050 (CtNsrCV_R3k @ 5s exact, 4K).
    Office room with plastic containment taped over a doorway at left,
    dark carpet floor, debris at the bottom-left corner; much sharper
    than the installed file. The FIRST capture (035041) carried the
    YouTube progress-bar line + play pill at the bottom-right - the
    035050 retake is clean (grey-row scan finds no progress bar). The
    burned-in banners at ~2s and ~6-16s were avoided by using exact 5s.
  * about-guides: shot 035308 (GUecuymrTVM @ 143s, 4K). Technician in a
    yellow shirt holding a phone showing a photo of a moisture meter
    reading, the meter beside the phone; phone screen sharp. The
    burned-in 'Cat1 water...' overlay at 140-141s was avoided by using
    143s. Background dark but phone screen sharp; no banner/watermark.
  * ac-leak-ceiling: shot 035446 (qAxJb0J1HH0 @ 9s, 1080p). Long T-shaped
    water stain streak on a white ceiling; faint in reality but clearly
    visible, and crisper than the installed file at display size
    (side-by-side proves it). The 12s burned-in text 'Water stains on
    your ceiling' was avoided. The small SIC (Silver Cymbal) watermark
    the browser reported in the full frame is NOT in the player crop:
    0 red pixels in the bottom-right corner by PIL scan.
  * appliance-leak-shutoff: shot 035600 (B1qNLj2Ovbk @ 25s exact, 1080p).
    Washer supply valve box with red and blue valves, black hoses, white
    drain pan below; sharp, well-lit. 'Sd' labels on the valve bodies
    are in-scene product labels, disclosed. No banner/watermark.
- HELD (not installed, see FINDINGS-fullres-batch6.md):
  * appliance-leak-drying (zpZH6OFPBFA @ 272s, 1080p): the new frame
    shows the fan from the BACK at a steep angle, cut off at the bottom
    edge - the grille is not visible at all. The INSTALLED 640x360 file
    shows the fan from the FRONT (grille fully visible, hand on the top
    handle) - the better photo. Display-size side-by-side
    (qa/images/stage-batch6/appliance-leak-drying-side-by-side.jpg)
    proves it. Sharper but worse-composed is not genuinely better.
    Installed file stays; no re-capture needed (the installed photo is
    the good front view).
- Reuse net (qa/images/reuse_check.py, fresh disk reads vs the 99 PHP
  images): 0 exact md5 on all 8. One close aHash flag (ac-leak-ceiling
  vs help-sewage-cleanup.jpg, dist 10) adjudicated NOT a reuse by
  full-size viewed pixels - the PHP photo is a hazmat-suited technician
  vacuuming black sewage in a bathroom; a different photo entirely
  (the 8x8 aHash is weak on near-monochrome images).
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text: unchanged on all 8 - every alt matches its new frame.
  All alts dash-free. width/height set from real size.
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:5b749d3c-fcb7-5e09-bbe2-4cdaf6c68629")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "condo-leak-drying.jpg": ("condo-leak.astro", "20261130T034756.868848199Z",
   (0, 0, 1372, 710), 640 / 331,
   "A blue dehumidifier in a bathroom with a toilet and bathtub behind it",
   "uSr-cdld2Sc @ 127s, 1080p"),
 "insurance-adjuster.jpg": ("insurance.astro", "20261130T034811.671611197Z",
   (0, 0, 1372, 710), 640 / 331,
   "A hand holding an analog moisture meter against a wall, the meter held horizontal",
   "uSr-cdld2Sc @ 103s, 1080p"),
 "water-heater-leak-drying.jpg": ("water-heater-leak.astro", "20261130T034823.643934944Z",
   (0, 0, 1372, 710), 640 / 331,
   "A white home dehumidifier on a carpeted bedroom floor plugged into the wall",
   "uSr-cdld2Sc @ 142s, 1080p"),
 "commercial-arrival.jpg": ("commercial.astro", "20261130T034939.078995363Z",
   (0, 0, 1453, 820), 638 / 360,
   "A crew member cutting drywall in an office hallway with plastic containment and a grey air mover in the foreground",
   "CtNsrCV_R3k @ 28s, 2160p 4K"),
 "commercial-buildings.jpg": ("commercial.astro", "20261130T035050.000182259Z",
   (0, 0, 1453, 820), 638 / 360,
   "An office room with a plastic containment barrier taped over a doorway, a dark wet floor and debris at the left",
   "CtNsrCV_R3k @ 5s, 2160p 4K"),
 "about-guides.jpg": ("about.astro", "20261130T035308.386978481Z",
   (0, 0, 1458, 820), 640 / 360,
   "A technician holding a phone showing a photo of a moisture meter reading",
   "GUecuymrTVM @ 143s, 2160p 4K"),
 "ac-leak-ceiling.jpg": ("ac-leak.astro", "20261130T035446.071054057Z",
   (0, 0, 1458, 820), 640 / 360,
   "A long water stain streak on a white ceiling",
   "qAxJb0J1HH0 @ 9s, 1080p"),
 "appliance-leak-shutoff.jpg": ("appliance-leak.astro", "20261130T035600.541559491Z",
   (0, 0, 1458, 820), 640 / 360,
   "A washer supply valve box with red and blue valves, black hoses and a white drain pan below",
   "B1qNLj2Ovbk @ 25s, 1080p"),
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
