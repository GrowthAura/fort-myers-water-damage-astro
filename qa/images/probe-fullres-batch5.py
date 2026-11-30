#!/usr/bin/env python3
"""Batch-5 probe: serve dist/ on :8935, then for the 6 changed pages check
overflow (scrollWidth == viewport at 1440/390/320), each installed figure
img loads with its installed natural size, and shoot desktop full-page +
mobile-390 top into qa/shots/fullres-batch5/. Server started by hand
(nohup, PID file) and killed by PID after. Run with the Arizona venv
python (Playwright bundled Chromium; never pass
executable_path='/opt/meta-chromium/chrome').
"""
import json, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8935
# slug -> {filename: (w, h)}
PAGES = {
 "ac-leak": {"ac-leak-mapping.jpg": (1037, 460)},
 "lehigh-acres": {"lehigh-acres-well.jpg": (1474, 663),
                  "lehigh-acres-services.jpg": (1471, 703)},
 "cast-iron-pipe": {"cast-iron-pipe-camera.jpg": (1464, 675)},
 "slab-leak": {"slab-leak-drying.jpg": (1201, 561)},
 "ceiling-leak": {"ceiling-leak-sagging.jpg": (1251, 828)},
 "cape-coral": {"cape-coral-water.jpg": (1474, 737)},
}
SHOTS = os.path.join(ROOT, "qa", "shots", "fullres-batch5")
os.makedirs(SHOTS, exist_ok=True)

def main():
    results = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for slug, want in PAGES.items():
            url = f"http://127.0.0.1:{PORT}/{slug}/"
            rec = {"url": url, "overflow": {}, "imgs": {}}
            for w in (1440, 390, 320):
                pg = b.new_page(viewport={"width": w, "height": 900})
                pg.goto(url, wait_until="networkidle")
                pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                pg.wait_for_timeout(1200)
                pg.evaluate("window.scrollTo(0, 0)")
                pg.wait_for_timeout(400)
                sw = pg.evaluate("document.documentElement.scrollWidth")
                rec["overflow"][str(w)] = (sw == w)
                if w == 1440:
                    for name in want:
                        got = pg.evaluate("""(name) => {
                            const img = document.querySelector('img[src*="' + name + '"]');
                            return img ? {nw: img.naturalWidth, nh: img.naturalHeight,
                                          complete: img.complete} : null;
                        }""", name)
                        rec["imgs"][name] = got
                    pg.screenshot(path=os.path.join(SHOTS, f"{slug}-desktop.png"), full_page=True)
                if w == 390:
                    pg.screenshot(path=os.path.join(SHOTS, f"{slug}-mobile390.png"))
                pg.close()
            results[slug] = rec
            print(slug, json.dumps(rec))
        b.close()
    bad = []
    for s, r in results.items():
        if not all(r["overflow"].values()):
            bad.append(s + ":overflow")
        for name, want in PAGES[s].items():
            got = r["imgs"].get(name)
            if not got or (got["nw"], got["nh"]) != want or not got["complete"]:
                bad.append(s + ":" + name)
    print("FAILURES:", bad if bad else "none")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
