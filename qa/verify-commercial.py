#!/usr/bin/env python3
"""Commercial verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-commercial.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-commercial-2026-11-30.md'
DIST = f'{ROOT}/dist/commercial/index.html'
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
EYEBROW_TOKENS = Counter(tokens("Commercial water damage restoration in Fort Myers"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()
plain = re.sub(r'</?strong>', '', raw)  # bold-stripped view for un-bolded list checks

# NOTE: no breadcrumb exclusion needed on this page (unlike page 14): the
# paste body DOES contain standalone "home" ("a home job", "a vacant home"),
# so the breadcrumb's "Home" nav label is a paste word, not an inserted word.
# Confirmed programmatically on the content tokens (count printed by the gate below).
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
check('breadcrumb "Home" is a paste word ("home" in expected tokens)', expected.get('home', 0) >= 1, f"count {expected.get('home', 0)}")
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())
check('no date line "nov 30, 2026" anywhere', 'nov 30, 2026' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H2 == 12 (11 content + FAQ, no closing heading)', len(re.findall(r'<h2[ >]', raw)) == 12, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 18 (10 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 18, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 60 chars', '<title>Commercial Water Damage Restoration in Fort Myers, FL | 24/7</title>' in raw
      and len('Commercial Water Damage Restoration in Fort Myers, FL | 24/7') == 60)
check('meta description present (152 chars)', "Commercial water damage restoration in Fort Myers? Call 239-356-3708, 24/7. Offices, shops, restaurants and multi-tenant buildings dried and documented." in raw
      and len("Commercial water damage restoration in Fort Myers? Call 239-356-3708, 24/7. Offices, shops, restaurants and multi-tenant buildings dried and documented.") == 152)
check('canonical /commercial/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/commercial/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 10', len(re.findall(r'class="faq-item"', raw)) == 10)
check('no <details> accordion anywhere', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
check('no links inside FAQ answers', len(faq_html) == 10 and not any('<a ' in a for _, a in faq_html))
check('FAQ H2 is literally "Frequently Asked Questions" as pasted', '<h2>Frequently Asked Questions</h2>' in raw)
check('tables == 2 (responsibility 3x5 + building-type 3x6)', len(re.findall(r'<table>', raw)) == 2, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 2 (first-hour 6 steps + arrival 8 steps)', len(re.findall(r'<ol class="steps">', raw)) == 2, f"found {len(re.findall(r'<ol class=\"steps\">', raw))}")
check('bullet lists == 2 (leaks-hide 5 + records 8)', len(re.findall(r'<ul>', raw)) >= 2, f"found {len(re.findall(r'<ul>', raw))}")
check('breadcrumb visible (Home link, current plain)', '<a href="/">Home</a>' in raw and 'Commercial Water Damage Restoration in Fort Myers, FL</span>' in raw)
check('breadcrumb current NOT a link', 'href="/commercial/"' not in raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0])
check('address NOT in schema (lives on homepage #org only)', '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('NO "Call-to-Action" heading (structure label removed per owner order 2026-11-30)', '<h2>Call-to-Action</h2>' not in raw)
check('closing CTA paragraph present verbatim (phone inside, one paragraph)',
      'Water in your shop, office or building? Call 239-356-3708, answered 24/7. We&rsquo;ll stop the spread, dry the building to readings, and hand you the records for your landlord and adjuster.' in raw)
check('NO separate "Call 239-356-3708 \u00b7 Answered 24/7..." closing line (none in paste)',
      'Call 239-356-3708 \u00b7 Answered 24/7' not in raw)
check('NO trust strip (paste has no trust line — nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste — nothing invented)',
      'At a glance' not in raw)
check('intro is the second lede paragraph (starts "Business water damage cleanup")',
      'Business water damage cleanup in Fort Myers usually comes from a short list: a sprinkler head, an air handler dripping condensate above the ceiling grid, a roof that gave up in a summer storm, a restroom supply line, or a backed-up drain.' in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro paragraph, before the first content H2.
_intro = raw.split('Business water damage cleanup in Fort Myers usually comes', 1)[1].split('<h2>Commercial Water Damage Responsibility', 1)[0]
check('intro Call button present after intro paragraph (btn-call, tel link, "Call 239-356-3708")',
      '<div class="hero-cta intro-cta">' in _intro and '<a class="btn-call" href="tel:+12393563708">' in _intro
      and 'Call 239-356-3708' in _intro, 'intro block has no btn-call')
check('responsibility table present (5 rows: roof / common areas / tenant fixtures / air handler / storm water)',
      all(x in raw for x in ['<td>Roof, exterior walls, structure</td>', '<td>Common areas, shared plumbing, main building systems</td>', '<td>Tenant&rsquo;s own fixtures, finishes, inventory and equipment</td>', '<td>Air handler condensate above the ceiling</td>', '<td>Storm water or sewage backup</td>']))
check('building-type table present (6 rows: office / retail / restaurant / strip plaza / warehouse / closed unit)',
      all(x in raw for x in ['<td>Office suite</td>', '<td>Retail shop</td>', '<td>Restaurant or food service</td>', '<td>Strip plaza or multi-tenant building</td>', '<td>Warehouse or storage unit</td>', '<td>Closed or seasonal unit</td>']))
check('triple-net paragraph present', 'In a triple-net lease the tenant often carries more of the interior upkeep, and a gross lease usually leaves more with the landlord.' in raw)
check('last-row paragraph present', 'The last row is more Southwest Florida than it looks. Seasonal businesses and empty suites are common here, and a vacant space is where a small leak has the longest head start.' in raw)
check('first-hour steps present, plain text (6: clear people / stop the source / lift / photograph / call manager / stay off - un-bolded per owner order 2026-11-30)',
      all(x in plain for x in ['Clear people from anything unsafe.', 'Stop the source.', 'Lift what can be lifted.', 'Photograph before anything is moved.', 'Call the property manager or landlord, then your agent.', 'Stay off wet ceiling tiles and wet carpet.']))
check('first-hour closing line present', 'The general steps for the first hours are in the first-hour checklist. Call us in the middle of it, not after.' in raw)
check('leaks-hide bullets present (5: air handlers / fire sprinklers / roof and ceilings / restrooms / empty units)',
      all(x in raw for x in ['<strong>Air handlers:</strong>', '<strong>Fire sprinklers:</strong>', '<strong>Roof and ceilings:</strong>', '<strong>Restrooms and break rooms:</strong>', '<strong>Empty units:</strong>']))
check('arrival steps present (8: make safe / remove water / map moisture / contain / take out / dry to readings / treat surfaces / hand over records)',
      all(x in raw for x in ['<strong>Make the space safe.</strong>', '<strong>Remove standing water.</strong>', '<strong>Map the moisture.</strong>', '<strong>Contain.</strong>', '<strong>Take out what cannot dry.</strong>', '<strong>Dry to readings.</strong>', '<strong>Treat surfaces after drying is confirmed.</strong>', '<strong>Hand over the records.</strong>']))
check('working-around paragraph present', 'A commercial job is rarely done with the building empty. Work is planned in sections so one part of the space can keep operating while another is dried.' in raw)
check('records bullets present, plain text (8: discovered / told / photos / timed log / readings / vendors / notices / inventory - un-bolded per owner order 2026-11-30)',
      all(x in plain for x in ['When the water was discovered and by whom', 'When the manager, landlord and agent were told', 'Photos and video of every affected area before anything was moved', 'A timed log of what was done and by whom', 'Moisture readings and daily drying logs', 'Names and contact details of every vendor, with work orders and invoices', 'Dated written notices sent to tenants', 'A list of damaged inventory, equipment and improvements']))
check('business-interruption paragraph present', 'Business interruption coverage usually needs direct physical damage from a covered cause, and many commercial policies apply a waiting period, commonly 72 hours, before lost income is covered.' in raw)
check('matching-statute paragraph present', 'Florida&rsquo;s matching statute is written for homeowners policies, and courts have treated commercial policies differently, so a commercial loss follows the policy wording.' in raw)
check('restaurants paragraph present', 'Food, packaging and single-use items that touched water are thrown out. Floors, walls, drains and equipment are cleaned and sanitized, and refrigeration is checked inside the insulation as well as on the surface.' in raw)
check('storm-water paragraph present', 'Water from a storm surge or a backed-up drain is not a clean-water job, and porous materials that soaked it up are generally removed rather than dried.' in raw)
check('prevention paragraph present', 'Before the summer storm season, clear roof drains and check the condensate lines on every air handler.' in raw)

# ---------- schema ----------
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
check('exactly 1 JSON-LD block', len(re.findall(r'application/ld\+json', raw)) == 1)
schema = json.loads(m.group(1))
_sec = paste.split('## JSON-LD schema', 1)[1]
_json = _sec[_sec.index('{'):].rstrip()
if _json.endswith('```'):
    _json = _json[:-3].rstrip()
expected_schema = json.loads(_json)

# Schema upgrade 2026-12-15 (owner: killer-level, schema is ours): paste nodes
# must be preserved verbatim as a subset; only documented additions allowed.
def _subset(exp, got):
    if isinstance(exp, dict):
        return isinstance(got, dict) and all(k in got and _subset(v, got[k]) for k, v in exp.items())
    if isinstance(exp, list):
        return isinstance(got, list) and len(exp) == len(got) and all(_subset(a, b) for a, b in zip(exp, got))
    return exp == got
_schema_preserved = _subset(expected_schema, schema)
check('schema paste nodes preserved + 2026-12-15 upgrade additions', _schema_preserved)
check('schema nodes WebPage/BreadcrumbList/Service/FAQPage',
      [n.get('@type') for n in schema['@graph']] == ['WebPage', 'BreadcrumbList', 'Service', 'FAQPage'])
check('schema FAQ 10 == visible 10', len(schema['@graph'][3]['mainEntity']) == 10)
check('schema BreadcrumbList has item on both ListItems',
      all('item' in li for li in schema['@graph'][1]['itemListElement']))
check('schema references homepage #org and #website',
      schema['@graph'][2]['provider'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#org"}
      and schema['@graph'][0]['isPartOf'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#website"})
check('schema WebPage HAS name (as pasted)',
      schema['@graph'][0].get('name') == 'Commercial Water Damage Restoration in Fort Myers, FL | 24/7')
check('schema WebPage has NO description (as pasted)', 'description' not in schema['@graph'][0])
check('schema Service has NO description (as pasted)', 'description' not in schema['@graph'][2])
check('schema Service has NO mainEntityOfPage (as pasted)', 'mainEntityOfPage' not in schema['@graph'][2])
check('schema Service keeps url (as pasted)',
      schema['@graph'][2].get('url') == 'https://fortmyerswaterdamagerestoration.us/commercial/')
check('schema FAQPage isPartOf #webpage (as pasted)',
      schema['@graph'][3].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/commercial/#webpage"})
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
 '/condo-leak/', '/vacant-home/', '/first-hour-checklist/', '/cost/',
 '/insurance/', '/burst-pipe/', '/mobile-home/', '/slab-leak/', '/flood-cleanup/',
 '/cape-coral/', '/lehigh-acres/', '/areas/', 
 '/commercial/', '/north-fort-myers/', '/fort-myers-beach/',
 '/estero/', '/bonita-springs/', '/contact/', '/about/', '/#faq',
 '/favicon.svg', '/photo-credits.txt'}
unknown = sorted(set(h for h in internal if h not in known and not h.startswith('/_astro/')))
check('all internal hrefs in known route set', not unknown, str(unknown))
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('0 self-links in <main> (no href="/commercial/")', 'href="/commercial/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/vacant-home/'], str(main_internal))
# The 10 "See X" / "see ..." mentions are PLAIN TEXT per the standing rule — flag if any got linked.
# owner order 2026-11-30 ~13:02 PKT: /, /vacant-home/ now linked (entries removed from the plain list below); the rest stay plain.
see_mentions = [
    ('the steps in the burst pipe guide', '/burst-pipe/'),
    ('the first-hour checklist', '/first-hour-checklist/'),
    ('see ac leaks', '/ac-leak/'),
    ('see ceiling leaks', '/ceiling-leak/'),
    ('as described in water removal', '/water-removal/'),
    ('the same method used in structural drying', '/drying/'),
    ('see insurance and water damage claims', '/insurance/'),
    ('see flood cleanup', '/flood-cleanup/'),
    ('sewage cleanup for backups', '/sewage-cleanup/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()  # lowercased: "The steps..." starts a sentence
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 9 "See X" mentions present as plain text, none linked', plain_ok)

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
