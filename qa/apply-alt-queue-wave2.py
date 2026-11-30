#!/usr/bin/env python3
"""Apply the 38 pending alt rewrites from qa/people-fix-alt-queue.md (wave 2B).

Parses both tables in the queue file. Skips about-work.jpg + about-guides.jpg
(already applied in wave 1 — verified, not re-applied). For every other row,
finds `alt="<old>"` in exactly one src/pages/*.astro file and replaces it
with `alt="<new>"`. Reports applied / already-applied / MISSING. Exits 1 if
any row is MISSING (old alt not found anywhere) so nothing is half-applied
silently. Dry-run with --check (no writes).
Run with the Arizona venv python or system python3 (stdlib only).
"""
import glob
import re
import sys

ROOT = "/home/hatch/workspace/fort-myers-astro"
QUEUE = f"{ROOT}/qa/people-fix-alt-queue.md"
PAGES = f"{ROOT}/src/pages"
APPLIED_ALREADY = {"about-work.jpg", "about-guides.jpg"}

row_re = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|$")


def parse_queue():
    rows = []
    with open(QUEUE, encoding="utf-8") as fh:
        for line in fh:
            m = row_re.match(line.strip())
            if not m:
                continue
            f, old, new = (x.strip() for x in m.groups())
            if f == "file" or f.startswith("---"):
                continue
            rows.append((f, old, new))
    return rows


def main():
    check = "--check" in sys.argv
    rows = parse_queue()
    print(f"queue rows parsed: {len(rows)}")
    page_files = sorted(glob.glob(f"{PAGES}/*.astro"))
    contents = {}
    for p in page_files:
        with open(p, encoding="utf-8") as fh:
            contents[p] = fh.read()
    applied, already, missing = [], [], []
    for f, old, new in rows:
        if f in APPLIED_ALREADY:
            hits = [p for p, c in contents.items() if f'alt="{new}"' in c]
            print(f"  SKIP (wave-1 applied) {f}: new alt present in {len(hits)} file(s)")
            if len(hits) != 1:
                missing.append((f, "applied-row new alt not found exactly once"))
            continue
        needle = f'alt="{old}"'
        hits = [(p, contents[p].count(needle)) for p in page_files
                if needle in contents[p]]
        total = sum(n for _, n in hits)
        if total == 1 and len(hits) == 1:
            p = hits[0][0]
            if not check:
                contents[p] = contents[p].replace(needle, f'alt="{new}"', 1)
                with open(p, "w", encoding="utf-8") as fh:
                    fh.write(contents[p])
            applied.append((f, p.split("/")[-1], old, new))
            print(f"  OK {f} -> {p.split('/')[-1]}")
        elif total == 0:
            raw_hits = [p for p, c in contents.items() if old in c]
            new_hits = [p for p, c in contents.items() if f'alt="{new}"' in c]
            if new_hits:
                already.append((f, new_hits))
                print(f"  ALREADY {f}: new alt present in {[p.split('/')[-1] for p in new_hits]}")
            else:
                missing.append((f, f"old alt not found (raw hits: {[p.split('/')[-1] for p in raw_hits]})"))
                print(f"  MISSING {f}: old alt not found anywhere")
        else:
            missing.append((f, f"old alt found {total}x in {[p.split('/')[-1] for p, _ in hits]}"))
            print(f"  AMBIGUOUS {f}: found {total}x")
    print(f"\napplied: {len(applied)}, already: {len(already)}, missing/ambiguous: {len(missing)}")
    if missing:
        for f, why in missing:
            print(f"  !! {f}: {why}")
        sys.exit(1)
    print("ALL 38 PENDING ROWS ACCOUNTED FOR" if len(applied) + len(already) == 38
          else f"note: applied+already = {len(applied) + len(already)} (expected 38)")


if __name__ == "__main__":
    main()
