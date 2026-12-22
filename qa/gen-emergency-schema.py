#!/usr/bin/env python3
"""Generate src/data/emergency-guide-schema.json.

Article + BreadcrumbList come from the owner paste schema block
(paste-emergency-guide-2026-12-22.md) with [DOMAIN] replaced by the real
domain. FAQPage is extracted programmatically from the visible FAQ items
in src/pages/water-damage-emergency-guide.astro so schema text can never
drift from what the page shows. Run after any FAQ copy change, then rebuild.
"""
import html as H
import json
import re

ROOT = __file__.rsplit('/qa/', 1)[0]
DOMAIN = 'fortmyerswaterdamagerestoration.us'

src = open(f'{ROOT}/src/pages/water-damage-emergency-guide.astro', encoding='utf-8').read()
items = re.findall(
    r'<div class="faq-item"><h3>(.*?)</h3><p>(.*?)</p></div>', src, re.S)
assert len(items) == 6, f'expected 6 FAQ items, found {len(items)}'

def text(fragment):
    return H.unescape(re.sub(r'<[^>]+>', '', fragment)).strip()

schema = {
    '@context': 'https://schema.org',
    '@graph': [
        {
            '@type': 'Article',
            'headline': 'Water in Your House? What to Do First in Fort Myers',
            'mainEntityOfPage': f'https://{DOMAIN}/water-damage-emergency-guide/',
            'about': 'Water damage emergency steps for homeowners in Fort Myers, Florida',
            'author': {'@id': f'https://{DOMAIN}/#business'},
            'publisher': {'@id': f'https://{DOMAIN}/#business'},
            'dateModified': '2026-12-22',
        },
        {
            '@type': 'BreadcrumbList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home',
                 'item': f'https://{DOMAIN}/'},
                {'@type': 'ListItem', 'position': 2,
                 'name': 'Water Damage Emergency Guide'},
            ],
        },
        {
            '@type': 'FAQPage',
            'mainEntity': [
                {
                    '@type': 'Question',
                    'name': text(q),
                    'acceptedAnswer': {'@type': 'Answer', 'text': text(a)},
                }
                for q, a in items
            ],
        },
    ],
}

out = f'{ROOT}/src/data/emergency-guide-schema.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(schema, f, indent=2, ensure_ascii=False)
    f.write('\n')
print(f'wrote {out} with {len(items)} FAQ entries extracted from visible copy')
