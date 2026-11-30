#!/usr/bin/env python3
"""Illustration round-3 probe: serve dist/ on :8943, then check the
bonita-springs page for overflow (scrollWidth == viewport at 1440/390/320),
the illustration loads with its installed natural size, and shoot desktop
full-page + mobile-390 into qa/shots/illustration-round3/. Server started by
hand (nohup, PID file) and killed by verified PID after (PID files have held
stale PIDs in batches 7-9 - confirm with `ss` first). Run with the Arizona venv
python (Playwright bundled Chromium; never pass
executable_path='/opt/meta-chromium/chrome').
"""
import os
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = 8943
SHOTS = os.path.join(ROOT, "qa", "shots", "illustration-round3")
os.makedirs(SHOTS, exist_ok=True)

SLUG = "bonita-springs"
FNAME = "bonita-springs-river.jpg"
TW, TH = 1200, 866
ALT = "A woman in waders photographing a flooded street with blue dumpsters floating"

def main():
    failures = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        url = f"http://127.0.0.1:{PORT}/{SLUG}/"
        for w in (1440, 390, 320):
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto(url, wait_until="networkidle")
            pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            pg.wait_for_timeout(1200)
            pg.evaluate("window.scrollTo(0, 0)")
            pg.wait_for_timeout(400)
            sw = pg.evaluate("document.documentElement.scrollWidth")
            print(f"{SLUG} overflow @{w}: scrollWidth {sw} {'OK' if sw == w else 'FAIL'}")
            if sw != w:
                failures.append(f"{SLUG} overflow at {w}: scrollWidth {sw}")
            if w == 1440:
                got = pg.evaluate("""(fn) => {
                    const img = document.querySelector('img[src*="' + fn + '"]');
                    return img ? {nw: img.naturalWidth, nh: img.naturalHeight,
                                  cw: img.clientWidth, ch: img.clientHeight,
                                  alt: img.getAttribute('alt')} : null;
                }""", FNAME)
                print(f"{SLUG} {FNAME} img:", got)
                if not got or (got["nw"], got["nh"]) != (TW, TH):
                    failures.append(f"{SLUG} {FNAME} natural size wrong: {got}")
                if got and got["alt"] != ALT:
                    failures.append(f"{SLUG} {FNAME} alt wrong: {got['alt']}")
                pg.screenshot(path=os.path.join(SHOTS, f"{SLUG}-desktop.png"), full_page=True)
            if w == 390:
                pg.screenshot(path=os.path.join(SHOTS, f"{SLUG}-mobile-390.png"), full_page=True)
            pg.close()
        b.close()
    print("FAILURES:", failures if failures else "none")
    raise SystemExit(1 if failures else 0)

if __name__ == "__main__":
    main()
