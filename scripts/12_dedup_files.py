#!/usr/bin/env python3
"""Day 12: Find and remove duplicate files by hash"""

import hashlib
import os
from collections import defaultdict

def find_dupes(directory="."):
    hashes = defaultdict(list)
    for root, _, files in os.walk(directory):
        for f in files:
            path = os.path.join(root, f)
            try:
                h = hashlib.md5(open(path, "rb").read()).hexdigest()
                hashes[h].append(path)
            except Exception:
                pass
    return {h: paths for h, paths in hashes.items() if len(paths) > 1}

if __name__ == "__main__":
    dupes = find_dupes()
    for h, paths in dupes.items():
        print(f"\n  Hash: {h[:12]}...")
        for p in paths:
            print(f"    {p}")
