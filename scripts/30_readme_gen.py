#!/usr/bin/env python3
"""Day 30: Auto README generator for Python projects"""

import os
import re
import sys

def scan_project(directory):
    scripts = []
    for f in sorted(os.listdir(directory)):
        if f.endswith(".py") and f[0].isdigit():
            path = os.path.join(directory, f)
            with open(path) as fh:
                first_line = fh.readline().strip()
            doc = re.sub(r'^"""|"""$', "", first_line).strip()
            scripts.append((f, doc))
    return scripts

def generate_readme(project_name, scripts):
    lines = [
        f"# {project_name}",
        "",
        "A collection of Python automation scripts built over 30 days.",
        "",
        "## Scripts",
        "",
    ]
    for filename, desc in scripts:
        num = filename[:2]
        lines.append(f"{num}. **{filename}** - {desc}")
    
    lines.extend([
        "",
        "## Usage",
        "",
        "```bash",
        "python scripts/<script>.py [args]",
        "```",
        "",
        "## Requirements",
        "",
        "Python 3.8+ (no external dependencies)",
        "",
    ])
    return "\n".join(lines)

if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    scripts = scan_project(d)
    print(generate_readme("Daily Python Scripts", scripts))
