#!/usr/bin/env python3
"""Day 13: Markdown table of contents generator"""

import re
import sys

def generate_toc(filepath):
    with open(filepath) as f:
        lines = f.readlines()
    toc = []
    for line in lines:
        match = re.match(r"^(#{1,6})\s+(.+)", line)
        if match:
            level = len(match.group(1)) - 1
            title = match.group(2).strip()
            anchor = re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")
            indent = "  " * level
            toc.append(f"{indent}- [{title}](#{anchor})")
    return "\n".join(toc)

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "README.md"
    print(generate_toc(path))
