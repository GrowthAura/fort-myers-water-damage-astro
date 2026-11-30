#!/usr/bin/env python3
"""After-fix probe: breadcrumb zone, footer height, pills @500x700, favicon render,
lede tel underline (computed styles), intro-CTA 34/34 DOM audit. Serves dist/ on :8932."""
import json, os, re, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
SHOTS = os.path.join(ROOT, "qa", "shots", "live-fixes")
os.makedirs(SHOTS, exist_ok=True)
PORT = 8932

srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)],
                       cwd=DIST, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
with open("/tmp/probe8932.pid", "w") as f:
    f.write(str(srv.pid))
time.sleep(1.5)
BASE = f"http://127.0.0.1:{PORT}"

# --- intro-CTA 34/34 DOM audit over dist (no browser needed) ---
hero_ok, intro_pages, no_intro = [], [], []
for name in sorted(os.listdir(DIST)):
    p = os.path.join(DIST, name, "index.html")
    if not os.path.isfile(p):
        continue
    raw = open(p, encoding="utf-8").read()
    has_hero = '<div class="hero-cta">' in raw
    has_intro = 'intro-cta' in raw
    if has_hero:
        hero_ok.append(name)
    if has_intro:
        intro_pages.append(name)
    else:
        no_intro.append(name)
print(f"INTRO-AUDIT: hero-cta on {len(hero_ok)}/34; intro-cta on {len(intro_pages)} pages: {intro_pages}")
print(f"INTRO-AUDIT: no intro-cta (single-para intro, hero-cta satisfies rule): {no_intro}")
# every page's H1 digit check
bad_h1 = []
for name in sorted(os.listdir(DIST)):
    p = os.path.join(DIST, name, "index.html")
    if not os.path.isfile(p):
        continue
    raw = open(p, encoding="utf-8").read()
    m = re.search(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    if m and re.search(r"\d", re.sub(r"<[^>]+>", "", m.group(1))):
        bad_h1.append((name, re.sub(r"<[^>]+>", "", m.group(1)).strip()))
print("H1-DIGITS:", bad_h1 if bad_h1 else "0 H1s contain digits (34/34 clean)")

with sync_playwright() as p:
    b = p.chromium.launch()
    # --- breadcrumb zone: cabinets + home @1440 ---
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE + "/cabinets/", wait_until="networkidle"); pg.wait_for_timeout(500)
    pg.screenshot(path=os.path.join(SHOTS, "cabinets-hero-top-1440-after.png"),
                  clip={"x": 0, "y": 0, "width": 1440, "height": 560})
    # eyebrow bar gone? computed ::before content
    eb = pg.evaluate("""() => {
      const el = document.querySelector('.eyebrow');
      const cs = getComputedStyle(el, '::before');
      return {content: cs.content, display: cs.display, width: cs.width};
    }""")
    print("EYEBROW-BEFORE cabinets:", json.dumps(eb))
    pg.goto(BASE + "/", wait_until="networkidle"); pg.wait_for_timeout(500)
    eb2 = pg.evaluate("""() => {
      const el = document.querySelector('.eyebrow');
      const cs = getComputedStyle(el, '::before');
      return {content: cs.content, display: cs.display, width: cs.width};
    }""")
    print("EYEBROW-BEFORE home:", json.dumps(eb2))
    pg.screenshot(path=os.path.join(SHOTS, "home-hero-top-1440-after.png"),
                  clip={"x": 0, "y": 0, "width": 1440, "height": 560})
    # --- footer height @1440 ---
    fh = pg.evaluate("""() => {
      const f = document.querySelector('.site-footer');
      const svc = document.querySelector('.footer-inner > div:nth-child(2) ul');
      return {footerH: Math.round(f.getBoundingClientRect().height),
              servicesColH: Math.round(svc.getBoundingClientRect().height),
              columns: getComputedStyle(svc).columnCount,
              servicesLinks: svc.querySelectorAll('a').length};
    }""")
    print("FOOTER-1440-after:", json.dumps(fh))
    pg.evaluate("document.querySelector('.site-footer').scrollIntoView()")
    pg.wait_for_timeout(400)
    pg.screenshot(path=os.path.join(SHOTS, "home-footer-1440-after.png"))
    # --- tel underline computed styles (home lede vs contact table) ---
    lede = pg.evaluate("""() => {
      const a = document.querySelector('.lede a[href^="tel:"]');
      const cs = getComputedStyle(a);
      return {decoration: cs.textDecorationLine, color: cs.color};
    }""")
    print("LEDE-TEL:", json.dumps(lede))
    pg.goto(BASE + "/contact/", wait_until="networkidle"); pg.wait_for_timeout(500)
    tel = pg.evaluate("""() => {
      const out = {};
      const lede = document.querySelector('.lede a[href^="tel:"]');
      out.ledeTel = lede ? getComputedStyle(lede).textDecorationLine : null;
      const td = document.querySelector('td a[href^="tel:"]');
      out.tableTel = td ? getComputedStyle(td).textDecorationLine : null;
      return out;
    }""")
    print("CONTACT-TEL:", json.dumps(tel))
    pg.close()
    # --- pills @500x700 (the overlap viewport) ---
    pg = b.new_page(viewport={"width": 500, "height": 700})
    pg.goto(BASE + "/", wait_until="networkidle"); pg.wait_for_timeout(700)
    def pill_state():
        return pg.evaluate("""() => {
          const f = document.querySelector('.float-call');
          const r = f.getBoundingClientRect();
          const hero = document.querySelector('.hero-cta .btn-call').getBoundingClientRect();
          return {hidden: f.classList.contains('float-call--hidden'),
                  display: getComputedStyle(f).display,
                  floatBox: {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)},
                  heroCtaBox: {x: Math.round(hero.x), y: Math.round(hero.y), w: Math.round(hero.width), h: Math.round(hero.height)}};
        }""")
    print("PILLS-500x700-load:", json.dumps(pill_state()))
    pg.screenshot(path=os.path.join(SHOTS, "home-500x700-load.png"))
    pg.evaluate("window.scrollTo(0, 1400)")
    pg.wait_for_timeout(700)
    print("PILLS-500x700-scrolled1400:", json.dumps(pill_state()))
    pg.screenshot(path=os.path.join(SHOTS, "home-500x700-scrolled.png"))
    pg.close()
    # --- cabinets @390 hero (white strip gone?) + favicon render ---
    pg = b.new_page(viewport={"width": 390, "height": 844})
    pg.goto(BASE + "/cabinets/", wait_until="networkidle"); pg.wait_for_timeout(500)
    pg.screenshot(path=os.path.join(SHOTS, "cabinets-hero-top-390-after.png"),
                  clip={"x": 0, "y": 0, "width": 390, "height": 700})
    pg.close()
    pg = b.new_page(viewport={"width": 400, "height": 300})
    pg.goto(BASE + "/", wait_until="networkidle"); pg.wait_for_timeout(300)
    pg.set_content("""<html><body style="margin:0;background:#888;display:flex;gap:24px;align-items:center;padding:24px">
      <img src="/favicon.svg" width="16" height="16"><img src="/favicon.svg" width="32" height="32">
      <img src="/favicon.svg" width="48" height="48"><img src="/favicon.svg" width="64" height="64"></body></html>""")
    pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(SHOTS, "favicon-sizes.png"))
    pg.close()
    b.close()
print("SHOTS in", SHOTS)
