#!/usr/bin/env python3
"""Day 2: File hash checker - MD5, SHA256"""

import hashlib
import sys

def check_hash(filepath, algo="sha256"):
    h = hashlib.new(algo)
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    for algo in ["md5", "sha256"]:
        result = check_hash(path, algo)
        print(f"{algo.upper()}: {result}")
