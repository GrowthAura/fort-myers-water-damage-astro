#!/usr/bin/env python3
"""Layout round: screenshots + behaviour checks on the :8901 preview.
Run: ~/workspace/arizona-slab-leak-cleanup/qa/batch5/venv/bin/python qa/shoot-layout.py
Shots land in qa/layout-shots/. Prints geometry + sticky + mobile-menu checks.
"""
import os
from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8901'
OUT = 'qa/layout-shots'
os.makedirs(OUT, exist_ok=True)

def section(page, h2frag):
    return page.locator('section.section', has_text=h2frag).first

def shot(page, loc, name):
    loc.scroll_into_view_if_needed()
    page.wait_for_timeout(400)
    loc.screenshot(path=f'{OUT}/{name}')
    print('shot', name)

with sync_playwright() as p:
    b = p.chromium.launch()
    # ---- desktop 1440 ----
    pg = b.new_page(viewport={'width': 1440, 'height': 900})
    pg.goto(BASE + '/', wait_until='networkidle')
    pg.evaluate("() => document.fonts.ready")
    hdr = pg.evaluate("() => Math.round(document.querySelector('.site-header').getBoundingClientRect().height)")
    print('header height @1440:', hdr)
    h1lines = pg.evaluate("""() => { const h1=document.querySelector('.hero h1');
      const r=document.createRange(); r.selectNodeContents(h1);
      return [...new Set([...r.getClientRects()].map(x=>Math.round(x.top)))].length; }""")
    print('home H1 lines @1440:', h1lines)
    pg.locator('.hero').screenshot(path=f'{OUT}/home-hero-1440.png')
    print('shot home-hero-1440.png')
    shot(pg, section(pg, 'Who handles water damage'), 'home-who-handles-1440.png')
    shot(pg, section(pg, 'Hurricanes, flood zones'), 'home-hurricanes-1440.png')
    # split geometry on Who-handles
    geo = pg.evaluate("""() => { const s=document.querySelector('.split');
      const t=s.querySelector('.split-text').getBoundingClientRect();
      const f=s.querySelector('.figure').getBoundingClientRect();
      return {textL:Math.round(t.left), textR:Math.round(t.right), figL:Math.round(f.left), figR:Math.round(f.right),
              figW:Math.round(f.width), textW:Math.round(t.width)}; }""")
    print('who-handles split geometry:', geo)
    pg.goto(BASE + '/water-removal/', wait_until='networkidle')
    shot(pg, section(pg, 'What equipment is used'), 'water-removal-equipment-1440.png')
    pg.goto(BASE + '/water-heater-leak/', wait_until='networkidle')
    shot(pg, section(pg, 'How a Water Heater Leak Is Dried'), 'water-heater-drying-1440.png')
    pg.goto(BASE + '/about/', wait_until='networkidle')
    shot(pg, section(pg, 'Who Handles Water Damage in Fort Myers and Lee'), 'about-who-handles-1440.png')
    pg.goto(BASE + '/cape-coral/', wait_until='networkidle')
    shot(pg, section(pg, 'ZIP Codes and Parts of the Cape'), 'cape-zip-1440.png')
    # sticky test: bonita Imperial River (long B text column)
    pg.goto(BASE + '/bonita-springs/', wait_until='networkidle')
    sec = section(pg, 'Imperial River Flooding')
    sec.scroll_into_view_if_needed()
    pg.wait_for_timeout(400)
    # scroll the page so the section top is 300px above the viewport top
    pg.evaluate("""() => { const s=document.querySelector('section.section:has(h2)');
      window.scrollTo(0, window.scrollY + 600); }""")
    pg.wait_for_timeout(400)
    st = pg.evaluate("""() => { const s=[...document.querySelectorAll('section.section')].find(x=>x.textContent.includes('Imperial River Flooding'));
      const f=s.querySelector('.figure').getBoundingClientRect();
      const t=s.querySelector('.split-text').getBoundingClientRect();
      const cs=getComputedStyle(s.querySelector('.figure'));
      return {figTop:Math.round(f.top), figBottom:Math.round(f.bottom), textTop:Math.round(t.top),
              textBottom:Math.round(t.bottom), position:cs.position, stickyTop:cs.top}; }""")
    print('sticky check (bonita river, scrolled +600):', st)
    shot(pg, sec, 'bonita-river-1440.png')
    # homepage full page @1440
    pg.goto(BASE + '/', wait_until='networkidle')
    pg.screenshot(path=f'{OUT}/home-full-1440.png', full_page=True)
    print('shot home-full-1440.png')
    pg.close()
    # ---- mobile 390 ----
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    pg.goto(BASE + '/', wait_until='networkidle')
    shot(pg, section(pg, 'Who handles water damage'), 'home-who-handles-390.png')
    shot(pg, section(pg, 'Hurricanes, flood zones'), 'home-hurricanes-390.png')
    # mobile menu + M1 pill check
    pg.goto(BASE + '/', wait_until='networkidle')
    pg.locator('.menu-toggle').click()
    pg.wait_for_timeout(500)
    m = pg.evaluate("""() => { const pill=document.querySelector('.float-call');
      const cs=getComputedStyle(pill);
      const vis=[...document.querySelectorAll('.mobile-menu a, .mobile-nav a')].some(a=>a.textContent.includes('How It Works') && a.getBoundingClientRect().height>0);
      return {pillDisplay:cs.display, howItWorksVisible:vis, expanded:document.querySelector('.menu-toggle').getAttribute('aria-expanded')}; }""")
    print('mobile menu check:', m)
    pg.locator('.site-header').screenshot(path=f'{OUT}/menu-open-390.png')
    print('shot menu-open-390.png')
    pg.goto(BASE + '/drying/', wait_until='networkidle')
    shot(pg, section(pg, 'What equipment dries'), 'drying-equipment-390.png')
    pg.close()
    b.close()
print('done')
