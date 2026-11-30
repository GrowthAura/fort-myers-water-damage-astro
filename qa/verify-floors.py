#!/usr/bin/env python3
"""Floors verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-floors.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-floors-2026-11-30.md'
DIST = f'{ROOT}/dist/floors/index.html'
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
content = paste.split('## H1:', 1)[1].split('## JSON-LD schema', 1)[0]
content = content.replace('## H1:', '')
content = re.sub(r'(?m)^## H2: ', ' ', content)
content = re.sub(r'(?m)^\s*Call-to-Action\s*$', ' ', content)  # paste-structure label, NOT visible copy (owner order 2026-11-30): the "Call-to-Action" heading is never rendered
content = re.sub(r'(?m)^## (FAQ|Final CTA)$', ' ', content)  # paste-structure markers, not copy
content = content.replace('|', ' ').replace('\u2022', ' ')
content = re.sub(r'(?m)^\s*\d+\.\s*', ' ', content)
expected = Counter(tokens(content))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("Water damaged floors in Fort Myers"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()

# NOTE: no breadcrumb exclusion needed on this page (unlike page 14): this
# paste's body contains standalone "home" ("shows in your home"), so the
# breadcrumb's "Home" nav label is a paste word, not an inserted word.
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


set_inserted = sorted(set(page) - set(expected))
set_removed = sorted(set(expected) - set(page))
multi_inserted = {w: c for w, c in (page - expected).items()}
multi_removed = {w: c for w, c in (expected - page).items()}
print(f"page words: {sum(page.values())} | paste words: {sum(expected.values())}")
print(f"SET inserted (must be []): {set_inserted}")
print(f"SET removed (must be []): {set_removed}")
print(f"MULTISET inserted repeats (all must be paste words): {multi_inserted}")
print(f"MULTISET removed (must be {{}}): {multi_removed}")
check('word-diff SET inserted = 0', not set_inserted, str(set_inserted))
check('word-diff SET removed = 0', not set_removed, str(set_removed))
check('word-diff MULTISET removed = 0', not multi_removed, str(multi_removed))
check('word-diff MULTISET inserted are repeats only', all(w in expected for w in multi_inserted), str(multi_inserted))
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H2 == 10 (9 content + FAQ, no closing heading)', len(re.findall(r'<h2[ >]', raw)) == 10, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 18 (10 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 18, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 56 chars', '<title>Water Damaged Floors in Fort Myers, FL | Dry or Replace?</title>' in raw
      and len('Water Damaged Floors in Fort Myers, FL | Dry or Replace?') == 56)
check('meta description present (149 chars)', "Water damaged floors in Fort Myers? Call 239-356-3708, 24/7. Which tile, vinyl plank, laminate and wood floors can be saved, and how slabs are dried." in raw
      and len("Water damaged floors in Fort Myers? Call 239-356-3708, 24/7. Which tile, vinyl plank, laminate and wood floors can be saved, and how slabs are dried.") == 149)
check('canonical /floors/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/floors/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 10', len(re.findall(r'class="faq-item"', raw)) == 10)
check('no <details> accordion anywhere', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
faq_answer_links = sorted(set(h for _, a in faq_html for h in re.findall(r'href="([^"]+)"', a)))
check('FAQ answers contain only the intended links (owner order 2026-11-30 ~13:02 PKT)', len(faq_html) == 10 and faq_answer_links == ['/lehigh-acres/', '/north-fort-myers/'], str(faq_answer_links))
check('tables == 2 (how-to-tell 2x5 + floor-by-floor 3x9)', len(re.findall(r'<table>', raw)) == 2, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 2 (check-under-floor 6 + drying 7)', len(re.findall(r'<ol class="steps">', raw)) == 2, f"found {len(re.findall(r'<ol class=\"steps\">', raw))}")
check('breadcrumb visible (Home link, current plain)', '<a href="/">Home</a>' in raw and 'Water Damaged Floors in Fort Myers, FL</span>' in raw)
check('breadcrumb current NOT a link', 'href="/floors/"' not in raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0])
check('address NOT in schema (lives on homepage #org only)', '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('NO "Call-to-Action" heading (structure label removed per owner order 2026-11-30)', '<h2>Call-to-Action</h2>' not in raw)
check('closing CTA paragraph present verbatim (phone inside, one paragraph)',
      'Floor wet, lifting or smelling musty? Call 239-356-3708, answered 24/7. We&rsquo;ll map the moisture in the floor and slab, tell you what can stay and what has to come up, and dry it to readings before anything new goes down.' in raw)
check('NO separate "Call 239-356-3708 \u00b7 Answered 24/7..." closing line (none in paste)',
      'Call 239-356-3708 \u00b7 Answered 24/7' not in raw)
check('NO trust strip (paste has no trust line — nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste — nothing invented)',
      'At a glance' not in raw)
check('intro is the second lede paragraph (starts "Water damaged flooring repair")',
      'Water damaged flooring repair in Fort Myers starts with a moisture map of the floor and the slab, not with a guess about the planks.' in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro paragraph, before the first content H2.
_intro = raw.split('Water damaged flooring repair in Fort Myers starts', 1)[1].split('<h2>Vinyl Plank', 1)[0]
check('intro Call button present after intro paragraph (btn-call, tel link, "Call 239-356-3708")',
      '<div class="hero-cta intro-cta">' in _intro and '<a class="btn-call" href="tel:+12393563708">' in _intro
      and 'Call 239-356-3708' in _intro, 'intro block has no btn-call')
check('how-to-tell table present (plastic sheet / tapping tile rows)', '<td>A plastic sheet taped to the floor for a day</td>' in raw and '<td>Tapping tile</td>' in raw)
check('floor-by-floor table present (9 rows: tile / vinyl plank / laminate / engineered / solid hardwood / hardwood over concrete / carpet / terrazzo)',
      all(x in raw for x in ['<td>Ceramic or porcelain tile on slab</td>', '<td>Luxury vinyl plank (click-together)</td>', '<td>Glued-down vinyl</td>', '<td>Laminate</td>', '<td>Engineered wood</td>', '<td>Solid hardwood over a wood subfloor</td>', '<td>Hardwood over concrete</td>', '<td>Carpet</td>', '<td>Terrazzo and sealed concrete</td>']))
check('two cautions paragraph present', 'Two cautions apply to all of them. Do not sand or refinish any wood floor until it is confirmed dry, and do not assume that a waterproof top layer means a dry floor.' in raw)
check('under-the-floor bullets present (concrete slab / mobile homes)', '<strong>Concrete slab.</strong>' in raw and '<strong>Mobile homes.</strong>' in raw)
check('humidity paragraph present', 'Humid Southwest Florida air slows all of this. Open windows add moisture instead of removing it, so doors stay closed, the A/C keeps running and dehumidifiers do the work.' in raw)
check('mold watch paragraph present', 'Mold watch: in Florida humidity, mold can start in a day or two under a wet plank or behind a wet baseboard.' in raw)
check('matching paragraph present', 'When only part of a floor is replaced, the new section rarely matches the old.' in raw)

# ---------- schema ----------
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
check('exactly 1 JSON-LD block', len(re.findall(r'application/ld\+json', raw)) == 1)
schema = json.loads(m.group(1))
_sec = paste.split('## JSON-LD schema', 1)[1]
_json = _sec[_sec.index('{'):].rstrip()
if _json.endswith('```'):
    _json = _json[:-3].rstrip()
expected_schema = json.loads(_json)
check('schema == paste @graph verbatim (values)', schema == expected_schema)
check('schema nodes WebPage/BreadcrumbList/Service/FAQPage',
      [n.get('@type') for n in schema['@graph']] == ['WebPage', 'BreadcrumbList', 'Service', 'FAQPage'])
check('schema FAQ 10 == visible 10', len(schema['@graph'][3]['mainEntity']) == 10)
check('schema BreadcrumbList has item on both ListItems',
      all('item' in li for li in schema['@graph'][1]['itemListElement']))
check('schema references homepage #org and #website',
      schema['@graph'][2]['provider'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#org"}
      and schema['@graph'][0]['isPartOf'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#website"})
check('schema WebPage HAS name (as pasted)',
      schema['@graph'][0].get('name') == 'Water Damaged Floors in Fort Myers, FL | Dry or Replace?')
check('schema WebPage has NO description (as pasted)', 'description' not in schema['@graph'][0])
check('schema Service has NO description (as pasted)', 'description' not in schema['@graph'][2])
check('schema Service has NO mainEntityOfPage (as pasted)', 'mainEntityOfPage' not in schema['@graph'][2])
check('schema Service keeps url (as pasted)',
      schema['@graph'][2].get('url') == 'https://fortmyerswaterdamagerestoration.us/floors/')
check('schema FAQPage isPartOf #webpage (as pasted)',
      schema['@graph'][3].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/floors/#webpage"})
cities = [c['name'] for c in schema['@graph'][2]['areaServed']]
check('schema areaServed has all 7 cities incl. Fort Myers Beach',
      len(cities) == 7 and 'Fort Myers Beach' in cities, str(cities))
def norm(s):
    return H.unescape(s).replace('\u2019', "'").replace('\u2018', "'").strip()
faq_ok = len(faq_html) == 10
for q, a in zip(schema['@graph'][3]['mainEntity'], faq_html):
    if norm(re.sub(r'<[^>]+>', '', q['name'])) != norm(q['name']) or norm(re.sub(r'<[^>]+>', '', a[1])) != norm(q['acceptedAnswer']['text']):
        faq_ok = False; print('  FAQ mismatch:', q['name'][:40])
check('visible FAQ text == schema text (10/10)', faq_ok, f'{len(faq_html)} items')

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
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('0 self-links in <main> (no href="/floors/")', 'href="/floors/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/lehigh-acres/', '/north-fort-myers/'], str(main_internal))
# The 7 "See X" / "see ..." mentions are PLAIN TEXT per the standing rule — flag if any got linked.
see_mentions = [
    ('the first-hour water damage checklist', '/first-hour-checklist/'),
    ('See slab leak water damage', '/slab-leak/'),
    ('See water damaged kitchen cabinets', '/cabinets/'),
    ('see mobile home water damage', '/mobile-home/'),
    ('See emergency water removal.', '/water-removal/'),
    ('See structural drying.', '/drying/'),
    ('water damage insurance in Florida', '/insurance/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html)
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 7 "See X" mentions present as plain text, none linked', plain_ok)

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
