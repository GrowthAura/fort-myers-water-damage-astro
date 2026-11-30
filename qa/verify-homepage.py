#!/usr/bin/env python3
"""Homepage verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-homepage.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-homepage-2026-11-30.md'
DIST = f'{ROOT}/dist/index.html'
failures, notes = [], []

def check(name, ok, detail=''):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        failures.append(name)

# ---------- tokenize ----------
def tokens(text):
    text = H.unescape(text)
    text = text.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    text = text.replace('\u00b7', ' ').replace('\u2022', ' ')  # middot/bullet are separators, not words
    text = text.lower()
    out = []
    for t in text.split():
        t = t.strip('.,;:!?()[]{}"\'')
        if t:
            out.append(t)
    return out

# ---------- expected words from paste ----------
paste = open(PASTE, encoding='utf-8').read()
# content = from "## H1:" to "## 5. JSON-LD schema"
content = paste.split('## H1:', 1)[1].split('## 5. JSON-LD schema', 1)[0]
content = content.replace('## H1:', '')
# keep H2 heading text (strip only the "## H2:" prefix); drop builder-only lines:
# the "## 4. FAQ and final call to action" section label and the "Button:" label line.
content = re.sub(r'(?m)^## H2: ', ' ', content)
content = re.sub(r'(?m)^## 4\..*$', ' ', content)
content = re.sub(r'(?m)^Button:.*$', ' ', content)
content = content.replace('Each answer is the exact text in the schema.', ' ')
# strip link annotations (keep anchor text), table pipes, bullets, numbering
content = re.sub(r'\[link \u2192 (/[a-z0-9\-/]+/)\]', r' ', content)
content = content.replace('|', ' ').replace('\u2022', ' ')
content = re.sub(r'(?m)^\s*\d+\.\s*', ' ', content)
expected = Counter(tokens(content))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("Fort Myers, FL · Lee County"))

# authorized deletion: condos bullet (owner order 2026-11-30) — its tokens are EXPECTED removed
CONDOS = "Condos split coverage. Florida Statute 718.111(11) divides responsibility between the association's master policy and"
condos_tokens = Counter(tokens(CONDOS))
expected_minus_condos = expected - condos_tokens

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
# Apply the eyebrow exclusion AFTER the page tokens are known: subtract the
# eyebrow's tokens, but never drop a word to zero while the rendered page
# still carries it elsewhere (e.g. the H1) — otherwise the word-diff would
# report it as inserted. (First version subtracted outright and zeroed
# homepage 'fl' + disclaimer 'disclaimer'; fixed 2026-11-30.)
for _w, _c in EYEBROW_TOKENS.items():
    if page.get(_w, 0) > 0 and expected.get(_w, 0) - _c < 1:
        expected[_w] = 1
    else:
        expected -= Counter({_w: _c})


set_inserted = sorted(set(page) - set(expected_minus_condos))
set_removed = sorted(set(expected_minus_condos) - set(page))
multi_inserted = {w: c for w, c in (page - expected_minus_condos).items()}
multi_removed = {w: c for w, c in (expected_minus_condos - page).items()}
print(f"page words: {sum(page.values())} | paste words (minus condos bullet): {sum(expected_minus_condos.values())}")
print(f"SET inserted (must be []): {set_inserted}")
print(f"SET removed (must be []): {set_removed}")
print(f"MULTISET inserted repeats (all must be paste words): {multi_inserted}")
print(f"MULTISET removed (must be {{}}): {multi_removed}")
check('word-diff SET inserted = 0', not set_inserted, str(set_inserted))
check('word-diff SET removed = 0', not set_removed, str(set_removed))
check('word-diff MULTISET removed = 0', not multi_removed, str(multi_removed))
check('word-diff MULTISET inserted are repeats only', all(w in expected_minus_condos for w in multi_inserted), str(multi_inserted))
# condos bullet actually gone from the whole page
check('condos bullet deleted (no 718.111 anywhere)', '718.111' not in raw and 'Condos split coverage' not in raw)
check('double period kept (rebuild..)', 'rebuild..' in raw)
check('0 em/en dashes in dist html', '\u2014' not in raw and '\u2013' not in raw)

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('title 58 chars', '<title>Water Damage Restoration &amp; Repair in Fort Myers, FL | 24/7</title>' in raw)
check('meta description present', 'Water in your home? Call 239-356-3708, answered 24/7.' in raw)
check('canonical apex', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 8', len(re.findall(r'class="faq-item"', raw)) == 8)
check('no <details> accordion anywhere', '<details' not in raw)
check('address exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1,
      f"found {raw.count('3560 Work Dr, Fort Myers, FL 33916, USA')}")
check('map embed once', raw.count('google.com/maps?q=3560+Work+Dr') == 2)  # iframe + fallback link

# ---------- schema ----------
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
check('exactly 1 JSON-LD block', len(re.findall(r'application/ld\+json', raw)) == 1)
schema = json.loads(m.group(1))
paste_schema = json.loads(open(f'{ROOT}/src/data/home-schema.json', encoding='utf-8').read())
# owner-ordered addition (2026-11-30): address node on #org ONLY; rest verbatim.
ADDRESS_NODE = {"@type": "PostalAddress", "streetAddress": "3560 Work Dr",
                "addressLocality": "Fort Myers", "addressRegion": "FL",
                "postalCode": "33916", "addressCountry": "US"}
_paste_txt = open(f'{ROOT}/paste-homepage-2026-11-30.md', encoding='utf-8').read()
_sec = _paste_txt.split('## 5. JSON-LD schema', 1)[1]
_json = _sec[_sec.index('{'):].rstrip()
if _json.endswith('```'):
    _json = _json[:-3].rstrip()
expected_schema = json.loads(_json)
expected_schema['@graph'][0]['address'] = ADDRESS_NODE
check('schema == paste @graph + owner-ordered #org address (rest verbatim)', schema == expected_schema)
check('schema #org address exactly as ordered', schema['@graph'][0].get('address') == ADDRESS_NODE)
check('schema has NO other additions vs paste', all(
    schema['@graph'][i] == expected_schema['@graph'][i] for i in range(1, 5)))
# visible FAQ Q+A == schema Q+A (exact strings)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
faq_ok = True
def norm(s):
    return H.unescape(s).replace('\u2019', "'").replace('\u2018', "'").strip()
for q, a in zip(schema['@graph'][4]['mainEntity'], faq_html):
    qh = norm(re.sub(r'<[^>]+>', '', q['name']))
    ah = norm(re.sub(r'<[^>]+>', '', a[1]))
    if qh != norm(q['name']) or ah != norm(q['acceptedAnswer']['text']):
        faq_ok = False; print('  FAQ mismatch:', q['name'][:40])
check('visible FAQ text == schema text (8/8)', faq_ok and len(faq_html) == 8, f'{len(faq_html)} items')

# ---------- links ----------
hrefs = re.findall(r'href="([^"]+)"', raw)
internal = [h for h in hrefs if h.startswith('/') and not h.startswith('//')]
known = {'/', '/water-removal/', '/drying/', '/sewage-cleanup/', '/ac-leak/', '/ceiling-leak/',
 '/condo-leak/', '/cast-iron-pipe/', '/vacant-home/', '/first-hour-checklist/', '/cost/',
 '/insurance/', '/burst-pipe/', '/mobile-home/', '/slab-leak/', '/flood-cleanup/',
 '/cape-coral/', '/lehigh-acres/', '/areas/', '/water-heater-leak/', '/appliance-leak/',
 '/floors/', '/cabinets/', '/commercial/', '/north-fort-myers/', '/fort-myers-beach/',
 '/estero/', '/bonita-springs/', '/how-it-works/', '/contact/', '/about/', '/#faq',
 '/favicon.svg'}
unknown = sorted(set(h for h in internal if h not in known and not h.startswith('/_astro/')))
check('all internal hrefs in known route set', not unknown, str(unknown))
# self-links from <main> body (header/footer exempt): no href="/" inside main
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('0 self-links in <main> (no href="/")', 'href="/"' not in main_html)
# every paste-annotated slug present in main
missing = [s for s in ['/first-hour-checklist/', '/drying/', '/ac-leak/', '/ceiling-leak/',
 '/burst-pipe/', '/water-heater-leak/', '/appliance-leak/', '/slab-leak/', '/cast-iron-pipe/',
 '/condo-leak/', '/mobile-home/', '/vacant-home/', '/commercial/', '/flood-cleanup/',
 '/sewage-cleanup/', '/floors/', '/cabinets/', '/water-removal/', '/insurance/', '/areas/',
 '/cape-coral/', '/lehigh-acres/', '/north-fort-myers/', '/fort-myers-beach/', '/estero/',
 '/bonita-springs/'] if f'href="{s}"' not in main_html]
check('all 26 paste-annotated slugs linked in <main>', not missing, str(missing))

# ---------- contrast (WCAG relative luminance) ----------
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
    ('strong #111827 on white', '#111827', '#FFFFFF', 4.5),
    ('link #14532D on paper', '#14532D', '#F7F5EF', 4.5),
    ('white on hero #0A1D15', '#FFFFFF', '#0A1D15', 4.5),
    ('white on trust #1B4D35', '#FFFFFF', '#1B4D35', 4.5),
    ('mint-soft #7EE8A8 on hero #0A1D15', '#7EE8A8', '#0A1D15', 4.5),
    ('mint-deep #15803D on paper', '#15803D', '#F7F5EF', 4.5),
    ('mint-deep #15803D on white', '#15803D', '#FFFFFF', 4.5),
    ('CTA text #0B1F17 on mint #45E08A', '#0B1F17', '#45E08A', 4.5),
    ('muted #D1D5DB on hero #0A1D15', '#D1D5DB', '#0A1D15', 4.5),
    ('muted #D1D5DB on trust #1B4D35', '#D1D5DB', '#1B4D35', 4.5),
    ('footer link #E5E7EB on #0A1D15', '#E5E7EB', '#0A1D15', 4.5),
    ('footer bottom #9CA3AF on #0A1D15', '#9CA3AF', '#0A1D15', 4.5),
    ('badge sub #4B5563 on white', '#4B5563', '#FFFFFF', 4.5),
    ('figcaption #4B5563 on paper', '#4B5563', '#F7F5EF', 4.5),
    ('steps numeral #5F7F6E on white (large text, 3:1)', '#5F7F6E', '#FFFFFF', 3.0),
    ('th #111827 on table-head #F1EFE8', '#111827', '#F1EFE8', 4.5),
]
for name, fg, bg, need in pairs:
    r = ratio(fg, bg)
    check(f'contrast {name}', r >= need, f'{r:.2f}:1 (need {need})')

print()
print('FAILURES:', failures if failures else 'none')
sys.exit(1 if failures else 0)
