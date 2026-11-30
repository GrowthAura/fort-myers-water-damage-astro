#!/usr/bin/env python3
"""Reuse check: md5 + 8x8 aHash of candidate JPGs vs the live Fort Myers PHP
site image corpus (~/workspace/fort-myers-php/out/, read-only).
Usage: python3 reuse_check.py <candidate1.jpg> [candidate2.jpg ...]
Prints per candidate: md5, aHash, and closest corpus matches (exact md5 hit,
or aHash distance <= 10). Exit 0 = no exact matches; exit 1 = exact match found.
Corpus is re-read from disk on every run (fresh reads, no stale manifest).
"""
import hashlib
import sys
from pathlib import Path

from PIL import Image

CORPUS_ROOT = Path.home() / "workspace" / "fort-myers-php" / "out"
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".avif"}


def md5_of(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def ahash(path: Path, size: int = 8) -> int:
    with Image.open(path) as im:
        im = im.convert("L").resize((size, size), Image.LANCZOS)
        px = list(im.getdata())
        avg = sum(px) / len(px)
        bits = 0
        for i, v in enumerate(px):
            if v > avg:
                bits |= 1 << (len(px) - 1 - i)
        return bits


def ham(a: int, b: int) -> int:
    return bin(a ^ b).count("1")


def main(candidates):
    corpus = [p for p in CORPUS_ROOT.rglob("*")
              if p.is_file() and p.suffix.lower() in EXTS]
    print(f"corpus: {len(corpus)} images under {CORPUS_ROOT}")
    corpus_data = []
    for p in corpus:
        try:
            corpus_data.append((str(p), md5_of(p), ahash(p)))
        except Exception as e:
            print(f"  WARN unreadable corpus file {p}: {e}")
    print(f"corpus hashed: {len(corpus_data)}")
    any_exact = False
    for cand in candidates:
        c = Path(cand)
        cm, ca = md5_of(c), ahash(c)
        print(f"\n{c.name}: md5={cm} ahash8={ca:016x}")
        exact = [p for p, m, _ in corpus_data if m == cm]
        if exact:
            any_exact = True
            print(f"  !! EXACT MD5 MATCH: {exact}")
        near = sorted(((ham(ca, a), p) for p, _, a in corpus_data))[:3]
        for d, p in near:
            flag = "  <-- CLOSE (dist<=10)" if d <= 10 else ""
            print(f"  nearest ahash dist={d} {Path(p).name}{flag}")
        if not exact and all(d > 10 for d, _ in near):
            print("  -> no match (0 exact, nearest dist > 10)")
    return 1 if any_exact else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: reuse_check.py <candidate.jpg> [...]")
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
