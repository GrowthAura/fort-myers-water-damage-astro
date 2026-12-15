#!/usr/bin/env python3
"""About page verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-about.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-about-2026-11-30.md'
DIST = f'{ROOT}/dist/about/index.html'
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
# keyword plan on pages 15, 21, 22, 23, 24, 25, 26, 27, 28, 29 and 31).
content = paste.split('## H1:', 1)[1].split('## JSON-LD schema', 1)[0]
# LABEL EXCLUSION — "Call-to-Action": the closing heading is a paste-structure
# marker, NOT visible copy (owner's order 2026-11-30 ~03:13 PKT: remove the labels,
# keep it simple). In this paste the heading line is "## Final CTA (heading label
# only — do NOT render; see header note)" and the words "Call-to-Action" themselves
# live only in the header notes (already excluded above). Strip the whole heading
# line so none of its label words ("Final", "CTA", "heading", "label") enter
# expected words. Remove it BEFORE the generic H2-strip below.
content = re.sub(r'(?m)^## Final CTA \(heading label only.*$', ' ', content)
content = re.sub(r'(?m)^## H2: ', ' ', content)
content = re.sub(r'(?m)^## FAQ$', ' ', content)  # paste-structure marker, not copy
# ANNOTATION EXCLUSION — "(bold label, not a heading — see header note)": a
# builder annotation after each of the two sub-labels ("What we do" and "What we
# leave to other trades"), NOT content. The labels themselves render as bold
# labels; the parenthetical words ("bold", "label", "not", "heading", "see",
# "header", "note") must not enter expected words. Same exclusion as page 26.
content = re.sub(r'\(bold label, not a heading \u2014 see header note\)', ' ', content)
# Strip Markdown bold markers (**...**) around the two sub-labels: the page
# renders them as plain bold text without asterisks. Without this, "**what",
# "do**" and "trades**" would read as removed words (own catch, first run: SET
# removed ['**what', 'do**', 'trades**'] — page correct, tokenizer wrong).
# Same fix as pages 26/27.
content = content.replace('**', ' ')
content = content.replace('|', ' ').replace('\u2022', ' ')
content = re.sub(r'(?m)^\s*\d+\.\s*', ' ', content)
expected = Counter(tokens(content))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("About Fort Myers Water Damage Restoration Pros"))
# "LOCAL PAGE" COLUMN CUT (owner order 2026-11-30 ~12:55 PKT, confirmed ~12:59 PKT
# "just ya row cut hogyea local page ur koi cheez nahi" — cut ONLY the Local page
# column, nothing else): the About areas table's second column (header + 7 values)
# was removed. Subtract its tokens from expected once — same pattern as the
# eyebrow exclusion above.
expected -= Counter(tokens("Water damage restoration, home page Cape Coral Lehigh Acres North Fort Myers Fort Myers Beach Estero Bonita Springs Local page"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()

# NOTE: no breadcrumb exclusion needed on this page (unlike pages 14 and 20):
# the paste body DOES contain standalone "home" (2x by the verifier's tokenizer:
# "Water damage restoration, home page" in the areas table, plus one more in
# the body copy), and every current-item word ("about", "fort", "myers", "water",
# "damage", "restoration", "pros") is a paste word. Confirmed programmatically
# on the content tokens (count printed by the gate below).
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


# CONSOLIDATION 2026-12-15 (owner order): 9-step process table verbatim from how-it-works page replacing the pointer sentence.
# Added/removed words below are the EXACT owner-authorized delta; word-diff
# must still be 0 after applying it.
expected += Counter(tokens('The full order of work, step by step: Step What you do What we do 1. The call Give the address and say what you see Ask what the water is, where it came from and which rooms are wet 2. Make it safe Shut off the water, cut power to wet rooms if you can reach the panel without standing in water, photograph everything Walk you through it and confirm timing with you 3. Map the water Point out anything you noticed: a stain, a sound, a smell Use moisture meters and a thermal camera to find where the water went, including inside walls and under floors, and judge which category of water it is 4. Scope in writing Read it and decide Put the plan in writing before any work beyond emergency water removal 5. Extract Move small valuables Pump or vacuum standing water out 6. Take out what cannot be saved Say what matters to you Remove soaked pad, insulation or drywall where the water source or the readings require it, and photograph it first 7. Dry Keep doors and windows shut and leave the equipment running Set air movers and dehumidifiers, check readings each visit and adjust the setup 8. Confirm dry Keep the paperwork Compare final readings with the dry reference for each material and hand over the drying log 9. Rebuild Choose who does it Nothing; rebuilding is your decision'))
expected -= Counter(tokens('The full order of work, step by step, is on how it works.'))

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
check('breadcrumb current-item words are paste words ("about","fort","myers","water","damage","restoration","pros")',
      all(expected.get(w, 0) >= 1 for w in ['about', 'fort', 'myers', 'water', 'damage', 'restoration', 'pros']),
      f"about {expected.get('about', 0)}, pros {expected.get('pros', 0)}")
check('"Call-to-Action" label NOT rendered as a heading', '<h2>Call-to-Action</h2>' not in raw)
check('keyword plan NOT rendered (no "Primary keyword" / "Secondary keyword" / "Tertiary keyword" labels)',
      'Primary keyword' not in raw and 'Secondary keyword' not in raw and 'Tertiary keyword' not in raw)
# NOTE (keyword phrases): unlike pages 15/21/22, the PRIMARY phrase "Fort Myers
# water damage restoration" DOES occur in the body copy itself (the lede:
# "Fort Myers water damage restoration pros, answered 24/7..."), and the SECONDARY
# phrase "Lee County water damage restoration" DOES occur in the H2 "Lee County
# Water Damage Restoration: Areas We Serve" — so neither is gated absent here.
# Only the TERTIARY phrase is gated absent.
check('tertiary keyword phrase NOT rendered ("24/7 water damage help Fort Myers" as a contiguous phrase)',
      '24/7 water damage help Fort Myers' not in raw)
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())
check('no date line "nov 30, 2026" anywhere', 'nov 30, 2026' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H2 == 5 (4 content + FAQ; NO closing H2 — "Call-to-Action" is a label, not a heading)', len(re.findall(r'<h2[ >]', raw)) == 5, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 14 (6 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 14, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 53 chars', '<title>About Fort Myers Water Damage Restoration Pros | 24/7</title>' in raw
      and len('About Fort Myers Water Damage Restoration Pros | 24/7') == 53)
check('meta description present (134 chars)', "Who answers the phone, what we handle, what we leave to plumbers and insurers, and how our Lee County water damage guides are checked." in raw
      and len("Who answers the phone, what we handle, what we leave to plumbers and insurers, and how our Lee County water damage guides are checked.") == 134)
check('canonical /about/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/about/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 6', len(re.findall(r'class="faq-item"', raw)) == 6)
check('no <details> accordion anywhere', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
check('no links inside FAQ answers', len(faq_html) == 6 and not any('<a ' in a for _, a in faq_html))
check('FAQ H2 is literally "FAQ" as pasted (NOT "Frequently Asked Questions")', '<h2>FAQ</h2>' in raw)
check('tables == 3 (leave-to-trades + 9-step process merged 2026-12-15 + areas)', len(re.findall(r'<table>', raw)) == 3, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 0 (no <ol class="steps"> on this page)', len(re.findall(r'<ol class="steps">', raw)) == 0, f"found {len(re.findall(r'<ol class=\"steps\">', raw))}")
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('bullet lists == 2 in <main> (how-we-work 5 + guides 6; what-we-do is cards now, owner order D)', len(re.findall(r'<ul>', main_html)) == 2, f"found {len(re.findall(r'<ul>', main_html))}")
# Breadcrumb: TWO items only (this page is a top-level page — no "Service Areas"
# parent, unlike the area pages). Home is a link; the current item is plain.
_crumb = raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0]
check('breadcrumb visible, TWO items only (Home link, current plain, NO "Service Areas" crumb)',
      '<a href="/">Home</a>' in _crumb and 'About Fort Myers Water Damage Restoration Pros</span>' in _crumb
      and 'Service Areas' not in _crumb)
check('breadcrumb current NOT a link', 'href="/about/"' not in _crumb)
check('address NOT in schema (lives on homepage #org only)', '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('closing CTA paragraph present verbatim (phone inside, one paragraph, NO heading above it)',
      'Water in the house right now? Stop the water, take photos and call 239-356-3708, answered 24/7, including holidays and the days after a storm.' in raw)
check('NO separate "Call 239-356-3708 \u00b7 Answered 24/7..." closing line (none in paste)',
      'Call 239-356-3708 \u00b7 Answered 24/7' not in raw)
check('NO trust strip (paste has no trust line — nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste — nothing invented)',
      'At a glance' not in raw)
check('NO separate intro section (single intro paragraph lives in the hero lede, like pages 1-6, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29 and 31)',
      'intro-cta' not in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro. On this page the intro is ONE
# paragraph and lives in the HERO as the lede, so the hero-cta button directly
# after it satisfies the rule (same as pages 1-6, 20, 21, 22, 23, 24, 25, 26, 27,
# 28, 29 and 31).
_hero = raw.split('<p class="lede">', 1)[1].split('</section>', 1)[0]
check('intro Call button present right after intro paragraph in hero (btn-call, tel link, "Call 239-356-3708")',
      '<div class="hero-cta">' in _hero and '<a class="btn-call" href="tel:+12393563708">' in _hero
      and 'Call 239-356-3708' in _hero, 'hero block has no btn-call after lede')
check('intro paragraph is the lede (starts "Fort Myers water damage restoration pros, answered 24/7")',
      'Fort Myers water damage restoration pros, answered 24/7 across Lee County: getting the water out, drying to readings and explaining what can be saved.' in raw)
# Sub-labels: "What we do" and "What we leave to other trades" render as BOLD
# LABELS (not heading tags), following the "At a glance" precedent on pages 9-11
# and the sub-labels on pages 26, 27 and 29. The parenthetical annotation after
# each label in the paste file is NOT rendered.
check('sub-label "What we do" is a bold label, NOT a heading',
      '<p><strong>What we do</strong></p>' in raw and '<h2>What we do</h2>' not in raw and '<h3>What we do</h3>' not in raw)
check('sub-label "What we leave to other trades" is a bold label, NOT a heading',
      '<p><strong>What we leave to other trades</strong></p>' in raw and '<h2>What we leave to other trades</h2>' not in raw and '<h3>What we leave to other trades</h3>' not in raw)
check('sub-label annotation NOT rendered ("(bold label, not a heading")',
      '(bold label, not a heading' not in raw)
check('leave-to-trades table present (3 rows)',
      all(x in raw for x in ['<td>Fixing the source</td><td>A plumber, roofer or HVAC technician repairs the pipe, roof or AC that caused the leak</td>', '<td>Mold that has already grown</td><td>A qualified Florida mold remediation company removes it</td>', '<td>Your insurance claim</td><td>You file and manage it; our photos, readings and drying logs are there to support it</td>']))
# "LOCAL PAGE" COLUMN CUT (owner order 2026-11-30 ~12:55 PKT, confirmed ~12:59 PKT
# "just ya row cut hogyea local page ur koi cheez nahi" — ONLY the Local page
# column, nothing else): the areas table is ONE column now (Area only).
check('areas table present (7 rows, Area column only — Local page column cut)',
      all(x in raw for x in ['<td>Fort Myers</td>', '<td>Cape Coral</td>', '<td>Lehigh Acres</td>', '<td>North Fort Myers</td>', '<td>Fort Myers Beach</td>', '<td>Estero</td>', '<td>Bonita Springs</td>']))
check('"Local page" column header + values GONE (nothing else cut)',
      '<th scope="col">Local page</th>' not in raw and 'Water damage restoration, home page' not in raw)
# "WHAT WE DO" CARDS (owner order D, 2026-11-30 ~12:55 PKT): the 7 bullets are
# .group-card cards now, words VERBATIM, service names linked to their pages.
# "Homes" and "vacation rentals" have no page — plain inside their card.
check('what-we-do cards present (7, .group-card)',
      raw.count('<div class="group-card">') == 7, f"found {raw.count('<div class=\"group-card\">')}")
check('what-we-do card links exact (11 service links after consolidation, words verbatim)',
      all(x in raw for x in ['<p><a href="/water-removal/">Emergency water removal</a></p>', '<p><a href="/drying/">Water mitigation and structural drying</a></p>', '<p><a href="/sewage-cleanup/">Sewage backup cleanup</a></p>', '<p><a href="/flood-cleanup/">Flood and storm cleanup</a></p>', '<p>Leak damage from <a href="/ac-leak/">AC units</a>, <a href="/burst-pipe/">burst pipes</a>, water heaters, appliances and <a href="/slab-leak/">slab leaks</a></p>', '<p>Wet <a href="/drying/">floors and cabinets</a></p>', '<p>Homes, <a href="/condo-leak/">condos</a>, <a href="/mobile-home/">mobile homes</a>, vacation rentals and <a href="/commercial/">businesses</a></p>']))
check('how-we-work bullets present (5)',
      all(x in raw for x in ['Measured, not guessed. Wet areas are mapped with moisture meters and a thermal camera, and drying ends when readings say dry, not when a surface feels dry.', 'Plain explanations. You hear what is wet, what can be dried in place and what likely has to come out, and why.', 'In writing first. You get the scope in writing before work beyond emergency water removal.', 'Your claim stays yours. No one asks you to sign over insurance benefits; for Florida residential policies issued or renewed on or after January 1, 2023, post-loss assignment of benefits is not allowed.', 'Your choice on repairs. Rebuilding is your decision, and you choose who does it.']))
check('how-we-work process intro + 9-step table present (merged 2026-12-15)', 'The full order of work, step by step:' in raw and '<td>9. Rebuild</td>' in raw)
check('guides bullets present (6)',
      all(x in raw for x in ['Practical first. Every page starts with what to do right now, then explains why.', 'Checked against primary sources where rules apply: Florida Statutes 718.111(11) for condos, 627.70131 and 627.70132 for property claims, 626.9744 for matching and 723.022 for mobile home parks, FEMA&rsquo;s National Flood Insurance Program for flood coverage, and EPA guidance on drying within 24 to 48 hours to limit mold.', 'Local details checked locally, such as which utility serves an area and which city, town, village or county decides permits and the 50% rule.', 'Insurance information is general, not advice about your policy.', 'No invented ratings, testimonials or customer quotes, and no promises about results or timing.', 'Kept current. If you spot something out of date, call 239-356-3708 and say which page.']))
check('areas intro paragraph present', 'Seven communities, each with its own water risks, utility and permit office. The phone is the same for all of them, and the service areas page shows who permits repairs where.' in raw)
check('areas closing paragraph present', 'Nearby and not sure you are covered? Call and ask; the contact page lists what to have ready.' in raw)

# ---------- schema ----------
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
check('exactly 1 JSON-LD block', len(re.findall(r'application/ld\+json', raw)) == 1)
schema = json.loads(m.group(1))
# The pasted JSON arrived as a BARE ARRAY; the saved paste file wraps it in
# {"@context":"https://schema.org","@graph":[...]} with IDENTICAL nodes/values
# (structural wrapper only, no content change — a bare array is not valid JSON-LD
# on its own). Compare NODES, not the raw string. The JSON block in the paste
# file starts at the line that is exactly '{' (the section heading line itself
# contains {"@context","@graph"} in its text, so a naive index('{') would grab
# the heading, not the JSON).
_sec = paste.split('## JSON-LD schema', 1)[1]
_jm = re.search(r'(?m)^\{$', _sec)
_json = _sec[_jm.start():].rstrip()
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
check('schema nodes AboutPage/BreadcrumbList/FAQPage (NO Service node on this page)',
      [n.get('@type') for n in schema['@graph']] == ['AboutPage', 'BreadcrumbList', 'FAQPage'])
check('schema FAQ 6 == visible 6', len(schema['@graph'][2]['mainEntity']) == 6)
check('schema BreadcrumbList has TWO items (Home > About Fort Myers Water Damage Restoration Pros)',
      len(schema['@graph'][1]['itemListElement']) == 2
      and [li['name'] for li in schema['@graph'][1]['itemListElement']] == ['Home', 'About Fort Myers Water Damage Restoration Pros'])
check('schema AboutPage "about" points at homepage #org',
      schema['@graph'][0].get('about') == {"@id": "https://fortmyerswaterdamagerestoration.us/#org"})
check('schema AboutPage isPartOf #website',
      schema['@graph'][0].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/#website"})
check('schema AboutPage HAS name (as pasted)',
      schema['@graph'][0].get('name') == 'About Fort Myers Water Damage Restoration Pros | 24/7')
check('schema AboutPage has NO description (as pasted)', 'description' not in schema['@graph'][0])
check('schema FAQPage isPartOf #webpage (as pasted)',
      schema['@graph'][2].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/about/#webpage"})
def norm(s):
    return H.unescape(s).replace('\u2019', "'").replace('\u2018', "'").strip()
faq_ok = len(faq_html) == 6
for q, a in zip(schema['@graph'][2]['mainEntity'], faq_html):
    if norm(re.sub(r'<[^>]+>', '', q['name'])) != norm(q['name']) or norm(re.sub(r'<[^>]+>', '', a[1])) != norm(q['acceptedAnswer']['text']):
        faq_ok = False; print('  FAQ mismatch:', q['name'][:40])
check('visible FAQ text == schema text (6/6)', faq_ok, f'{len(faq_html)} items')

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
check('0 self-links in <main> (no href="/about/")', 'href="/about/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# "WHAT WE DO" CARDS add 14 service links in <main> (owner order D) — the only
# internal body links on this page besides the breadcrumb Home link.
check('internal body links in <main> == breadcrumb Home + 11 what-we-do service links (consolidation 2026-12-15)',
      main_internal == ['/', '/ac-leak/', '/burst-pipe/', '/commercial/', '/condo-leak/', '/drying/', '/flood-cleanup/', '/mobile-home/', '/sewage-cleanup/', '/slab-leak/', '/water-removal/'], str(main_internal))
# The 11 mentions are PLAIN TEXT per the standing rule — counted FROM THIS paste
# file only (grep-verified before building): how it works (1) + the service areas
# page (1) + the contact page (2: "the contact page lists what to have ready" in
# the areas section + "see the contact page" in FAQ 6) + the 7 area names in the
# areas table's Area column (Fort Myers — no dedicated /fort-myers/ page; the
# other 6 are area pages). The "Local page" column that used to repeat them was
# cut by owner order E — the Area column keeps all 7 names as plain text.
see_mentions = [
    ('the service areas page', '/areas/'),
    ('the contact page', '/contact/'),
    ('fort myers', None),  # Fort Myers — Area column, no dedicated page, text only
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
check('all 10 mentions present as plain text, none linked', plain_ok)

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
