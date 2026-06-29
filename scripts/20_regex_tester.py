#!/usr/bin/env python3
"""Day 20: Interactive regex tester"""

import re
import sys

def test_pattern(pattern, text):
    try:
        matches = list(re.finditer(pattern, text))
        print(f"Pattern: {pattern}")
        print(f"Matches: {len(matches)}")
        for i, m in enumerate(matches[:10]):
            start, end = m.span()
            context = text[max(0, start-10):end+10]
            print(f"  [{i}] pos {start}-{end}: ...{context}...")
        if not matches:
            print("  No matches found")
    except re.error as e:
        print(f"  Invalid regex: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python 20_regex_tester.py <pattern> <text>")
        sys.exit(1)
    test_pattern(sys.argv[1], " ".join(sys.argv[2:]))
