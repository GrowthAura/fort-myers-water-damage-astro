#!/usr/bin/env python3
"""Add the G eyebrow exclusion to all 34 page verifiers: after
`expected = Counter(tokens(content))`, subtract the page's eyebrow tokens once.
The eyebrow line was cut sitewide (owner order 2026-11-30 ~12:57 PKT); its words
are paste words, so without this the word-diff would report them as removed.
Mapping from qa/eyebrow-map.json (written by qa/cut-eyebrow.py).
Usage: python3 qa/add-eyebrow-exclusion.py"""
import json, os

ROOT = os.path.expanduser("~/workspace/fort-myers-astro")
mapping = json.load(open(os.path.join(ROOT, "qa/eyebrow-map.json")))
ANCHOR = "expected = Counter(tokens(content))"
for slug, text in sorted(mapping.items()):
    vfn = "verify-homepage.py" if slug == "homepage" else f"verify-{slug}.py"
    path = os.path.join(ROOT, "qa", vfn)
    src = open(path, encoding="utf-8").read()
    assert src.count(ANCHOR) == 1, f"{vfn}: anchor count {src.count(ANCHOR)}"
    assert "EYEBROW CUT" not in src, f"{vfn}: already has exclusion"
    block = (
        ANCHOR + "\n"
        "# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the\n"
        "# breadcrumbs and above the H1, all over the site): the <p class=\"eyebrow\">\n"
        "# line was removed from every hero. Its words are paste words, so subtract\n"
        "# the eyebrow's tokens from expected once — the rendered page no longer\n"
        "# carries them, and word-diff must stay 0 (chrome exclusion, same pattern\n"
        "# as the breadcrumb exclusions).\n"
        f"expected -= Counter(tokens(\"{text}\"))\n"
    )
    open(path, "w", encoding="utf-8").write(src.replace(ANCHOR, block, 1))
    print(f"exclusion added: {vfn} <- {text}")
print(f"done: {len(mapping)} verifiers")
