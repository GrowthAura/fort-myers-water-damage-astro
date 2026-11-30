#!/usr/bin/env python3
"""Breadcrumb retrofit audit + full sweep helper (run from ~/workspace/fort-myers-astro).
Reads ONLY dist/ (fresh build). Prints:
  A. Breadcrumb audit: visible crumbs vs schema BreadcrumbList per page (34).
  B. Footer NAP consistency: address exactly once, brand/phone identical, tel: set.
  C. Footer links: every footer href resolves (dist exists / tel: correct).
  D. Sweep gates per page: H1==1, no <h2>Call-to-Action</h2>, no <details>,
     JSON-LD parse 0 errors, legal pages noindex + 0 JSON-LD, others no noindex.
Writes qa/audit-breadcrumb-sweep.json with the full machine-readable result.
"""
import json, re, hashlib, os
from html.parser import HTMLParser

DIST = 'dist'
ADDRESS = '3560 Work Dr, Fort Myers, FL 33916, USA'
BRAND = 'Fort Myers Water Damage Restoration Pros'
PHONE = '239-356-3708'
TEL = 'tel:+12393563708'

PAGES = [''] + ['water-removal', 'drying', 'sewage-cleanup', 'ac-leak', 'ceiling-leak',
 'condo-leak', 'cast-iron-pipe', 'vacant-home', 'burst-pipe', 'mobile-home', 'slab-leak',
 'flood-cleanup', 'water-heater-leak', 'appliance-leak', 'floors', 'cabinets', 'commercial',
 'north-fort-myers', 'fort-myers-beach', 'estero', 'bonita-springs', 'cape-coral',
 'lehigh-acres', 'areas', 'first-hour-checklist', 'cost', 'insurance', 'how-it-works',
 'about', 'contact', 'privacy-policy', 'terms', 'disclaimer']
LEGAL = {'privacy-policy', 'terms', 'disclaimer'}

def slug_label(s):
    return '(homepage)' if s == '' else '/' + s + '/'

def dist_path(s):
    return os.path.join(DIST, 'index.html') if s == '' else os.path.join(DIST, s, 'index.html')

class CrumbParser(HTMLParser):
    """Parses <p class='breadcrumb'> into ordered (text, href-or-None, is_current)."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_bc = False; self.crumbs = []
        self.cur_tag = None; self.cur_href = None; self.cur_current = False; self.buf = ''
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'p' and d.get('class') == 'breadcrumb':
            self.in_bc = True; return
        if self.in_bc and tag in ('a', 'span'):
            if tag == 'span' and 'crumb-sep' in d.get('class', ''):
                return  # separator glyph, not a crumb
            self.cur_tag = tag; self.cur_href = d.get('href')
            self.cur_current = ('crumb-current' in d.get('class', ''))
            self.buf = ''
    def handle_endtag(self, tag):
        if tag == 'p' and self.in_bc:
            self.in_bc = False; return
        if self.in_bc and tag == self.cur_tag and self.cur_tag:
            text = re.sub(r'\s+', ' ', self.buf).strip()
            if text:
                self.crumbs.append((text, self.cur_href, self.cur_current))
            self.cur_tag = None; self.buf = ''
    def handle_data(self, data):
        if self.in_bc and self.cur_tag:
            self.buf += data

def footer_of(html):
    m = re.search(r'<footer class="site-footer">.*?</footer>', html, re.S)
    return m.group(0) if m else ''

def norm_footer(html):
    f = footer_of(html)
    return re.sub(r'\s+', ' ', f).strip()

results = {}
for s in PAGES:
    p = dist_path(s)
    r = {'slug': slug_label(s), 'exists': os.path.exists(p)}
    if not r['exists']:
        results[s] = r; continue
    html = open(p, encoding='utf-8').read()
    # --- breadcrumb visible ---
    cp = CrumbParser(); cp.feed(html)
    r['visible_crumbs'] = [{'text': t, 'href': h, 'current': c} for (t, h, c) in cp.crumbs]
    # --- schema ---
    r['ld_blocks'] = len(re.findall(r'<script type="application/ld\+json">', html))
    r['ld_parse_errors'] = 0; r['schema_crumbs'] = None; r['faq_schema'] = None; r['faq_nodes'] = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            data = json.loads(m.group(1))
        except Exception as e:
            r['ld_parse_errors'] += 1; continue
        for node in data.get('@graph', [data] if isinstance(data, dict) else []):
            if node.get('@type') == 'BreadcrumbList':
                r['schema_crumbs'] = [{'name': li.get('name'), 'item': li.get('item')}
                                      for li in node.get('itemListElement', [])]
            if node.get('@type') == 'FAQPage':
                r['faq_schema'] = len(node.get('mainEntity', []))
    # visible FAQ items: <h3> inside the FAQ section (faq <h3> count heuristic: h3s
    # whose text matches a schema question are counted by the per-page verifier;
    # here count all <h3> in <main> minus chrome h3s is unreliable, so record raw)
    r['faq_visible_h3'] = len(re.findall(r'<h3>', html.split('<main', 1)[1].split('</main>', 1)[0])) if '<main' in html else 0
    # --- breadcrumb vs schema ---
    vis = r['visible_crumbs']; sch = r['schema_crumbs']
    if s in LEGAL:
        r['bc_check'] = 'legal-no-schema: visible only'
        r['bc_match'] = (len(vis) == 2 and vis[0]['href'] == '/' and vis[1]['href'] is None)
    elif s == '':
        r['bc_check'] = 'homepage: visible as-is'
        r['bc_match'] = (vis == [])
    elif sch is None:
        r['bc_check'] = 'NO SCHEMA BREADCRUMBLIST'; r['bc_match'] = False
    else:
        names_match = [c['text'] for c in vis] == [c['name'] for c in sch]
        def path_of(item):
            if not item: return None
            return '/' + item.split('fortmyerswaterdamagerestoration.us/')[-1]
        # Non-last crumbs must link to their schema item; the LAST crumb is the
        # current page and stays plain by design (a page never links to itself),
        # even though the schema lists its canonical URL as the item.
        hrefs_match = len(vis) == len(sch) and all(
            (c['href'] is None and i == len(vis) - 1) or
            (c['href'] is not None and c['href'] == path_of(sc['item']))
            for i, (c, sc) in enumerate(zip(vis, sch)))
        r['bc_match'] = names_match and hrefs_match
        r['bc_names_match'] = names_match
        r['bc_hrefs_match'] = hrefs_match
        r['bc_check'] = ('names+hrefs match schema' if r['bc_match'] else
                         'NAMES differ (visible short label vs schema full name)' if hrefs_match else 'MISMATCH')
    # plain-crumb rule: only the LAST crumb may be plain text
    plain_non_last = [c['text'] for c in vis[:-1] if c['href'] is None]
    r['plain_non_last'] = plain_non_last
    # href resolution: every breadcrumb href must be a built page
    bad_hrefs = []
    for c in vis:
        h = c['href']
        if h is None: continue
        if h.startswith('tel:') or h.startswith('mailto:'):
            bad_hrefs.append(h); continue
        target = h.lstrip('/').rstrip('/')
        if target == '':
            ok = os.path.exists(os.path.join(DIST, 'index.html'))
        else:
            ok = os.path.exists(os.path.join(DIST, target, 'index.html'))
        if not ok: bad_hrefs.append(h)
    r['bc_bad_hrefs'] = bad_hrefs
    # --- NAP ---
    r['address_count'] = html.count(ADDRESS)
    foot = footer_of(html)
    r['footer_brand_ok'] = '<h3>Fort Myers Water Damage Restoration Pros</h3>' in foot
    r['footer_address_ok'] = f'<p class="footer-address">{ADDRESS}</p>' in foot
    r['footer_phones'] = re.findall(r'href="(tel:[^"]+)"', foot)
    r['footer_phone_texts'] = re.findall(r'class="footer-phone"[^>]*>([^<]+)</a>', foot)
    r['footer_hash'] = hashlib.md5(norm_footer(html).encode()).hexdigest()[:12]
    r['footer_hrefs'] = sorted(set(re.findall(r'href="([^"]+)"', foot)))
    bad_footer = []
    for h in r['footer_hrefs']:
        if h.startswith('tel:'):
            if h != TEL: bad_footer.append(h)
        elif h.startswith('#') or h == '/#faq':
            continue  # same-page/homepage anchor, resolves
        elif h.startswith('/'):
            t = h.lstrip('/').rstrip('/')
            if t == '':
                ok = os.path.exists(os.path.join(DIST, 'index.html'))
            else:
                ok = os.path.exists(os.path.join(DIST, t, 'index.html'))
            if not ok: bad_footer.append(h)
        else:
            bad_footer.append(h)
    r['footer_bad_hrefs'] = bad_footer
    # --- sweep gates ---
    r['h1_count'] = len(re.findall(r'<h1[ >]', html))
    r['cta_h2'] = html.count('<h2>Call-to-Action</h2>')
    r['details'] = len(re.findall(r'<details[ >]', html))
    r['robots_noindex'] = html.count('content="noindex, follow"')
    r['tel_all'] = sorted(set(re.findall(r'href="(tel:[^"]+)"', html)))
    m = re.search(r'<title>([^<]*)</title>', html)
    r['title'] = m.group(1) if m else None
    results[s] = r

# --- summary ---
print(f'{"page":28s} {"crumbs":6s} {"bc==schema":10s} {"plain!last":9s} {"badHref":7s} {"addr":4s} {"ftrHash":8s} {"H1":2s} {"cta":3s} {"det":3s} {"ld":2s} {"ldErr":5s} {"robots":6s}')
bad = 0
for s in PAGES:
    r = results[s]
    if not r.get('exists'):
        print(f'{slug_label(s):28s} MISSING DIST'); bad += 1; continue
    flag = ''
    if not r['bc_match']: flag += ' BC-MISMATCH'
    if r['plain_non_last']: flag += ' PLAIN-NON-LAST'
    if r['bc_bad_hrefs']: flag += ' BAD-HREF'
    if r['address_count'] != 1: flag += ' ADDR!=1'
    if not r['footer_brand_ok'] or not r['footer_address_ok']: flag += ' FOOTER-NAP'
    if r['footer_bad_hrefs']: flag += ' FOOTER-BAD-HREF'
    if r['h1_count'] != 1: flag += ' H1!=1'
    if r['cta_h2']: flag += ' CTA-H2'
    if r['details']: flag += ' DETAILS'
    if r['ld_parse_errors']: flag += ' LD-ERR'
    if s in LEGAL and (r['robots_noindex'] != 1 or r['ld_blocks'] != 0): flag += ' LEGAL-GATE'
    if s not in LEGAL and r['robots_noindex'] != 0: flag += ' NOINDEX-LEAK'
    if r['tel_all'] != [TEL]: flag += f" TEL={r['tel_all']}"
    if flag: bad += 1
    print(f'{slug_label(s):28s} {len(r["visible_crumbs"]):<6d} {str(r["bc_match"]):10s} {str(not r["plain_non_last"]):9s} {str(not r["bc_bad_hrefs"]):7s} {r["address_count"]:<4d} {r["footer_hash"]:8s} {r["h1_count"]:<2d} {r["cta_h2"]:<3d} {r["details"]:<3d} {r["ld_blocks"]:<2d} {r["ld_parse_errors"]:<5d} {r["robots_noindex"]:<6d}{flag}')
print(f'\nPAGES WITH FLAGS: {bad} / {len(PAGES)}')
hashes = {}
for s in PAGES:
    r = results[s]
    if r.get('exists'): hashes.setdefault(r['footer_hash'], []).append(slug_label(s))
print(f'DISTINCT FOOTER HASHES: {len(hashes)}')
for h, ss in hashes.items():
    print(f'  {h}: {len(ss)} pages: {", ".join(ss[:6])}{"..." if len(ss) > 6 else ""}')
json.dump(results, open('qa/audit-breadcrumb-sweep.json', 'w'), indent=2)
print('\nFull JSON: qa/audit-breadcrumb-sweep.json')
