#!/usr/bin/env python3
"""A-to-Z fix verification shots: menu open @390/320 (M1 + m6), slab-leak
figure (P1), lehigh-acres figure (m3), home map link colour (m2).
Run with the Arizona venv python against the :8901 preview of the fixed build.
"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8901"
OUT = "qa/a2z-fix-shots"

results = {}


def check_menu(page, width, name):
    page.set_viewport_size({"width": width, "height": 844})
    page.goto(BASE + "/", wait_until="networkidle")
    page.click("#menu-toggle")
    page.wait_for_timeout(400)
    expanded = page.get_attribute("#menu-toggle", "aria-expanded")
    label = page.get_attribute("#menu-toggle", "aria-label")
    pill = page.eval_on_selector(
        ".float-call", "el => ({display: getComputedStyle(el).display, "
        "rect: JSON.stringify(el.getBoundingClientRect())})")
    link = page.eval_on_selector(
        "a[href='/how-it-works/']",
        "el => { const r = el.getBoundingClientRect(); const cx = r.left + r.width/2; "
        "const cy = r.top + r.height/2; const top = document.elementFromPoint(cx, cy); "
        "return {rect: JSON.stringify(r), coveredBy: top ? (top.className || top.tagName) : null}; }")
    page.screenshot(path=f"{OUT}/{name}.png")
    results[name] = {"aria-expanded": expanded, "aria-label": label,
                     "pill": pill, "how-it-works": link}
    print(f"{name}: expanded={expanded} label={label} pill_display={pill['display']} "
          f"how-it-works coveredBy={link['coveredBy']}")


def main():
    import os
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        page = browser.new_page()
        # M1 + m6: open menu at 390 and 320
        check_menu(page, 390, "menu-open-home-390")
        check_menu(page, 320, "menu-open-home-320")
        # m2: map link computed colour on home @1440
        page.set_viewport_size({"width": 1440, "height": 900})
        page.goto(BASE + "/", wait_until="networkidle")
        col = page.eval_on_selector(
            ".map-link", "el => getComputedStyle(el).color")
        page.eval_on_selector(".map-link", "el => el.scrollIntoView({block: 'center'})")
        page.wait_for_timeout(300)
        page.screenshot(path=f"{OUT}/home-map-link-1440.png")
        results["map-link"] = {"computed_color": col}
        print(f"map-link computed color: {col}")
        # P1: slab-leak figure @1440
        page.goto(BASE + "/slab-leak/", wait_until="networkidle")
        page.eval_on_selector("img[src='/images/slab-leak-signs.jpg']",
                              "el => el.scrollIntoView({block: 'center'})")
        page.wait_for_timeout(300)
        page.screenshot(path=f"{OUT}/slab-leak-figure-1440.png")
        # m3: lehigh-acres figure @1440
        page.goto(BASE + "/lehigh-acres/", wait_until="networkidle")
        page.eval_on_selector("img[src='/images/lehigh-acres-well.jpg']",
                              "el => el.scrollIntoView({block: 'center'})")
        page.wait_for_timeout(300)
        page.screenshot(path=f"{OUT}/lehigh-acres-figure-1440.png")
        browser.close()
    with open(f"{OUT}/results.json", "w") as fh:
        json.dump(results, fh, indent=2)
    print("done")


main()
