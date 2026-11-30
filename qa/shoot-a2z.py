#!/usr/bin/env python3
"""A-to-Z QA shoot: full-page screenshots 1440 + 390 for all 34 pages,
footer-zone shots, overflow measurements at 1440/390/320/500, and a zoomed
lede-phone crop (paragraph-tel underline check). Serves dist/ on a
throwaway port; server killed by PID at the end.
"""
import json, os, subprocess, sys, time, signal

ROOT = os.path.dirname(os.path.abspath(__file__)) + "/.."
os.chdir(ROOT)
OUT = "qa/shots/a2z"
os.makedirs(OUT, exist_ok=True)
os.makedirs("qa/tmp-chrome", exist_ok=True)

PAGES = [
    ("home", "/"), ("water-removal", "/water-removal/"), ("drying", "/drying/"),
    ("sewage-cleanup", "/sewage-cleanup/"), ("burst-pipe", "/burst-pipe/"),
    ("flood-cleanup", "/flood-cleanup/"), ("slab-leak", "/slab-leak/"),
    ("ac-leak", "/ac-leak/"), ("ceiling-leak", "/ceiling-leak/"),
    ("water-heater-leak", "/water-heater-leak/"), ("appliance-leak", "/appliance-leak/"),
    ("cast-iron-pipe", "/cast-iron-pipe/"), ("condo-leak", "/condo-leak/"),
    ("mobile-home", "/mobile-home/"), ("vacant-home", "/vacant-home/"),
    ("commercial", "/commercial/"), ("cabinets", "/cabinets/"), ("floors", "/floors/"),
    ("about", "/about/"), ("contact", "/contact/"), ("areas", "/areas/"),
    ("cape-coral", "/cape-coral/"), ("lehigh-acres", "/lehigh-acres/"),
    ("north-fort-myers", "/north-fort-myers/"), ("fort-myers-beach", "/fort-myers-beach/"),
    ("estero", "/estero/"), ("bonita-springs", "/bonita-springs/"),
    ("how-it-works", "/how-it-works/"), ("cost", "/cost/"),
    ("insurance", "/insurance/"), ("first-hour-checklist", "/first-hour-checklist/"),
    ("privacy-policy", "/privacy-policy/"), ("terms", "/terms/"),
    ("disclaimer", "/disclaimer/"),
]
PORT = 8971
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", "dist"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("server pid", srv.pid)
time.sleep(1.5)

from playwright.sync_api import sync_playwright

results = {}
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        for slug, path in PAGES:
            url = f"http://127.0.0.1:{PORT}{path}"
            # --- desktop 1440 full page ---
            page = browser.new_page(viewport={"width": 1440, "height": 900})
            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(600)
            page.screenshot(path=f"{OUT}/{slug}-1440.png", full_page=True)
            m1440 = page.evaluate("""() => ({
                scrollW: document.documentElement.scrollWidth,
                innerW: window.innerWidth,
                h1: [...document.querySelectorAll('h1')].map(h => h.innerText),
                h1digits: [...document.querySelectorAll('h1')].some(h => /\\d/.test(h.innerText)),
                footerH: document.querySelector('footer') ? document.querySelector('footer').offsetHeight : null,
                floatCalls: document.querySelectorAll('.float-call').length,
                telInP: [...document.querySelectorAll('p a[href^="tel:"]')].map(a => getComputedStyle(a).textDecorationLine),
                imgsBroken: [...document.querySelectorAll('img')].filter(i => !i.complete || i.naturalWidth === 0).length,
                imgsTotal: document.querySelectorAll('img').length,
                faqOpen: [...document.querySelectorAll('.faq-item p')].filter(e => getComputedStyle(e).display !== 'none').length,
                faqTotal: document.querySelectorAll('.faq-item').length
            })""")
            # footer zone shot (scroll to bottom first)
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(400)
            page.screenshot(path=f"{OUT}/{slug}-footer-1440.png")
            # lede phone zoom crop (home only)
            if slug == "home":
                el = page.query_selector("p.lede a[href^='tel:']")
                if el:
                    el.screenshot(path=f"{OUT}/home-lede-phone-zoom.png")
            page.close()
            # --- mobile 390 full page ---
            page = browser.new_page(viewport={"width": 390, "height": 844})
            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(600)
            page.screenshot(path=f"{OUT}/{slug}-390.png", full_page=True)
            m390 = page.evaluate("""() => ({
                scrollW: document.documentElement.scrollWidth,
                innerW: window.innerWidth,
                floatCalls: document.querySelectorAll('.float-call').length
            })""")
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(400)
            page.screenshot(path=f"{OUT}/{slug}-footer-390.png")
            page.close()
            # --- 320 + 500 overflow spot checks ---
            ov = {}
            for w in (320, 500):
                pg = browser.new_page(viewport={"width": w, "height": 800})
                pg.goto(url, wait_until="networkidle", timeout=30000)
                pg.wait_for_timeout(400)
                ov[w] = pg.evaluate("() => ({scrollW: document.documentElement.scrollWidth, innerW: window.innerWidth})")
                pg.close()
            results[slug] = {"d1440": m1440, "m390": m390, "overflow": ov}
            print(f"{slug}: 1440 scrollW={m1440['scrollW']} footerH={m1440['footerH']} h1digits={m1440['h1digits']} imgs {m1440['imgsTotal']-m1440['imgsBroken']}/{m1440['imgsTotal']} faq {m1440['faqOpen']}/{m1440['faqTotal']} | 390 scrollW={m390['scrollW']} | 320 scrollW={ov[320]['scrollW']} 500 scrollW={ov[500]['scrollW']}")
        browser.close()
finally:
    srv.send_signal(signal.SIGTERM)
    srv.wait(timeout=10)
    print("server killed pid", srv.pid)

json.dump(results, open("qa/shots/a2z/measurements.json", "w"), indent=1)
print("DONE — measurements in qa/shots/a2z/measurements.json")
