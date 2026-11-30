#!/usr/bin/env python3
"""Illustration probe: serve dist/ on :8941, then for /areas/ check overflow
(scrollWidth == viewport at 1440/390/320), the areas-permits figure loads
with its installed natural size (1280x720), and shoot desktop full-page +
mobile-390 into qa/shots/illustration-areas-permits/. Server started by hand
(nohup, PID file) and killed by verified PID after (PID files have held
stale PIDs in batches 7-9 - confirm with `ss` first). Run with the Arizona venv
python (Playwright bundled Chromium; never pass
executable_path='/opt/meta-chromium/chrome').
"""
import os
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8941
SHOTS = os.path.join(ROOT, "qa", "shots", "illustration-areas-permits")
os.makedirs(SHOTS, exist_ok=True)

def main():
    failures = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        url = f"http://127.0.0.1:{PORT}/areas/"
        for w in (1440, 390, 320):
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto(url, wait_until="networkidle")
            pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            pg.wait_for_timeout(1200)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(400)
            sw = pg.evaluate("document.documentElement.scrollWidth")
            print(f"areas overflow @{w}: scrollWidth {sw} {'OK' if sw == w else 'FAIL'}")
            if sw != w:
                failures.append(f"areas overflow at {w}: scrollWidth {sw}")
            if w == 1440:
                got = pg.evaluate("""() => {
                    const img = document.querySelector('img[src*="areas-permits.jpg"]');
                    return img ? {nw: img.naturalWidth, nh: img.naturalHeight,
                                  cw: img.clientWidth, ch: img.clientHeight,
                                  alt: img.getAttribute('alt')} : null;
                }""")
                print("areas-permits img:", got)
                if not got or (got["nw"], got["nh"]) != (1280, 720):
                    failures.append(f"areas-permits natural size wrong: {got}")
                if got and got["alt"] != "A green restoration truck on a flooded residential street":
                    failures.append(f"areas-permits alt wrong: {got['alt']}")
                pg.screenshot(path=os.path.join(SHOTS, "areas-desktop.png"), full_page=True)
            if w == 390:
                pg.screenshot(path=os.path.join(SHOTS, "areas-mobile-390.png"), full_page=True)
            pg.close()
        b.close()
    print("FAILURES:", failures if failures else "none")
    raise SystemExit(1 if failures else 0)

if __name__ == "__main__":
    main()
