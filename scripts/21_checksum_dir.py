#!/usr/bin/env python3
"""Day 21: Directory checksum - verify file integrity"""

import hashlib
import json
import os
import sys

def checksum_dir(directory):
    hashes = {}
    for root, _, files in os.walk(directory):
        for f in sorted(files):
            path = os.path.join(root, f)
            rel = os.path.relpath(path, directory)
            with open(path, "rb") as fh:
                hashes[rel] = hashlib.sha256(fh.read()).hexdigest()
    return hashes

def verify(directory, manifest_file):
    with open(manifest_file) as f:
        old = json.load(f)
    new = checksum_dir(directory)
    added = set(new) - set(old)
    removed = set(old) - set(new)
    changed = {k for k in set(new) & set(old) if new[k] != old[k]}
    return added, removed, changed

if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    hashes = checksum_dir(d)
    print(json.dumps(hashes, indent=2))
