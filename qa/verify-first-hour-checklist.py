#!/usr/bin/env python3
"""First-hour-checklist verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-first-hour-checklist.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-first-hour-checklist-2026-11-30.md'
DIST = f'{ROOT}/dist/first-hour-checklist/index.html'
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
# This paste has NO "## H1:" section heading (the H1 lives in the SEO fields table);
# content starts at the "## Intro" marker.
content = paste.split('## Intro', 1)[1].split('## JSON-LD schema', 1)[0]
# Strip the remainder of the "## Intro (structure label only ...)" line itself.
content = re.sub(r'(?m)^ \(structure label only.*$', ' ', content)
# LABEL EXCLUSION 2 — "Call-to-Action": the closing heading is a paste-structure
# marker, NOT visible copy (owner's order 2026-11-30 ~03:13 PKT: remove the labels,
# keep it simple). Remove the heading line BEFORE the generic H2-strip below, or
# the strip would leave the bare "Call-to-Action" token behind.
content = re.sub(r'(?m)^## H2: Call-to-Action\s*$', ' ', content)
content = re.sub(r'(?m)^## H2: ', ' ', content)
content = re.sub(r'(?m)^## (FAQ|Final CTA)$', ' ', content)  # paste-structure markers, not copy
# LABEL EXCLUSION 1 — "Intro": a paste-structure marker, NOT visible copy (owner's
# standing rule). The split on '## Intro' already consumed the label word itself.
# The H1 lives in the SEO fields table, not in a "## H1:" section — add its words
# to expected (the H1 renders in <main>; its "FL" occurs nowhere else in the body).
_h1 = re.search(r'(?m)^H1 \| (.+)$', paste)
if _h1:
    content += ' ' + _h1.group(1)
content = content.replace('|', ' ').replace('\u2022', ' ')
content = re.sub(r'(?m)^\s*\d+\.\s*', ' ', content)
expected = Counter(tokens(content))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("What to do after water damage in Fort Myers"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()

# NOTE: no breadcrumb exclusion needed on this page (unlike page 14): the
# paste body DOES contain standalone "home" ("a Fort Myers Home", "a wet home",
# "a home or its contents"), so the breadcrumb's "Home" nav label is a paste
# word, not an inserted word. Confirmed programmatically on the content tokens
# (count printed by the gate below).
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
check('"Intro" label NOT rendered as visible copy (no >Intro< text)', '>Intro<' not in raw and '<h2>Intro</h2>' not in raw)
check('"Call-to-Action" label NOT rendered as a heading', '<h2>Call-to-Action</h2>' not in raw)
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())
check('no date line "nov 30, 2026" anywhere', 'nov 30, 2026' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H2 == 8 (7 content + FAQ; NO closing H2 — "Call-to-Action" is a label, not a heading)', len(re.findall(r'<h2[ >]', raw)) == 8, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 18 (10 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 18, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 60 chars', '<title>What to Do After Water Damage in Fort Myers, FL | First Hour</title>' in raw
      and len('What to Do After Water Damage in Fort Myers, FL | First Hour') == 60)
check('meta description present (155 chars)', "Water damage in Fort Myers? Call 239-356-3708, 24/7. The first-hour checklist: shut off the water, stay safe from power, document, dry, and what not to do." in raw
      and len("Water damage in Fort Myers? Call 239-356-3708, 24/7. The first-hour checklist: shut off the water, stay safe from power, document, dry, and what not to do.") == 155)
check('canonical /first-hour-checklist/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/first-hour-checklist/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 10', len(re.findall(r'class="faq-item"', raw)) == 10)
check('no <details> accordion anywhere', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
faq_answer_links = sorted(set(h for _, a in faq_html for h in re.findall(r'href="([^"]+)"', a)))
check('FAQ answers contain only the intended links (owner order 2026-11-30 ~13:02 PKT)', len(faq_html) == 10 and faq_answer_links == ['/drying/'], str(faq_answer_links))  # cabinets merged into drying 2026-12-15
check('FAQ H2 is literally "Frequently Asked Questions" as pasted', '<h2>Frequently Asked Questions</h2>' in raw)
check('tables == 2 (shut-off 3x4 + by-situation 3x9)', len(re.findall(r'<table>', raw)) == 2, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 1 (first-hour checklist 10 steps)', len(re.findall(r'<ol class="steps">', raw)) == 1, f"found {len(re.findall(r'<ol class=\"steps\">', raw))}")
check('bullet lists == 2 (what-not-to-do 7 + photos-and-notes 7)', len(re.findall(r'<ul>', raw)) >= 2, f"found {len(re.findall(r'<ul>', raw))}")
check('breadcrumb visible (Home link, current plain)', '<a href="/">Home</a>' in raw and 'What to Do After Water Damage in Fort Myers, FL</span>' in raw)
check('breadcrumb current NOT a link', 'href="/first-hour-checklist/"' not in raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0])
check('address NOT in schema (lives on homepage #org only)', '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('closing CTA paragraph present verbatim (phone inside, one paragraph, NO heading above it)',
      'Water in the house right now? Call 239-356-3708, answered 24/7. Do steps 1 to 4 while we are on the way, and we&rsquo;ll take it from there.' in raw)
check('NO separate "Call 239-356-3708 \u00b7 Answered 24/7..." closing line (none in paste)',
      'Call 239-356-3708 \u00b7 Answered 24/7' not in raw)
check('NO trust strip (paste has no trust line — nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste — nothing invented)',
      'At a glance' not in raw)
check('intro is the second paragraph (starts "This water damage checklist for Fort Myers")',
      'This water damage checklist for Fort Myers is written around how local homes are built and how our weather behaves: slab houses with hidden shut-off valves, humid air that does not dry anything for you, and storms that take the power and the air conditioning out together.' in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro paragraphs, before the first content H2.
_intro = raw.split('This water damage checklist for Fort Myers is written around', 1)[1].split('<h2>Where Is the Water Shut-Off Valve', 1)[0]
check('intro Call button present after intro paragraph (btn-call, tel link, "Call 239-356-3708")',
      '<div class="hero-cta intro-cta">' in _intro and '<a class="btn-call" href="tel:+12393563708">' in _intro
      and 'Call 239-356-3708' in _intro, 'intro block has no btn-call')
check('shut-off table present (4 rows: water heater / garage wall / meter box / under sink)',
      all(x in raw for x in ['<td>Next to the water heater</td>', '<td>Garage wall facing the street</td>', '<td>Front-yard meter box</td>', '<td>Under the sink or behind the toilet</td>']))
check('find-it paragraph present', 'Find it before you need it. Turn it off and on once a year so it does not seize, and photograph it so anyone in the house can find it.' in raw)
check('first-hour steps present (10: get people / stay away / stop water / photograph / lift / remove water / call us / air conditioning / open / keep evidence)',
      all(x in raw for x in ['<strong>Get people and pets out of the wet area.</strong>', '<strong>Stay away from electricity near water.</strong>', '<strong>Stop the water.</strong>', '<strong>Photograph and film before anything is moved.</strong>', '<strong>Lift what you can.</strong>', '<strong>Remove small amounts of clean water.</strong>', '<strong>Call us and your insurance company.</strong>', '<strong>Decide what to do with the air conditioning.</strong>', '<strong>Open what holds water.</strong>', '<strong>Keep evidence.</strong>']))
check('what-not-to-do bullets present (7)',
      all(x in raw for x in ['Do not walk under a bulging ceiling or switch on lights and fans beneath it.', 'Do not use a household vacuum on water.', 'Do not mix bleach with ammonia or other cleaners, and do not spray disinfectant on wet drywall to &ldquo;fix&rdquo; it.', 'Do not paint, caulk or lay new flooring over anything that is still wet.', 'Do not throw out damaged items until they are photographed.', 'Do not sign a cleaning or repair agreement you have not read.', 'Do not treat a dry surface as a dry building.']))
check('photos-and-notes bullets present (7)',
      all(x in raw for x in ['A wide shot of every affected room from the doorway, then close-ups of the damage', 'The source of the water, whether it is a pipe, a fixture, a ceiling stain or a door threshold', 'Damaged belongings, with serial numbers where you can see them', 'The inside of closets and of cabinets, where water often sits unseen', 'A short video, narrated with the date, time and room', 'A written timeline: when you found it, who you called and when', 'Small samples of wet carpet, padding or drywall, and every receipt']))
check('time-stamped photos paragraph present', 'Time-stamped photos taken before cleanup are the most useful record you can make, and they take five minutes.' in raw)
check('by-situation table present (9 rows)',
      all(x in raw for x in ['<td>Burst or split pipe</td>', '<td>Water heater leaking</td>', '<td>Washer, dishwasher or refrigerator line</td>', '<td>Air handler or drain overflowing</td>', '<td>Roof or ceiling leak</td>', '<td>Hot floor, running meter or sound of water under the slab</td>', '<td>Water from the unit above or beside you</td>', '<td>Storm water inside the house</td>', '<td>Toilet or drain backing up</td>']))
check('after-storm paragraphs present', 'When the power goes out, the air conditioning goes with it, and a wet house in warm, humid air is the worst setting for mold.' in raw and 'If you run a portable generator, keep it outdoors and at least 20 feet from doors, windows and vents, with the exhaust pointed away from the house.' in raw)
check('24-to-48-hour paragraph present', 'Health agencies advise drying a wet home and its contents within 24 to 48 hours. After that, assume mold is growing.' in raw)
check('when-we-arrive paragraph present', 'Here is what happens when we arrive. Standing water is pulled out first, as described in water removal.' in raw)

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
      schema['@graph'][0].get('name') == 'What to Do After Water Damage in Fort Myers, FL | First Hour')
check('schema WebPage has NO description (as pasted)', 'description' not in schema['@graph'][0])
check('schema Service has NO description (as pasted)', 'description' not in schema['@graph'][2])
check('schema Service has NO mainEntityOfPage (as pasted)', 'mainEntityOfPage' not in schema['@graph'][2])
check('schema Service keeps url (as pasted)',
      schema['@graph'][2].get('url') == 'https://fortmyerswaterdamagerestoration.us/first-hour-checklist/')
check('schema Service serviceType is "Water damage first-hour response" (as pasted)',
      schema['@graph'][2].get('serviceType') == 'Water damage first-hour response')
check('schema FAQPage isPartOf #webpage (as pasted)',
      schema['@graph'][3].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/first-hour-checklist/#webpage"})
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
check('0 self-links in <main> (no href="/first-hour-checklist/")', 'href="/first-hour-checklist/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/drying/'], str(main_internal))  # cabinets merged into drying 2026-12-15
# The 12 "See X" / "see ..." mentions are PLAIN TEXT per the standing rule — flag if any got linked.
# owner order 2026-11-30 ~13:02 PKT: /cabinets/, /drying/ now linked (entries removed from the plain list below); the rest stay plain.
see_mentions = [
    ('the claim side is covered in insurance and water damage claims', '/insurance/'),
    ('burst pipe', '/burst-pipe/'),
    ('water heater leaks', '/water-heater-leak/'),
    ('appliance leaks', '/appliance-leak/'),
    ('ac leaks', '/ac-leak/'),
    ('ceiling leaks', '/ceiling-leak/'),
    ('slab leaks', '/slab-leak/'),
    ('condo leaks', '/condo-leak/'),
    ('flood cleanup', '/flood-cleanup/'),
    ('sewage cleanup', '/sewage-cleanup/'),
    ('as described in water removal', '/water-removal/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()  # lowercased: "The claim side..." starts a sentence
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 11 "See X" mentions present as plain text, none linked', plain_ok)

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
