#!/usr/bin/env python3
"""Batch-10 probe: serve dist/ on :8940, then for the 5 affected pages check
overflow (scrollWidth == viewport at 1440/390/320), each installed figure
img loads with its installed natural size, and shoot desktop full-page +
mobile-390 top into qa/shots/fullres-batch10/. Server started by hand
(nohup, PID file) and killed by verified PID after (PID files have held
stale PIDs three times now - confirm with `ss` first). Run with the Arizona venv
python (Playwright bundled Chromium; never pass
executable_path='/opt/meta-chromium/chrome').
"""
import json, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8940
# slug -> {filename: (w, h)}
PAGES = {
 "mobile-home": {"mobile-home-layers.jpg": (1476, 830)},
 "north-fort-myers": {},
 "water-heater-leak": {"water-heater-leak-locations.jpg": (1476, 830)},
 "fort-myers-beach": {},
 "terms": {"terms-use.jpg": (1476, 830)},
}
SHOTS = os.path.join(ROOT, "qa", "shots", "fullres-batch10")
os.makedirs(SHOTS, exist_ok=True)

def main():
    results = {}
    failures = []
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
                if sw != w:
                    failures.append(f"{slug} overflow at {w}: scrollWidth {sw}")
                if w == 1440:
                    for name, (ew, eh) in want.items():
                        got = pg.evaluate("""(name) => {
                            const img = document.querySelector('img[src*="' + name + '"]');
                            return img ? {nw: img.naturalWidth, nh: img.naturalHeight,
                                          complete: img.complete} : null;
                        }""", name)
                        rec["imgs"][name] = got
                        if not got or got["nw"] != ew or got["nh"] != eh or not got["complete"]:
                            failures.append(f"{slug} {name}: expected {ew}x{eh}, got {got}")
                    pg.screenshot(path=os.path.join(SHOTS, f"{slug}-desktop.png"), full_page=True)
                if w == 390:
                    pg.screenshot(path=os.path.join(SHOTS, f"{slug}-mobile390.png"))
                pg.close()
            results[slug] = rec
            print(slug, json.dumps(rec))
        b.close()
    print("FAILURES:", failures if failures else "none")
    sys.exit(1 if failures else 0)

if __name__ == "__main__":
    main()
