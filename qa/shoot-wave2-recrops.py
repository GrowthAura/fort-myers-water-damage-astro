#!/usr/bin/env python3
"""Wave-2 recrop visual check: full-page @1440 + viewport @390 for the 4 recrop pages."""
from playwright.sync_api import sync_playwright
BASE = "http://127.0.0.1:8901"
PAGES = ["/ac-leak/", "/cape-coral/", "/floors/", "/how-it-works/"]
OUT = "qa/images/stage-people-fix-wave2/recrops"
with sync_playwright() as p:
    b = p.chromium.launch()
    for path in PAGES:
        slug = path.strip("/")
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        pg.goto(BASE + path, wait_until="networkidle")
        pg.evaluate("() => document.fonts.ready")
        pg.wait_for_timeout(400)
        pg.screenshot(path=f"{OUT}/{slug}-1440-full.png", full_page=True)
        pg.close()
        pg = b.new_page(viewport={"width": 390, "height": 844})
        pg.goto(BASE + path, wait_until="networkidle")
        pg.wait_for_timeout(400)
        pg.screenshot(path=f"{OUT}/{slug}-390-top.png")
        pg.close()
    b.close()
print("done")
