#!/usr/bin/env python3
"""Install YouTube full-res batch-5 frames (cloud browser, 2026-11-30) for 7 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:a4c13e6b-da7b-5fb1-a977-a6c2e0110a05/ (look.1.png player crops,
  1474x755/770/828). Each crop is the video PLAYER FRAME ONLY, cut to the
  slot ratio, with cursors / watermarks / banners / player chrome excluded by
  MEASURED rows (see qa/FINDINGS-fullres-batch5.md for the per-slot proof;
  every staged crop was viewed at 100% before install):
  * ac-leak-mapping: shot 031138 (6LHEO6giT2A @ 0s, 1080p). Thermal camera
    close-up, yellow/pink thermal image of a wall/door, louvered door at
    left, wooden floor at right. The CALIBER HOME INSPECTIONS banner
    (white text top row y=620 in the frame) is excluded by ending the crop
    at x=1037 (banner starts x~1050); the leg at top-right is excluded the
    same way. The camera's top curve and E8 logo are cut by this crop
    (disclosed trade-off: no clean crop keeps both the full display and
    the camera top at the slot ratio). The installed 640x284 file ALSO
    shows no hand, and carries a tiny CALIBER house-logo sliver at its
    bottom-right corner - the new crop REMOVES that sliver. ALT CORRECTED:
    no hand is visible in any frame of this video (the browser's "hand
    partially visible" was not borne out by pixels) - "a hand holding a
    thermal camera" -> "a thermal camera". The installed alt was wrong
    for the installed file too. All three on-screen readings (73.2, 77.3,
    70.0) are fully visible in the crop.
  * lehigh-acres-well: shot 031226 (9fTzXVIQDBY @ 125s, 1080p). Pressure
    gauge top-left, brass valves centre, blue PEX pipe bottom-left, hand
    turning a valve centre-right. "THE FAMILY Handyman" watermark
    (grey text top row y=704) excluded by ending the crop at y=663
    (41px margin). Hand slightly motion-blurred, gauge/valves sharp.
  * cast-iron-pipe-camera: shot 031602 (LFIcRlAOFw0 @ 25s, 720p max).
    Sewer-camera view looking down a dark scaled/corroded cast-iron pipe,
    pipe opening centred. Burned-in "4 ft" overlay (x~1010-1190, y~690-760,
    located by viewing the bottom-right quadrant at 100%) excluded by
    ending the crop at y=675. Camera-light flare washes out the
    bottom-left corner (in the scene, same as the installed file).
  * slab-leak-drying: shot 031647 (0INQhLXmkCs @ 14s, 1080p). Flood-cut
    wall with exposed studs and CertainTeed insulation, blue dehumidifier
    on a tile floor (grey dehumidifier partly at right). Phone
    "866-869-4167" (white-text bottom y=108), "FLOOD DAMAGE PRO" (bottom
    y~90) and "Available 24/7" blue banner (top y=682) are ALL excluded by
    the crop (200,120,1401,681): starts below the phone/logo, ends above
    the banner. The left windowsill is cut by this crop (disclosed).
  * ceiling-leak-sagging: shot 031723 (UerSWuet54Y @ 576s, 720p max).
    Popcorn ceiling panel sagging down with a large brown water stain,
    worker in mask/ear protection bottom-right not obscuring the panel.
    Slight softness; no banner/watermark.
  * lehigh-acres-services: shot 031816 (0INQhLXmkCs @ 33s, 1080p). Two
    orange Ridgid air movers foreground/right, blue LGR 2000 dehumidifier
    centre-back, concrete slab floor with flood-cut baseboards. Phone
    banner (bottom y~80) and "FLOOD DAMAGE PRO" logo (bottom y~110,
    located by viewing the top-right corner at 100% - the first crop
    (0,100,1474,805) CAUGHT the logo, proving the white-text detector's
    y=79 was wrong; restaged to start y=125) are both excluded by the
    crop (0,125,1471,828). The LGR 2000 label sits at the top edge,
    slightly cut - same as the installed file.
  * cape-coral-water: shot 032316 (cOkqhYAlu4U @ 201s, 2160p 4K). Flooded
    drinking-water meter box in grass, dark/brown water, meter visible in
    the centre, probe stick at left, grass all around; exact match,
    sharp/well-lit. The tiny channel subscribe mark at the extreme
    bottom-right edge is excluded by ending the crop at y=737 (no red
    pixels found in the bottom-right corner by PIL scan).
- HELD (not installed, see FINDINGS-fullres-batch5.md):
  * bonita-springs-river (h-YUmmO8ZFs @ 64s, 360p MAX): the video tops out
    at 360p, so the browser screenshot is an upscale of a 640x360 frame -
    a crop from it has LESS effective detail (~460x360) than the installed
    499x360 file. Display-size side-by-side
    (qa/images/stage-batch5/bonita-river-side-by-side.jpg, 1132x817)
    proves no genuine gain; the new crop's framing is also slightly
    tighter on the woman. Installed file stays.
  * privacy-policy-choices (h-YUmmO8ZFs @ 106s, 360p MAX): same 360p
    ceiling, same moment as the installed file, no genuine gain.
    Display-size side-by-side
    (qa/images/stage-batch5/privacy-choices-side-by-side.jpg) proves it;
    the installed framing (man's face more toward camera) is as good or
    better. Installed file stays.
  * slab-leak-hero RE-CAPTURE (NJWss4WGBHA @ 199s, 2160p 4K): the new
    frame IS sharper, but the worker's head is cut at the top edge and the
    pipe fitting is obscured by the plastic sheet the worker is holding
    over the hole's centre (the Quikrete bag is excluded by the crop).
    Display-size side-by-side
    (qa/images/stage-batch5/slab-leak-hero-side-by-side.jpg, 495x371)
    proves it. The installed 480x360 frame shows the hole + a pipe
    fitting + muddy water + the white slab edge cleanly with no people -
    the better hero even though softer. Needs a different video.
- Reuse net (qa/images/reuse_check.py, fresh disk reads vs the 99 PHP
  images): 0 exact md5 on all 7. One close aHash flag
  (ceiling-leak-sagging vs hero-sewage-cleanup.jpg, dist 10) adjudicated
  NOT a reuse by full-size viewed pixels - the PHP photo is a hazmat-suited
  technician vacuuming sewage in a bathroom; a different photo entirely.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text: corrected ONLY where the old alt claims something not visible
  in the photo (ac-leak-mapping hand); unchanged elsewhere. All alts
  dash-free. width/height set from real size.
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:a4c13e6b-da7b-5fb1-a977-a6c2e0110a05")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "ac-leak-mapping.jpg": ("ac-leak.astro", "20261130T031138.080874259Z",
   (0, 215, 1037, 675), 640 / 284,
   "A thermal camera showing a yellow and pink thermal image of a wall",
   "6LHEO6giT2A @ 0s, 1080p"),
 "lehigh-acres-well.jpg": ("lehigh-acres.astro", "20261130T031226.149553976Z",
   (0, 0, 1474, 663), 640 / 288,
   "A hand turning a valve on a well pressure tank, with a pressure gauge and blue PEX pipe visible",
   "9fTzXVIQDBY @ 125s, 1080p"),
 "cast-iron-pipe-camera.jpg": ("cast-iron-pipe.astro", "20261130T031602.390661884Z",
   (5, 0, 1469, 675), 640 / 295,
   "A sewer camera view looking down a dark cast-iron pipe, with the pipe opening centred",
   "LFIcRlAOFw0 @ 25s, 720p"),
 "slab-leak-drying.jpg": ("slab-leak.astro", "20261130T031647.774207992Z",
   (200, 120, 1401, 681), 640 / 299,
   "A flood-cut wall with exposed studs and insulation, with a blue dehumidifier drying the tile floor",
   "0INQhLXmkCs @ 14s, 1080p"),
 "ceiling-leak-sagging.jpg": ("ceiling-leak.astro", "20261130T031723.705396715Z",
   (110, 0, 1361, 828), 544 / 360,
   "A ceiling panel sagging down with a large brown water stain",
   "UerSWuet54Y @ 576s, 720p"),
 "lehigh-acres-services.jpg": ("lehigh-acres.astro", "20261130T031816.025219356Z",
   (0, 125, 1471, 828), 640 / 306,
   "Two orange air movers and a blue dehumidifier drying a concrete slab floor",
   "0INQhLXmkCs @ 33s, 1080p"),
 "cape-coral-water.jpg": ("cape-coral.astro", "20261130T032316.391944872Z",
   (0, 0, 1474, 737), 640 / 320,
   "A flooded drinking-water meter box in grass, with dark water and a meter visible",
   "cOkqhYAlu4U @ 201s, 2160p 4K"),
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
