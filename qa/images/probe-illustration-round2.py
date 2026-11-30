#!/usr/bin/env python3
"""Illustration round-2 probe: serve dist/ on :8942, then for each of the 5
changed pages check overflow (scrollWidth == viewport at 1440/390/320), the
illustration loads with its installed natural size, and shoot desktop
full-page + mobile-390 into qa/shots/illustration-round2/. Server started by
hand (nohup, PID file) and killed by verified PID after (PID files have held
stale PIDs in batches 7-9 - confirm with `ss` first). Run with the Arizona venv
python (Playwright bundled Chromium; never pass
executable_path='/opt/meta-chromium/chrome').
"""
import os
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8942
SHOTS = os.path.join(ROOT, "qa", "shots", "illustration-round2")
os.makedirs(SHOTS, exist_ok=True)

PAGES = {
 "about": ("about-work.jpg", 1200, 650,
           "Two workers in a basement room with an orange wet vacuum and a green dehumidifier and flood cut baseboards"),
 "cast-iron-pipe": ("cast-iron-pipe-cleanup.jpg", 1200, 650,
           "A technician carrying flood cut drywall past exposed studs with a dehumidifier and a wet vacuum"),
 "flood-cleanup": ("flood-cleanup-drying.jpg", 1200, 650,
           "Two workers in a flood cut room with a hose, a wet vacuum and a dehumidifier"),
 "vacant-home": ("vacant-home-drying.jpg", 1200, 650,
           "A flood cut room with exposed studs, a worker crouching and a wet vacuum and a dehumidifier"),
 "privacy-policy": ("privacy-policy-sharing.jpg", 1280, 720,
           "Two technicians working together at an electrical panel in an apartment building"),
}

def main():
    failures = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for slug, (fname, tw, th, alt) in PAGES.items():
            url = f"http://127.0.0.1:{PORT}/{slug}/"
            for w in (1440, 390, 320):
                pg = b.new_page(viewport={"width": w, "height": 900})
                pg.goto(url, wait_until="networkidle")
                pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                pg.wait_for_timeout(1200)
                pg.evaluate("window.scrollTo(0, 0)")
                pg.wait_for_timeout(400)
                sw = pg.evaluate("document.documentElement.scrollWidth")
                print(f"{slug} overflow @{w}: scrollWidth {sw} {'OK' if sw == w else 'FAIL'}")
                if sw != w:
                    failures.append(f"{slug} overflow at {w}: scrollWidth {sw}")
                if w == 1440:
                    got = pg.evaluate("""(fn) => {
                        const img = document.querySelector('img[src*="' + fn + '"]');
                        return img ? {nw: img.naturalWidth, nh: img.naturalHeight,
                                      cw: img.clientWidth, ch: img.clientHeight,
                                      alt: img.getAttribute('alt')} : null;
                    }""", fname)
                    print(f"{slug} {fname} img:", got)
                    if not got or (got["nw"], got["nh"]) != (tw, th):
                        failures.append(f"{slug} {fname} natural size wrong: {got}")
                    if got and got["alt"] != alt:
                        failures.append(f"{slug} {fname} alt wrong: {got['alt']}")
                    pg.screenshot(path=os.path.join(SHOTS, f"{slug}-desktop.png"), full_page=True)
                if w == 390:
                    pg.screenshot(path=os.path.join(SHOTS, f"{slug}-mobile-390.png"), full_page=True)
                pg.close()
        b.close()
    print("FAILURES:", failures if failures else "none")
    raise SystemExit(1 if failures else 0)

if __name__ == "__main__":
    main()
