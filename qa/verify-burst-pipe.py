#!/usr/bin/env python3
"""Burst-pipe verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-burst-pipe.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.

Source: paste-burst-pipe-2026-12-15.md (owner paste, supersedes the
2026-12-15 consolidation retitle + merged section).
Chrome exclusions (documented, exact): the paste's first line
"301 redirects: ..." is an instruction note and is NOT rendered; the
Title/Meta lines are head metadata, gated separately below; paste labels
(H1:/H2:/H3:/Trust strip:) are structure markers, not copy; each
"Button: Call 239-356-3708" renders as a number-only call button
(standing rule), so the word "Call" is dropped twice. Rendered chrome
added to expected: breadcrumb ("Home" + current-page H1 label) and the
hero badge ("Answered 24/7 Call 239-356-3708").
COST DELETION ALLOWANCE (owner order 2026-12-15): the entire H2
"What does burst pipe cleanup cost?" section (heading + 3 paragraphs,
incl. the $1,000 to $4,000 figures) and the FAQ "Can you tell me the cost
over the phone?" (question + answer) are deleted from page and schema
(FAQ 7 -> 6); their tokens are subtracted from expected below, extracted
from the paste programmatically. With those, the word multiset must match
EXACTLY (inserted = removed = {}).
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-burst-pipe-2026-12-15.md'
DIST = f'{ROOT}/dist/burst-pipe/index.html'
TITLE = 'Burst Pipe & Water Heater Leak Cleanup in Fort Myers, FL'
META = ('Pipe burst, water heater leaking or washer hose split in Fort Myers? '
        'Call 239-356-3708, 24/7. Extraction, moisture mapping and drying for slab homes.')
H1 = 'Burst Pipe and Water Heater Leak Cleanup in Fort Myers, FL'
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
assert paste.startswith('301 redirects:'), 'paste first line must be the 301 note'
check('paste Title line exact', f'Title: {TITLE}' in paste)
check('paste Meta line exact', f'Meta Description: {META}' in paste)
check('paste H1 line exact', f'H1: {H1}' in paste)
content = paste.split('H1:', 1)[1]                      # body starts at H1
content = re.sub(r'(?m)^H[23]: ', ' ', content)          # structure labels
content = re.sub(r'(?m)^Trust strip:$', ' ', content)
content = content.replace('Button: Call 239-356-3708', '239-356-3708')  # number-only button
content = re.sub(r'\[https://fortmyerswaterdamagerestoration\.us[^\]]*\]', ' ', content)
expected = Counter(tokens(content))
# COST DELETION ALLOWANCE: subtract deleted cost section + cost FAQ tokens
cost_sec = re.search(r'(?ms)^H2: What does burst pipe cleanup cost\?\n(.*?)(?=^H2: )', paste)
assert cost_sec, 'cost section must exist in paste (allowance source)'
check('paste cost section carries the deleted $ figures', '$1,000 to $4,000' in cost_sec.group(0))
expected -= Counter(tokens('What does burst pipe cleanup cost? ' + cost_sec.group(1)))
cost_faq = re.search(r'(?ms)^H3: Can you tell me the cost over the phone\?\n(.*?)(?=^H3: |^H2: )', paste)
assert cost_faq, 'cost FAQ must exist in paste (allowance source)'
expected -= Counter(tokens('Can you tell me the cost over the phone? ' + cost_faq.group(1)))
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
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('cost section + cost FAQ deleted (heading, question, figures gone)',
      'What does burst pipe cleanup cost?' not in raw
      and 'Can you tell me the cost over the phone?' not in raw)
check('no price figures ($ amounts) on page', not re.search(r'\$[0-9]', raw))
check('old consolidation copy gone (retitle + merged section)',
      'Supply Line, Washer Hose' not in raw and 'Washer Hoses, Appliance Lines' not in raw
      and 'At a glance' not in raw and 'Pipe Burst Right Now' not in raw)

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
h1_html = re.search(r'<h1>(.*?)</h1>', raw, re.S).group(1)
check('H1 text exact', H.unescape(re.sub(r'<[^>]+>', '', h1_html)).strip() == H1, h1_html)
check('H2 == 12 (paste H2s incl. FAQ + closing, cost H2 deleted)', len(re.findall(r'<h2[ >]', raw)) == 12,
      f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 18 (4 valve + 6 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 18,
      f"found {len(re.findall(r'<h3[ >]', raw))}")
check(f'title exact ({len(TITLE)} chars)', f'<title>{TITLE.replace("&", "&amp;")}</title>' in raw)
check(f'meta description exact ({len(META)} chars)', f'content="{META}"' in raw)
check('canonical /burst-pipe/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/burst-pipe/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 6 (cost FAQ deleted)', len(re.findall(r'class="faq-item"', raw)) == 6)
check('no <details> accordion anywhere (FAQs open)', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
check('breadcrumb visible (Home link, current = H1, plain)',
      '<a href="/">Home</a>' in raw and f'<span class="crumb-current">{H1}</span>' in raw)
check('breadcrumb current NOT a link',
      'href="/burst-pipe/"' not in raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0])
check('address NOT in schema (lives on homepage #org only)',
      '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('closing CTA H2 present', '<h2>Valve closed and the floor still wet?</h2>' in raw)
check('trust strip exactly 4 items (paste)', raw.count('class="trust-item"') == 4)
for frag in ('<strong>Answered 24/7</strong>',
             '<strong>Written scope</strong><span>before any work beyond the emergency</span>',
             '<strong>Readings taken</strong><span>at the wall base, under cabinets and behind the appliance</span>',
             '<strong>Photos and moisture logs</strong><span>for your adjuster</span>'):
    check(f'trust item: {frag[:52]}', frag in raw)
# call buttons: number only, tel href (hero + closing; header/footer chrome excluded)
main_only = raw.split('<main', 1)[1].split('</main>', 1)[0]
btns = re.findall(r'<a class="btn-call" href="tel:\+12393563708">(.*?)</a>', main_only, re.S)
btn_texts = [H.unescape(re.sub(r'<[^>]+>', '', b)).strip() for b in btns]
check('call buttons in <main> == 2, number only', btn_texts == ['239-356-3708'] * 2, str(btn_texts))
# existing image slots/alts unchanged
imgs = re.findall(r'<img src="([^"]+)" alt="([^"]+)"', raw.split('<main', 1)[1].split('</main>', 1)[0])
check('image slots/alts unchanged (hero/pipes/drying)', imgs == [
    ('/images/burst-pipe-hero.jpg', 'Standing water across a kitchen floor with a mop and bucket after a burst pipe'),
    ('/images/burst-pipe-pipes.jpg', 'White PVC drain pipes with red PEX pipe behind them in an opened ceiling'),
    ('/images/burst-pipe-drying.jpg', 'Illustration of clear floor drying mats laid out in a kitchen with blue air movers and a dehumidifier'),
], str(imgs))
check('menu/footer label = "Burst pipe & water heater cleanup" (header+mobile+footer)',
      raw.count('Burst pipe &amp; water heater cleanup') == 3
      and 'Burst pipe &amp; water heater leaks' not in raw)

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
check('schema Service url', nodes['Service'].get('url') == 'https://fortmyerswaterdamagerestoration.us/burst-pipe/')
cities = [c['name'] for c in nodes['Service']['areaServed']]
check('schema areaServed has all 7 cities incl. Fort Myers Beach',
      len(cities) == 7 and 'Fort Myers Beach' in cities, str(cities))
check('schema FAQ == 6 (cost FAQ deleted)', len(nodes['FAQPage']['mainEntity']) == 6)
def norm(s):
    return H.unescape(s).replace('\u2019', "'").replace('\u2018', "'").strip()
faq_ok = len(faq_html) == 6
for q, a in zip(nodes['FAQPage']['mainEntity'], faq_html):
    if norm(re.sub(r'<[^>]+>', '', a[0])) != norm(q['name']) \
       or norm(re.sub(r'<[^>]+>', '', a[1])) != norm(q['acceptedAnswer']['text']):
        faq_ok = False; print('  FAQ mismatch:', q['name'][:40])
check('visible FAQ text == schema text word-for-word (6/6)', faq_ok, f'{len(faq_html)} items')
# homepage catalog + llms consistency
home_schema = open(f'{ROOT}/src/data/home-schema.json', encoding='utf-8').read()
check('homepage hasOfferCatalog burst-pipe name updated (x2 copies)',
      home_schema.count('"name": "Burst Pipe and Water Heater Leak Cleanup"') == 2
      and 'Burst Pipe, Supply Line, Washer Hose' not in home_schema)
llms = open(f'{ROOT}/public/llms.txt', encoding='utf-8').read()
check('llms.txt burst-pipe line = title + meta',
      f'- [{TITLE}](https://fortmyerswaterdamagerestoration.us/burst-pipe/): {META}' in llms)

# ---------- links ----------
hrefs = re.findall(r'href="([^"]+)"', raw)
internal = [h for h in hrefs if h.startswith('/') and not h.startswith('//')]
known = {'/', '/water-removal/', '/drying/', '/sewage-cleanup/', '/ac-leak/', '/ceiling-leak/',
 '/condo-leak/', '/vacant-home/', '/first-hour-checklist/', '/cost/',
 '/insurance/', '/burst-pipe/', '/mobile-home/', '/slab-leak/', '/flood-cleanup/',
 '/cape-coral/', '/lehigh-acres/', '/areas/',
 '/commercial/', '/north-fort-myers/', '/fort-myers-beach/',
 '/estero/', '/bonita-springs/', '/contact/', '/about/', '/#faq',
 '/favicon.svg', '/photo-credits.txt'}
unknown = sorted(set(h for h in internal if h not in known and not h.startswith('/_astro/')))
check('all internal hrefs in known route set', not unknown, str(unknown))
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('0 self-links in <main> (no href="/burst-pipe/")', 'href="/burst-pipe/"' not in main_html)
anchors = re.findall(r'<a href="(/[^"]*)">([^<]+)</a>', main_html)
check('body links exactly 3 paste annotations + breadcrumb, anchors exact', anchors == [
    ('/', 'Home'),
    ('/slab-leak/', 'slab leak water damage'),
    ('/drying/', 'structural drying page'),
    ('/insurance/', 'water damage insurance claims in Florida'),
], str(anchors))
check('first-hour checklist mention plain text, NOT linked',
      'is on the first-hour checklist.' in re.sub(r'<[^>]+>', '', main_html)
      and 'href="/first-hour-checklist/"' not in main_html)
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
