#!/usr/bin/env python3
"""Batch-6 probe: serve dist/ on :8936, then for the 7 changed pages check
overflow (scrollWidth == viewport at 1440/390/320), each installed figure
img loads with its installed natural size, and shoot desktop full-page +
mobile-390 top into qa/shots/fullres-batch6/. Server started by hand
(nohup, PID file) and killed by PID after. Run with the Arizona venv
python (Playwright bundled Chromium; never pass
executable_path='/opt/meta-chromium/chrome').
"""
import json, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8936
# slug -> {filename: (w, h)}
PAGES = {
 "condo-leak": {"condo-leak-drying.jpg": (1372, 710)},
 "insurance": {"insurance-adjuster.jpg": (1372, 710)},
 "water-heater-leak": {"water-heater-leak-drying.jpg": (1372, 710)},
 "commercial": {"commercial-arrival.jpg": (1453, 820),
                "commercial-buildings.jpg": (1453, 820)},
 "about": {"about-guides.jpg": (1458, 820)},
 "ac-leak": {"ac-leak-ceiling.jpg": (1458, 820)},
 "appliance-leak": {"appliance-leak-shutoff.jpg": (1458, 820)},
}
SHOTS = os.path.join(ROOT, "qa", "shots", "fullres-batch6")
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
            bad.append(f"{s} overflow {r['overflow']}")
        for name, (w, h) in PAGES[s].items():
            got = r["imgs"].get(name)
            if not got or got["nw"] != w or got["nh"] != h or not got["complete"]:
                bad.append(f"{s} {name}: want {(w, h)} got {got}")
    print("FAILURES:", "; ".join(bad) if bad else "none")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
