#!/usr/bin/env python3
"""Install YouTube full-res batch-1 frames (cloud browser, 2026-11-30) for 7 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:79861644-29a2-521a-8b04-8d4a9f70dab1/ (look.0.jpg full-browser
  shots; batch 1 produced NO look.3.png files - the captures are the LAST
  look.0.jpg of each video's segment in the timeline, verified by manifest URL).
  Each crop is the video PLAYER FRAME ONLY, cut to the slot aspect (heroes 4:3,
  flood-cleanup-reentry 16:9 like its installed file), with player chrome /
  progress bar / burned-in banners / watermarks / tooltips / cursors excluded
  by MEASURED rows (see qa/FINDINGS-fullres-batch1.md for the per-slot proof):
  * flood-cleanup-reentry: shot 005320.068 (0:10), vertical video x436-931;
    crop y250-528 (16:9). Respirator + eyes preserved, head top clipped (as in
    round 2), window glare top-right is the real scene.
  * commercial-hero: shot 005402.154 (0:11), banner top row y=638 (white box);
    crop ends y=628. Left crop keeps the taped doorway + sheeting + gesturing
    hand; the person at the right is OUT of the crop -> alt corrected.
    Banner is present at 0:06, 0:11 AND 0:16 (alt look verified) - no
    banner-free frame in this scene; the 0:16 frame also loses the person
    and adds building icons + an open Quality menu.
  * estero-hero: shot 005433.207 (0:04), blue banner top row y=668;
    crop ends y=658. Left edge x=170 clears the "-10" seek overlay
    (rightmost x=150); right edge x=957 clears the channel logo (x>1210).
    Banner is present at 0:01, 0:04 and 0:09 (alt looks verified) - no
    banner-free frame in this opening ceiling shot.
  * lehigh-acres-hero: shot 005517.915 (1:09), "THE FAMILY Handyman" watermark
    leftmost x=924; crop right edge x=896 clears it. The water heater is OUT
    of the crop -> alt corrected. Small "Laurel McCullough Well Drilling, Inc."
    sign on the control box + "WELL-X-TROL" tank label are real equipment
    labels in the scene (disclosed, same class as the DRI-EAZ caveat).
  * water-removal-hero: shot 005547.785 (0:30), SERVPRO logo leftmost x=1116;
    crop right edge x=923 clears it; progress bar rows y=759-762; crop ends
    y=748. The worker's head is out of frame in the SOURCE at 0:30 (low camera
    angle) - disclosed, not a crop artifact.
  * vacant-home-hero: shot 005803.468 (0:44), banner text top row y=724;
    crop ends y=710. Right crop keeps the man + futon + debris; the dresser
    is OUT of the crop -> alt corrected. Man's feet slightly clipped at the
    bottom edge - disclosed.
  * areas-hero: shot 010457.470 (0:37), Settings tooltip top row y=727,
    progress bar rows y=759-762, mouse cursor x1240-1247 y638-651; crop
    (379,68,1235,710) clears all three (right edge 5px left of the cursor,
    bottom 17px above the tooltip). Bathtub centre, studs, shelves, air-mover
    sliver at the right edge - all kept. The pilot's rejected scene IS here.
- HELD (not installed, see FINDINGS-fullres-batch1.md):
  * about-work (5Vl67YD38fQ @ 0:21, 480p max): new capture is NOT genuinely
    better than the installed 480x260 - same 480p source, motion blur on the
    crouching worker's arm + smeared face on the standing worker; the
    installed frame is a cleaner moment. Screenshot is a 1.37x upscale of
    the 480p source, so no honest resolution gain either.
  * cast-iron-pipe-cleanup (5Vl67YD38fQ @ 0:59, 480p max): same - the
    technician is heavily motion-blurred bending over, and the shot carries
    the control bar + a Settings tooltip; the installed 480x260 is cleaner.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text: corrected ONLY where the crop excludes an element the old alt
  named (commercial, lehigh-acres, vacant-home); unchanged elsewhere.
  All alts dash-free. width/height set from real size.
- Refuses to edit a page file that is dirty in git (a fix+QA coordinator runs
  in parallel; its files are favicon/Layout/global.css/contact/cabinets/
  cast-iron-pipe - none of the 7 pages below).
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:79861644-29a2-521a-8b04-8d4a9f70dab1")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "flood-cleanup-reentry.jpg": ("flood-cleanup.astro", "20261130T005320.068889955Z",
   (436, 250, 931, 528), 16 / 9,
   "A man in a blue protective suit and a full face respirator entering a home",
   "U6lEVpn-SzQ @ 0:10, 1080p"),
 "commercial-hero.jpg": ("commercial.astro", "20261130T005402.154143926Z",
   (16, 68, 763, 628), 4 / 3,
   "An office with plastic containment taped over a doorway",
   "CtNsrCV_R3k @ 0:11, 2160p 4K"),
 "estero-hero.jpg": ("estero.astro", "20261130T005433.207807903Z",
   (170, 68, 957, 658), 4 / 3,
   "A damaged apartment ceiling with a hole, water stains, peeling paint and a bucket hanging to catch drips",
   "22nuvW5z1tQ @ 0:04, 1080p"),
 "lehigh-acres-hero.jpg": ("lehigh-acres.astro", "20261130T005517.915338235Z",
   (16, 68, 896, 728), 4 / 3,
   "A blue well pressure tank against a block wall with a presenter gesturing",
   "9fTzXVIQDBY @ 1:09, 1080p Premium"),
 "water-removal-hero.jpg": ("water-removal.astro", "20261130T005547.785184693Z",
   (16, 68, 923, 748), 4 / 3,
   "A flooded commercial space with a red wall, debris and standing water",
   "Ti0BuZ354is @ 0:30, 1080p"),
 "vacant-home-hero.jpg": ("vacant-home.astro", "20261130T005803.468366432Z",
   (499, 68, 1355, 710), 4 / 3,
   "A man standing in a muddy living room with a futon and debris on the floor after a flood",
   "DZI6TnF-fK4 @ 0:44, 1080p"),
 "areas-hero.jpg": ("areas.astro", "20261130T010457.470000993Z",
   (379, 68, 1235, 710), 4 / 3,
   "A gutted room with flood cut walls and a bathtub in Fort Myers",
   "ANsiGdDGyT8 @ 0:37, 1080p"),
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
        src_path = os.path.join(SNAP, shot, "look.0.jpg")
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
