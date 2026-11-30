#!/usr/bin/env python3
"""Batch-4 probe: serve dist/ on :8934, then for the 7 changed pages check
overflow (scrollWidth == viewport at 1440/390/320), hero img loads with
its installed natural size, and shoot desktop full-page + mobile-390 top
into qa/shots/fullres-batch4/. Server started by hand (nohup, PID file)
and killed by PID after. Run with the Arizona venv python (Playwright
bundled Chromium; never pass executable_path='/opt/meta-chromium/chrome').
"""
import json, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8934
PAGES = {
 "fort-myers-beach": (1000, 750),
 "how-it-works": (1035, 776),
 "mobile-home": (1027, 770),
 "north-fort-myers": (1035, 776),
 "privacy-policy": (1027, 770),
 "sewage-cleanup": (1027, 770),
 "water-heater-leak": (1027, 770),
}
SHOTS = os.path.join(ROOT, "qa", "shots", "fullres-batch4")
os.makedirs(SHOTS, exist_ok=True)

def main():
    results = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for slug, want in PAGES.items():
            url = f"http://127.0.0.1:{PORT}/{slug}/"
            rec = {"url": url, "overflow": {}, "hero": None}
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
                    hero = pg.evaluate("""() => {
                        const img = document.querySelector('img[src*="-hero.jpg"]');
                        return img ? {src: img.getAttribute('src'), nw: img.naturalWidth,
                                      nh: img.naturalHeight, complete: img.complete} : null;
                    }""")
                    rec["hero"] = hero
                    pg.screenshot(path=os.path.join(SHOTS, f"{slug}-desktop.png"), full_page=True)
                if w == 390:
                    pg.screenshot(path=os.path.join(SHOTS, f"{slug}-mobile390.png"))
                pg.close()
            results[slug] = rec
            print(slug, json.dumps(rec))
        b.close()
    bad = [s for s, r in results.items()
           if not all(r["overflow"].values()) or not r["hero"]
           or (r["hero"]["nw"], r["hero"]["nh"]) != PAGES[s]]
    print("FAILURES:", bad if bad else "none")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
