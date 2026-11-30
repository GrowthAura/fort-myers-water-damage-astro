#!/usr/bin/env python3
"""BEFORE screenshots for design round D-H: G line identification (water-removal
hero), D/E about sections, F/H mobile+desktop header. Serves :8901 preview."""
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8901"
OUT = os.path.expanduser("~/workspace/fort-myers-astro/qa/design-before-dg")
os.makedirs(OUT, exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    # G: water-removal hero desktop + mobile (line between breadcrumb and H1)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE + "/water-removal/", wait_until="networkidle")
    pg.wait_for_timeout(800)
    pg.screenshot(path=f"{OUT}/g-water-removal-hero-1440.png")
    print("hero eyebrow text:", pg.locator("p.eyebrow").inner_text())
    print("hero order:", pg.evaluate("""() => {
      const kids = [...document.querySelector('.hero-inner > div').children].map(e => e.tagName + '.' + e.className);
      return kids.join(' | ');
    }"""))
    pg.close()
    pg = b.new_page(viewport={"width": 390, "height": 844})
    pg.goto(BASE + "/water-removal/", wait_until="networkidle")
    pg.wait_for_timeout(800)
    pg.screenshot(path=f"{OUT}/g-water-removal-hero-390.png")
    pg.close()
    # D/E: about page sections at 1440
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE + "/about/", wait_until="networkidle")
    pg.wait_for_timeout(800)
    pg.screenshot(path=f"{OUT}/de-about-hero-1440.png")
    pg.locator("p:has(> strong:text-is('What we do'))").scroll_into_view_if_needed()
    pg.wait_for_timeout(400)
    pg.screenshot(path=f"{OUT}/d-about-what-we-do-1440.png")
    pg.locator("h2:has-text('Areas We Serve')").scroll_into_view_if_needed()
    pg.wait_for_timeout(400)
    pg.screenshot(path=f"{OUT}/e-about-areas-table-1440.png")
    pg.close()
    # F/H: headers
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE + "/", wait_until="networkidle")
    pg.wait_for_timeout(800)
    pg.screenshot(path=f"{OUT}/h-header-desktop-1440.png")
    print("desktop nav:", pg.evaluate("""() => {
      const nav = document.querySelector('.main-nav ul');
      return [...nav.children].map(li => li.textContent.trim().slice(0, 20)).join(' / ');
    }"""))
    pg.close()
    for vw in (390, 320):
        pg = b.new_page(viewport={"width": vw, "height": 844})
        pg.goto(BASE + "/", wait_until="networkidle")
        pg.wait_for_timeout(800)
        pg.screenshot(path=f"{OUT}/f-header-mobile-{vw}.png")
        print(f"mobile {vw}:", pg.evaluate("""() => {
          const brand = document.querySelector('.brand').getBoundingClientRect();
          const tog = document.querySelector('.menu-toggle').getBoundingClientRect();
          const inner = document.querySelector('.header-inner').getBoundingClientRect();
          const cs = getComputedStyle(document.querySelector('.brand-name'));
          return {brandW: Math.round(brand.width), brandH: Math.round(brand.height),
                  toggleX: Math.round(tog.x), toggleW: Math.round(tog.width),
                  innerW: Math.round(inner.width), brandNamePx: cs.fontSize,
                  subHidden: getComputedStyle(document.querySelector('.brand-sub')).display};
        }"""))
        # mobile menu open shot (H before: Areas list of 7)
        pg.click("#menu-toggle")
        pg.wait_for_timeout(400)
        pg.screenshot(path=f"{OUT}/h-mobile-menu-{vw}.png")
        pg.close()
    b.close()
print("done", OUT)
