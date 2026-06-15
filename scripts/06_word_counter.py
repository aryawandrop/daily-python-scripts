#!/usr/bin/env python3
"""Day 6: Word frequency counter"""

import re
from collections import Counter

def count_words(filepath, top=10):
    with open(filepath) as f:
        text = f.read().lower()
    words = re.findall(r"\b[a-z]{3,}\b", text)
    return Counter(words).most_common(top)

if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else __file__
    for word, count in count_words(path):
        bar = "█" * count
        print(f"  {word:15} {bar} ({count})")
