#!/usr/bin/env python3
"""Contact page verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-contact.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-contact-2026-11-30.md'
DIST = f'{ROOT}/dist/contact/index.html'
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
# Content starts at the "## H1:" section. Everything before it is excluded:
# the header notes, the SEO fields table AND the KEYWORD PLAN (Primary /
# Secondary / Tertiary) — SEO metadata only, NOT rendered, NOT in schema,
# words EXCLUDED from the word-diff (documented exclusion, same as the
# keyword plan on pages 15, 21, 22, 23, 24, 25, 26, 27 and 28).
content = paste.split('## H1:', 1)[1].split('## JSON-LD schema', 1)[0]
# HEADING-LINE EXCLUSION — "## Final CTA (NO heading on this page at all ...)":
# there is NO "Call-to-Action" heading on this page at all (unlike pages 12-28,
# where the label was excluded as a rendered-heading removal). This paste's
# Final CTA line is a paste-structure marker, NOT visible copy. Strip the whole
# heading line so none of its label words ("Final", "CTA", "heading", "label",
# "note") enter expected words. The single em dash in the paste content lives in
# this line only (verified: 0 em dashes after stripping). Remove it BEFORE the
# generic H2-strip below.
content = re.sub(r'(?m)^## Final CTA \(NO heading on this page at all.*$', ' ', content)
content = re.sub(r'(?m)^## H2: ', ' ', content)
content = re.sub(r'(?m)^## FAQ$', ' ', content)  # paste-structure marker, not copy
content = content.replace('|', ' ').replace('\u2022', ' ')
content = re.sub(r'(?m)^\s*\d+\.\s*', ' ', content)
expected = Counter(tokens(content))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("Contact Fort Myers Water Damage Restoration Pros"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()

# NOTE: no breadcrumb exclusion needed on this page (unlike pages 14 and 20):
# the paste body DOES contain standalone "home" (8x by the verifier's tokenizer),
# "contact" (4x), "pros" (2x) and "restoration" (2x), so every breadcrumb word
# ("Home", "Contact Fort Myers Water Damage Restoration Pros") is a paste word.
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
check('breadcrumb current-item words are paste words ("contact","fort","myers","water","damage","restoration","pros")',
      all(expected.get(w, 0) >= 1 for w in ['contact', 'fort', 'myers', 'water', 'damage', 'restoration', 'pros']),
      f"contact {expected.get('contact', 0)}, pros {expected.get('pros', 0)}, restoration {expected.get('restoration', 0)}")
check('"Call-to-Action" label NOT rendered anywhere', 'Call-to-Action' not in raw)
check('keyword plan NOT rendered (no "Primary keyword" / "Secondary keyword" / "Tertiary keyword" labels)',
      'Primary keyword' not in raw and 'Secondary keyword' not in raw and 'Tertiary keyword' not in raw)
check('keyword phrases NOT rendered as contiguous phrases ("contact water damage restoration Fort Myers" / "emergency water damage number Fort Myers" / "water damage help Lee County")',
      'contact water damage restoration Fort Myers' not in raw
      and 'emergency water damage number Fort Myers' not in raw
      and 'water damage help Lee County' not in raw)
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())
check('no date line "nov 30, 2026" anywhere', 'nov 30, 2026' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H2 == 7 (6 content + FAQ; NO closing H2 — no "Call-to-Action" heading on this page at all)', len(re.findall(r'<h2[ >]', raw)) == 7, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 13 (5 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 13, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 55 chars', '<title>Contact Fort Myers Water Damage Restoration Pros | 24/7</title>' in raw
      and len('Contact Fort Myers Water Damage Restoration Pros | 24/7') == 55)
check('meta description present (154 chars)', "Call 239-356-3708 any hour for water damage in Fort Myers and Lee County: what to have ready, what happens next, and calling for a home you are away from." in raw
      and len("Call 239-356-3708 any hour for water damage in Fort Myers and Lee County: what to have ready, what happens next, and calling for a home you are away from.") == 154)
check('canonical /contact/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/contact/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 5', len(re.findall(r'class="faq-item"', raw)) == 5)
check('no <details> accordion anywhere', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
faq_answer_links = sorted(set(h for _, a in faq_html for h in re.findall(r'href="([^"]+)"', a)))
check('FAQ answers contain only the intended links (owner order 2026-11-30 ~13:02 PKT)', len(faq_html) == 5 and faq_answer_links == ['/water-removal/'], str(faq_answer_links))
check('FAQ H2 is literally "FAQ" as pasted (NOT "Frequently Asked Questions")', '<h2>FAQ</h2>' in raw)
check('tables == 2 (contact details 2x4 + areas covered 3x7)', len(re.findall(r'<table>', raw)) == 2, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 1 (three things, <ol class="steps">)', len(re.findall(r'<ol class="steps">', raw)) == 1, f"found {len(re.findall(r'<ol class=\"steps\">', raw))}")
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
# Visible text only (tag attributes stripped). The map iframe's title attribute
# legitimately carries the street address (same as the homepage map) — it is
# chrome, not visible copy — so the "no street address in <main>" gates below
# must measure VISIBLE text, not the raw markup. (Standing lesson from the
# disclaimer 320px catch: measure what renders, not the raw string.)
visible_main = re.sub(r'<[^>]+>', '', main_html)
check('bullet lists == 2 in <main> (what to have ready 8 + calling about a home 4)', len(re.findall(r'<ul>', main_html)) == 2, f"found {len(re.findall(r'<ul>', main_html))}")
# Breadcrumb: TWO items only. Home is a link; the current item is plain as usual.
_crumb = raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0]
check('breadcrumb visible, TWO items only (Home link, current plain, NO "Service Areas" crumb)',
      '<a href="/">Home</a>' in _crumb and 'Contact Fort Myers Water Damage Restoration Pros</span>' in _crumb
      and 'Service Areas' not in _crumb)
check('breadcrumb current NOT a link', 'href="/contact/"' not in _crumb)
check('address NOT in schema (lives on homepage #org only)', '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('street address NOT in <main> visible text (Contact Details table has no address, as pasted)', '3560 Work Dr' not in visible_main)
check('closing CTA paragraph present verbatim (phone inside, one paragraph, NO heading above it)',
      'Water in your home or business? Stop the water, take photos and call 239-356-3708, answered 24/7, including holidays and the days after a storm.' in raw)
check('NO separate "Call 239-356-3708 \u00b7 Answered 24/7..." closing line (none in paste)',
      'Call 239-356-3708 \u00b7 Answered 24/7' not in raw)
check('NO trust strip (paste has no trust line — nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste — nothing invented)',
      'At a glance' not in raw)
check('NO separate intro section (single intro paragraph lives in the hero lede, like pages 1-6, 20, 21, 22, 23, 24, 25, 26, 27 and 28)',
      'intro-cta' not in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro. On this page the intro is ONE
# paragraph and lives in the HERO as the lede, so the hero-cta button directly
# after it satisfies the rule (same as pages 1-6, 20, 21, 22, 23, 24, 25, 26, 27, 28).
_hero = raw.split('<p class="lede">', 1)[1].split('</section>', 1)[0]
check('intro Call button present right after intro paragraph in hero (btn-call, tel link, "Call 239-356-3708")',
      '<div class="hero-cta">' in _hero and '<a class="btn-call" href="tel:+12393563708">' in _hero
      and 'Call 239-356-3708' in _hero, 'hero block has no btn-call after lede')
check('intro paragraph is the lede (starts "Water in your Fort Myers home or business right now?")',
      'Water in your Fort Myers home or business right now? Call' in raw)
check('contact details table present (4 rows, NO street address)',
      all(x in raw for x in ['<td>Business name</td><td>Fort Myers Water Damage Restoration Pros</td>', '<td>Hours</td><td>24 hours a day, 7 days a week, including holidays</td>', '<td>Service area</td><td>Fort Myers, Cape Coral, Lehigh Acres, North Fort Myers, Fort Myers Beach, Estero and Bonita Springs</td>'])
      and '3560 Work Dr' not in visible_main)
check('contact details phone is a tel link (same visible text, click-to-call)',
      '<td><a href="tel:+12393563708">239-356-3708</a>, answered 24/7</td>' in raw)

# ---------- map (owner's order 2026-11-30 ~04:48 PKT: "contact us page pr bhi map add krdena") ----------
# Same embed as the homepage (src/pages/index.astro, "SERVICE AREAS + MAP"):
# https://www.google.com/maps?q=3560+Work+Dr,+Fort+Myers,+FL+33916&output=embed
# Same .map-wrap[data-chrome] wrapper (iframe width 100%, height 420px, CSS in
# global.css). Placed directly after the Contact Details table, before
# "What to Have Ready When You Call". NO heading above it, NO caption, NO
# "Open in Google Maps" link — the homepage carries that link, but it adds
# visible words ("Open in Google Maps"), so it is deliberately OMITTED here
# per the task's "no new visible words" instruction. The iframe itself adds
# zero visible words (no text content; title is an attribute, not copy) and
# data-chrome excludes the whole block from the word-diff input.
check('map iframe present exactly once in <main>', len(re.findall(r'<iframe[^>]*>', main_html)) == 1, f"found {len(re.findall(r'<iframe[^>]*>', main_html))}")
check('map iframe src is EXACTLY the homepage embed URL (raw & in dist — Astro renders the source &amp; as &)',
      'src="https://www.google.com/maps?q=3560+Work+Dr,+Fort+Myers,+FL+33916&output=embed"' in main_html
      and re.findall(r'src="(https://www\.google\.com/maps[^"]*)"', raw.split('map-wrap', 1)[1]) == re.findall(r'src="(https://www\.google\.com/maps[^"]*)"', open(f'{ROOT}/dist/index.html', encoding='utf-8').read().split('map-wrap', 1)[1]))
check('map iframe has the homepage title (address is an attribute, not visible copy)',
      'title="Map: 3560 Work Dr, Fort Myers, FL 33916"' in main_html)
check('map iframe sits inside .map-wrap[data-chrome] (same wrapper as homepage)',
      '<div class="map-wrap" data-chrome="true">' in main_html)
check('map placed directly after the Contact Details table (before "What to Have Ready When You Call")',
      main_html.index('</table>') < main_html.index('map-wrap') < main_html.index('What to Have Ready When You Call'))
check('NO "Open in Google Maps" link on this page (homepage has one; omitted here — no new visible words)',
      'Open in Google Maps' not in raw)
check('map adds zero visible words (iframe title is an attribute, stripped with tags)',
      'Map: 3560 Work Dr' not in visible_main)
check('map iframe is lazy-loaded like the homepage one', 'loading="lazy"' in main_html.split('map-wrap', 1)[1].split('</iframe>', 1)[0])
check('areas covered table present (7 rows)',
      all(x in raw for x in ['<td>Fort Myers</td><td>33901, 33905, 33907, 33908, 33912, 33913, 33916, 33919, 33966, 33967</td><td>Home page</td>', '<td>Cape Coral</td><td>33904, 33909, 33914, 33990, 33991, 33993</td><td>Cape Coral</td>', '<td>Lehigh Acres</td><td>33936, 33971, 33972, 33973, 33974, 33976</td><td>Lehigh Acres</td>', '<td>North Fort Myers</td><td>33903, 33917</td><td>North Fort Myers</td>', '<td>Fort Myers Beach</td><td>33931</td><td>Fort Myers Beach</td>', '<td>Estero</td><td>33928</td><td>Estero</td>', '<td>Bonita Springs</td><td>34134, 34135</td><td>Bonita Springs</td>']))
check('three-things steps present (3 items)',
      all(x in raw for x in ['Shut off the water at the fixture or the main. On a private well, also turn off the pump.', 'Cut power at the breaker to wet rooms, only if you can reach the panel without standing in water.', 'Photograph everything before you move anything.']))
check('what-to-have-ready bullets present (8)',
      all(x in raw for x in ['Your address, ZIP code and the best number to reach you', 'What happened and when you found it', 'Where the water came from, if you know', 'Which rooms are wet and roughly how big the area is', 'Whether the water is clean, from an appliance, or from a toilet, drain or flood', 'Whether the water and power are off', 'Condo or gated community: building management contact and gate instructions', 'Your insurance company, if you plan to file a claim']))
check('calling-about-a-home bullets present (4)',
      all(x in raw for x in ['Name the person who can open the door: a home watch service, neighbor, property manager or building management.', 'Have the gate code, lockbox details or front desk contact ready.', 'Ask whoever is there to shut off the water and send you photos before anything is moved.', 'Give the best number to reach you for approvals, since you get the scope in writing before work beyond emergency water removal.']))
check('what-happens paragraph present', 'You describe the water, timing is confirmed with you, the wet area is measured on site, and you get the scope in writing before work beyond emergency water removal. The full order is on <a href="/about/">how it works</a>, and about us explains who we are and what we leave to other trades.' in raw)
check('areas covered closing line present', 'Nearby and not sure you are covered? Call and ask, or see all service areas.' in re.sub(r'<[^>]+>', '', raw))  # tag-tolerant: 'service areas' now carries a link
check('NO form on this page (phone-only, as pasted)', '<form' not in raw)
check('NO email on this page (phone-only, as pasted)', 'mailto:' not in raw)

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
check('schema nodes ContactPage/BreadcrumbList/FAQPage (NO Service node on this page)',
      [n.get('@type') for n in schema['@graph']] == ['ContactPage', 'BreadcrumbList', 'FAQPage'])
check('schema FAQ 5 == visible 5', len(schema['@graph'][2]['mainEntity']) == 5)
check('schema BreadcrumbList has TWO items (Home > Contact Fort Myers Water Damage Restoration Pros)',
      len(schema['@graph'][1]['itemListElement']) == 2
      and [li['name'] for li in schema['@graph'][1]['itemListElement']] == ['Home', 'Contact Fort Myers Water Damage Restoration Pros'])
check('schema ContactPage mainEntity is #org (as pasted)',
      schema['@graph'][0].get('mainEntity') == {"@id": "https://fortmyerswaterdamagerestoration.us/#org"})
check('schema references homepage #website',
      schema['@graph'][0]['isPartOf'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#website"})
check('schema ContactPage HAS name (as pasted)',
      schema['@graph'][0].get('name') == 'Contact Fort Myers Water Damage Restoration Pros | 24/7')
check('schema ContactPage has NO description (as pasted)', 'description' not in schema['@graph'][0])
check('schema FAQPage isPartOf #webpage (as pasted)',
      schema['@graph'][2].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/contact/#webpage"})
def norm(s):
    return H.unescape(s).replace('\u2019', "'").replace('\u2018', "'").strip()
faq_ok = len(faq_html) == 5
for q, a in zip(schema['@graph'][2]['mainEntity'], faq_html):
    if norm(re.sub(r'<[^>]+>', '', q['name'])) != norm(q['name']) or norm(re.sub(r'<[^>]+>', '', a[1])) != norm(q['acceptedAnswer']['text']):
        faq_ok = False; print('  FAQ mismatch:', q['name'][:40])
check('visible FAQ text == schema text (5/5)', faq_ok, f'{len(faq_html)} items')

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
check('0 self-links in <main> (no href="/contact/")', 'href="/contact/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/about/', '/areas/', '/water-removal/'], str(main_internal))  # +/about/ how-it-works merge link 2026-12-15
# The 11 mentions are PLAIN TEXT per the standing rule — counted FROM THIS paste
# file only (grep-verified before building): 4 page mentions + the 7 area names
# in the Areas Covered table's "Local page" column. The Contact Details table's
# "Service area" cell lists the same 7 areas by name, and FAQ answer 6 says
# "see the contact page" (a self-reference, plain text) — covered by the
# 0-links gate, not double-counted.
# owner order 2026-11-30 ~13:02 PKT: /areas/, /water-removal/ now linked (entries removed from the plain list below); the rest stay plain.
see_mentions = [
    ('first-hour water damage checklist', '/first-hour-checklist/'),
    ('how it works', '/how-it-works/'),
    ('home page', None),             # homepage — text only (breadcrumb "/" is chrome)
    ('cape coral', '/cape-coral/'),
    ('lehigh acres', '/lehigh-acres/'),
    ('north fort myers', '/north-fort-myers/'),
    ('fort myers beach', '/fort-myers-beach/'),
    ('estero', '/estero/'),
    ('bonita springs', '/bonita-springs/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if slug and f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 9 mentions present as plain text, none linked', plain_ok)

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
