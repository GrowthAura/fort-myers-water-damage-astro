#!/usr/bin/env python3
"""Drying verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-drying.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.

Source: paste-drying-2026-12-15.md (owner paste, replaces the previous page).
Chrome exclusions (documented, exact): the paste's first line
"301 redirects: ..." is an instruction note and is NOT rendered; the
Title/Meta lines are head metadata, gated separately below; paste labels
(H1:/H2:/H3:/Trust strip:) are structure markers, not copy; each
"Button: Call 239-356-3708" renders as a number-only call button
(standing rule), so the word "Call" is dropped twice.
COST DELETION ALLOWANCE (owner order 2026-12-15): the entire H2
"What does structural drying cost?" section of the paste (heading + both
paragraphs, incl. the $3 to $7.50 per-square-foot figures) is deleted and
its tokens are subtracted from expected below, extracted from the paste
programmatically. Rendered chrome added to expected: breadcrumb ("Home" +
current-page H1 label) and the hero badge ("Answered 24/7 Call
239-356-3708"). With those, the word multiset must match EXACTLY
(inserted = removed = {}).
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

import re
ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-drying-2026-12-15.md'
DIST = f'{ROOT}/dist/drying/index.html'
TITLE = 'Water Mitigation & Structural Drying in Fort Myers, FL'
META = 'Water mitigation in Fort Myers: walls, slab, floors and cabinets dried to measured readings, logged daily. Call 239-356-3708, 24/7.'
H1 = 'Water Mitigation and Structural Drying in Fort Myers, FL'
failures = []

def check(name, ok, detail=''):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        failures.append(name)

def tokens(text):
    text = H.unescape(text)
    text = text.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    text = text.replace('\u00b7', ' ').replace('\u2022', ' ').replace('\u203a', ' ')
    text = text.lower()
    out = []
    for t in text.split():
        t = t.strip('.,;:!?()[]{}"\'')
        if t:
            out.append(t)
    return out

# ---------- expected words from paste ----------
paste = open(PASTE, encoding='utf-8').read()
check('paste Title line exact', f'Title: {TITLE}' in paste)
check('paste Meta line exact', f'Meta Description: {META}' in paste)
check('paste H1 line exact', f'H1: {H1}' in paste)
assert paste.startswith('301 redirects:'), 'paste first line must be the 301 note'
content = paste.split('H1:', 1)[1]                      # body starts at H1
content = re.sub(r'(?m)^H[23]: ', ' ', content)          # structure labels
content = re.sub(r'(?m)^Trust strip:$', ' ', content)
content = content.replace('Button: Call 239-356-3708', '239-356-3708')  # number-only button
content = re.sub(r'\[https://fortmyerswaterdamagerestoration\.us[^\]]*\]', ' ', content)
expected = Counter(tokens(content))
# COST DELETION ALLOWANCE: subtract the deleted cost section's tokens
cost_sec = re.search(r'(?ms)^H2: What does structural drying cost\?\n(.*?)(?=^H2: )', paste)
assert cost_sec, 'cost section must exist in paste (allowance source)'
check('paste cost section carries the deleted $ figures', '$3 to $7.50' in cost_sec.group(0))
expected -= Counter(tokens('What does structural drying cost? ' + cost_sec.group(1)))
# rendered chrome (exact): breadcrumb + hero badge
expected += Counter(tokens(f'Home {H1}'))
expected += Counter(tokens('Answered 24/7 Call 239-356-3708'))

# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()

class MainText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = False; self.chrome_depth = 0; self.skip = False
        self.out = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'main': self.in_main = True
        if self.in_main and d.get('data-chrome') == 'true': self.chrome_depth += 1
        if tag in ('script', 'style'): self.skip = True
    def handle_endtag(self, tag):
        if tag == 'main': self.in_main = False
        if self.chrome_depth and tag in ('div', 'figure', 'section'): self.chrome_depth = max(0, self.chrome_depth - 1)
        if tag in ('script', 'style'): self.skip = False
    def handle_data(self, data):
        if self.in_main and not self.skip and self.chrome_depth == 0:
            self.out.append(data)

p = MainText(); p.feed(raw)
page = Counter(tokens(' '.join(p.out)))
multi_inserted = {w: c for w, c in (page - expected).items()}
multi_removed = {w: c for w, c in (expected - page).items()}
print(f"page words: {sum(page.values())} | paste+chrome words: {sum(expected.values())}")
print(f"MULTISET inserted (must be {{}}): {multi_inserted}")
print(f"MULTISET removed (must be {{}}): {multi_removed}")
check('word-diff EXACT (inserted = {})', not multi_inserted, str(multi_inserted))
check('word-diff EXACT (removed = {})', not multi_removed, str(multi_removed))
check('301 instruction note NOT rendered', '301 redirects' not in raw and ' aur ' not in raw.lower())
check('cost section deleted (heading + figures gone)',
      'What does structural drying cost?' not in raw and 'per square foot' not in raw)
check('old page copy gone', all(x not in raw for x in (
    'Water Mitigation &amp; Structural Drying in Fort Myers | 24/7',
    'How structural drying works in a Fort Myers home',
    'Structural drying questions from Fort Myers homeowners',
    'Water in your Fort Myers home?</h2>')))
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no price figures ($ amounts) on page', not re.search(r'\$[0-9]', raw))

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
h1_html = re.search(r'<h1>(.*?)</h1>', raw, re.S).group(1)
check('H1 text exact', H.unescape(re.sub(r'<[^>]+>', '', h1_html)).strip() == H1, h1_html)
check('H2 == 13 (paste H2s incl. FAQ + closing, cost H2 deleted)', len(re.findall(r'<h2[ >]', raw)) == 13,
      f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 13 (6 FAQ + 7 chrome)', len(re.findall(r'<h3[ >]', raw)) == 13,
      f"found {len(re.findall(r'<h3[ >]', raw))}")
check(f'title exact ({len(TITLE)} chars)', f'<title>{TITLE.replace("&", "&amp;")}</title>' in raw)
check(f'meta description exact ({len(META)} chars)', f'content="{META}"' in raw)
check('canonical /drying/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/drying/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 6', len(re.findall(r'class="faq-item"', raw)) == 6)
check('no <details> accordion anywhere (FAQs open)', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
check('breadcrumb visible (Home link, current = H1, plain)',
      '<a href="/">Home</a>' in raw and f'<span class="crumb-current">{H1}</span>' in raw)
check('breadcrumb current NOT a link',
      'href="/drying/"' not in raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0])
check('address NOT in schema (lives on homepage #org only)',
      '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('closing CTA H2 present', '<h2>Floor still lifting, or a cabinet smelling musty?</h2>' in raw)
check('trust strip exactly 4 items (paste)', raw.count('class="trust-item"') == 4)
for frag in ('<strong>Answered 24/7</strong>', '<strong>Readings logged every day,</strong><span>on both wet and dry materials</span>', '<strong>Drying ends</strong><span>when the numbers say dry</span>', '<strong>Floors and cabinets saved</strong><span>wherever the readings allow</span>'):
    check(f'trust item: {frag[:52]}', frag in raw)
main_only = raw.split('<main', 1)[1].split('</main>', 1)[0]
btns = re.findall(r'<a class="btn-call" href="tel:\+12393563708">(.*?)</a>', main_only, re.S)
btn_texts = [H.unescape(re.sub(r'<[^>]+>', '', b)).strip() for b in btns]
check('call buttons in <main> == 2, number only', btn_texts == ['239-356-3708'] * 2, str(btn_texts))
imgs = re.findall(r'<img src="([^"]+)" alt="([^"]+)"', raw.split('<main', 1)[1].split('</main>', 1)[0])
check('image slots/alts unchanged', imgs == [('/images/drying-hero.jpg', 'Two blue air movers and a black dehumidifier drying a room with flood cut walls'), ('/images/drying-moisture.jpg', 'Cracked wall with peeling paint and moisture staining along the base'), ('/images/drying-equipment.jpg', 'A dehumidifier and a yellow hose beside a flood cut wall in a room being dried')], str(imgs))
check('menu/footer drying label = "Water mitigation & structural drying" (header+mobile+footer)',
      raw.count('Water mitigation &amp; structural drying') == 3
      and 'Drying and dehumidification' not in raw)

# ---------- schema ----------
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
check('exactly 1 JSON-LD block', len(re.findall(r'application/ld\+json', raw)) == 1)
schema = json.loads(m.group(1))
nodes = {n.get('@type'): n for n in schema['@graph']}
check('schema nodes WebPage/BreadcrumbList/Service/FAQPage',
      [n.get('@type') for n in schema['@graph']] == ['WebPage', 'BreadcrumbList', 'Service', 'FAQPage'])
check('schema WebPage name = title', nodes['WebPage'].get('name') == TITLE)
check('schema WebPage headline = H1', nodes['WebPage'].get('headline') == H1)
check('schema WebPage description = meta', nodes['WebPage'].get('description') == META)
check('schema Service name = H1', nodes['Service'].get('name') == H1)
check('schema Service description = meta', nodes['Service'].get('description') == META)
check('schema breadcrumb label = H1',
      nodes['BreadcrumbList']['itemListElement'][1]['name'] == H1
      and all('item' in li for li in nodes['BreadcrumbList']['itemListElement']))
check('schema references homepage #org and #website',
      nodes['Service']['provider'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#org"}
      and nodes['WebPage']['isPartOf'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#website"})
check('schema Service url', nodes['Service'].get('url') == 'https://fortmyerswaterdamagerestoration.us/drying/')
cities = [c['name'] for c in nodes['Service']['areaServed']]
check('schema areaServed has all 7 cities incl. Fort Myers Beach',
      len(cities) == 7 and 'Fort Myers Beach' in cities, str(cities))
check('schema FAQ == 6', len(nodes['FAQPage']['mainEntity']) == 6)
def norm(s):
    return H.unescape(s).replace('\u2019', "'").replace('\u2018', "'").strip()
faq_ok = len(faq_html) == 6
for q, a in zip(nodes['FAQPage']['mainEntity'], faq_html):
    if norm(re.sub(r'<[^>]+>', '', a[0])) != norm(q['name']) \
       or norm(re.sub(r'<[^>]+>', '', a[1])) != norm(q['acceptedAnswer']['text']):
        faq_ok = False; print('  FAQ mismatch:', q['name'][:40])
check('visible FAQ text == schema text word-for-word (6/6)', faq_ok, f'{len(faq_html)} items')
home_schema = open(f'{ROOT}/src/data/home-schema.json', encoding='utf-8').read()
check('homepage hasOfferCatalog drying name unchanged (x2 copies)',
      home_schema.count('"name": "Water Mitigation and Structural Drying"') == 2)
llms = open(f'{ROOT}/public/llms.txt', encoding='utf-8').read()
check('llms.txt drying line = title + meta',
      f'- [{TITLE}](https://fortmyerswaterdamagerestoration.us/drying/): {META}' in llms)

# ---------- links ----------
hrefs = re.findall(r'href="([^"]+)"', raw)
internal = [h for h in hrefs if h.startswith('/') and not h.startswith('//')]
known = {'/', '/water-removal/', '/drying/', '/sewage-cleanup/', '/ac-leak/', '/ceiling-leak/',
 '/condo-leak/', '/vacant-home/', '/first-hour-checklist/',
 '/insurance/', '/burst-pipe/', '/mobile-home/', '/slab-leak/', '/flood-cleanup/',
 '/cape-coral/', '/lehigh-acres/', '/areas/', '/service-areas/',
 '/commercial/', '/north-fort-myers/', '/fort-myers-beach/',
 '/estero/', '/bonita-springs/', '/contact/', '/about/', '/#faq',
 '/favicon.svg'}
unknown = sorted(set(h for h in internal if h not in known and not h.startswith('/_astro/')))
check('all internal hrefs in known route set', not unknown, str(unknown))
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('0 self-links in <main> (no href="/drying/")', 'href="/drying/"' not in main_html)
anchors = re.findall(r'<a href="(/[^"]*)">([^<]+)</a>', main_html)
check('body links exactly 3 paste annotations + breadcrumb, anchors exact', anchors == [('/', 'Home'), ('/water-removal/', 'emergency water removal'), ('/sewage-cleanup/', 'sewage backup cleanup'), ('/insurance/', 'water damage insurance claims in Florida')], str(anchors))
removed = ['/appliance-leak/', '/water-heater-leak/', '/cast-iron-pipe/', '/floors/', '/cabinets/', '/how-it-works/']
check('no removed-URL links in <main>', not any(x in main_html for x in removed))

# ---------- contrast (shared stylesheet — same pairs as homepage) ----------
def lum(hexs):
    hexs = hexs.lstrip('#')
    r, g, b = [int(hexs[i:i+2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
def ratio(fg, bg):
    l1, l2 = sorted([lum(fg), lum(bg)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)
pairs = [
    ('H2 #14532D on paper #F7F5EF', '#14532D', '#F7F5EF', 4.5),
    ('H2 #14532D on white', '#14532D', '#FFFFFF', 4.5),
    ('H3 #93380E on paper #F7F5EF', '#93380E', '#F7F5EF', 4.5),
    ('H3 #93380E on white', '#93380E', '#FFFFFF', 4.5),
    ('body #374151 on paper', '#374151', '#F7F5EF', 4.5),
    ('body #374151 on white', '#374151', '#FFFFFF', 4.5),
    ('white on hero #0A1D15', '#FFFFFF', '#0A1D15', 4.5),
    ('mint-soft #7EE8A8 on hero #0A1D15', '#7EE8A8', '#0A1D15', 4.5),
    ('CTA text #0B1F17 on mint #45E08A', '#0B1F17', '#45E08A', 4.5),
    ('breadcrumb link white on hero', '#FFFFFF', '#0A1D15', 4.5),
    ('breadcrumb current #D1D5DB on hero', '#D1D5DB', '#0A1D15', 4.5),
]
for name, fg, bg, need in pairs:
    r = ratio(fg, bg)
    check(f'contrast {name}', r >= need, f'{r:.2f}:1 (need {need})')

print()
print('FAILURES:', failures if failures else 'none')
sys.exit(1 if failures else 0)
