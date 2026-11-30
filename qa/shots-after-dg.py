#!/usr/bin/env python3
"""AFTER screenshots + measurements for design round D-H. Serves :8901 preview."""
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8901"
OUT = os.path.expanduser("~/workspace/fort-myers-astro/qa/design-after-dg")
os.makedirs(OUT, exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    # G after: water-removal hero, no eyebrow line
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE + "/water-removal/", wait_until="networkidle")
    pg.wait_for_timeout(800)
    print("eyebrow count:", pg.locator("p.eyebrow").count(),
          "| H1:", pg.locator("h1").count(),
          "| hero order:", pg.evaluate("""() => [...document.querySelector('.hero-inner > div').children].map(e => e.tagName + '.' + e.className).join(' | ')"""))
    pg.screenshot(path=f"{OUT}/g-water-removal-hero-1440.png")
    pg.close()
    pg = b.new_page(viewport={"width": 390, "height": 844})
    pg.goto(BASE + "/water-removal/", wait_until="networkidle")
    pg.wait_for_timeout(800)
    pg.screenshot(path=f"{OUT}/g-water-removal-hero-390.png")
    pg.close()
    # D/E after: about cards + table at 1440 and 390
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE + "/about/", wait_until="networkidle")
    pg.wait_for_timeout(800)
    print("about cards:", pg.locator(".group-card").count(),
          "| card links:", pg.locator(".group-card a").count(),
          "| areas table th:", pg.evaluate("() => [...document.querySelectorAll('table th')].map(t => t.textContent)"))
    pg.locator("p:has(> strong:text-is('What we do'))").scroll_into_view_if_needed()
    pg.wait_for_timeout(400)
    pg.screenshot(path=f"{OUT}/d-about-what-we-do-1440.png")
    pg.locator("h2:has-text('Areas We Serve')").scroll_into_view_if_needed()
    pg.wait_for_timeout(400)
    pg.screenshot(path=f"{OUT}/e-about-areas-table-1440.png")
    pg.close()
    pg = b.new_page(viewport={"width": 390, "height": 844})
    pg.goto(BASE + "/about/", wait_until="networkidle")
    pg.wait_for_timeout(800)
    pg.locator("p:has(> strong:text-is('What we do'))").scroll_into_view_if_needed()
    pg.wait_for_timeout(400)
    pg.screenshot(path=f"{OUT}/d-about-what-we-do-390.png")
    pg.close()
    # F/H after: headers at 1440, 768, 390, 320
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE + "/", wait_until="networkidle")
    pg.wait_for_timeout(800)
    pg.screenshot(path=f"{OUT}/h-header-desktop-1440.png")
    print("desktop nav items:", pg.evaluate("""() => [...document.querySelectorAll('.main-nav > ul > li')].map(li => li.textContent.trim().slice(0, 12)).join(' / ')"""))
    print("desktop nav drops:", pg.locator(".nav-drop").count(),
          "| mobile call btn visible @1440:", pg.locator(".header-call--mobile").is_visible())
    pg.close()
    for vw in (768, 390, 320):
        pg = b.new_page(viewport={"width": vw, "height": 844})
        pg.goto(BASE + "/", wait_until="networkidle")
        pg.wait_for_timeout(800)
        m = pg.evaluate("""() => {
          const q = s => { const el = document.querySelector(s); if (!el) return null; const r = el.getBoundingClientRect(); return {x: Math.round(r.x), w: Math.round(r.width), h: Math.round(r.height)}; };
          return {scrollW: document.documentElement.scrollWidth, vw: window.innerWidth,
                  brand: q('.brand'), btn: q('.header-call--mobile'), tog: q('.menu-toggle'),
                  btnVisible: !!document.querySelector('.header-call--mobile') && getComputedStyle(document.querySelector('.header-call--mobile')).display,
                  btnText: document.querySelector('.header-call--mobile') ? document.querySelector('.header-call--mobile').textContent.trim() : null,
                  btnHref: document.querySelector('.header-call--mobile') ? document.querySelector('.header-call--mobile').getAttribute('href') : null};
        }""")
        print(f"mobile header @{vw}:", m)
        pg.screenshot(path=f"{OUT}/f-header-mobile-{vw}.png")
        pg.click("#menu-toggle")
        pg.wait_for_timeout(400)
        print(f"mobile menu @{vw} Areas h3 link:", pg.evaluate("""() => { const h = [...document.querySelectorAll('.mobile-menu h3')].map(e => e.textContent.trim()); const areasUl = document.querySelector('.mobile-menu h3 a[href="/areas/"]') ? 'Areas-link present' : 'MISSING'; return h.join(' / ') + ' | ' + areasUl; }"""))
        pg.screenshot(path=f"{OUT}/h-mobile-menu-{vw}.png")
        pg.close()
    b.close()
print("done", OUT)
