#!/usr/bin/env python3
"""Fix the G eyebrow exclusion to a FLOORED subtraction (see findings): the first
version subtracted the eyebrow tokens from expected outright, which zeroed words
the rendered page still carries elsewhere (homepage "fl" — the H1 still has it;
disclaimer "disclaimer" — the H1 + breadcrumb still have it), so the word-diff
reported them as inserted. Correct rule: subtract the eyebrow tokens, but never
drop a word to zero while the rendered page still has it — the check needs every
rendered word present in expected (count >= 1) and expected a sub-multiset of
the page. Applied after `page` is computed, when the rendered counts are known.
Usage: python3 qa/fix-eyebrow-exclusion.py"""
import json, os

ROOT = os.path.expanduser("~/workspace/fort-myers-astro")
mapping = json.load(open(os.path.join(ROOT, "qa/eyebrow-map.json")))
PAGE_ANCHOR = "page = Counter(tokens(' '.join(p.out)))"
LOOP = (
    "# Apply the eyebrow exclusion AFTER the page tokens are known: subtract the\n"
    "# eyebrow's tokens, but never drop a word to zero while the rendered page\n"
    "# still carries it elsewhere (e.g. the H1) — otherwise the word-diff would\n"
    "# report it as inserted. (First version subtracted outright and zeroed\n"
    "# homepage 'fl' + disclaimer 'disclaimer'; fixed 2026-11-30.)\n"
    "for _w, _c in EYEBROW_TOKENS.items():\n"
    "    if page.get(_w, 0) > 0 and expected.get(_w, 0) - _c < 1:\n"
    "        expected[_w] = 1\n"
    "    else:\n"
    "        expected -= Counter({_w: _c})\n"
)
for slug, text in sorted(mapping.items()):
    vfn = "verify-homepage.py" if slug == "homepage" else f"verify-{slug}.py"
    path = os.path.join(ROOT, "qa", vfn)
    src = open(path, encoding="utf-8").read()
    old = f'expected -= Counter(tokens("{text}"))'
    assert src.count(old) == 1, f"{vfn}: G line count {src.count(old)}"
    assert src.count(PAGE_ANCHOR) == 1, f"{vfn}: page anchor count {src.count(PAGE_ANCHOR)}"
    assert "EYEBROW_TOKENS" not in src, f"{vfn}: already restructured"
    src = src.replace(old, f'EYEBROW_TOKENS = Counter(tokens("{text}"))', 1)
    src = src.replace(PAGE_ANCHOR, PAGE_ANCHOR + "\n" + LOOP, 1)
    open(path, "w", encoding="utf-8").write(src)
    print(f"floored exclusion: {vfn}")
print(f"done: {len(mapping)} verifiers")
