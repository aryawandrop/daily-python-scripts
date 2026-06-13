#!/usr/bin/env python3
"""Day 4: JSON prettifier CLI tool"""

import json
import sys

def prettify(input_file, indent=2):
    with open(input_file) as f:
        data = json.load(f)
    output = input_file.replace(".json", "_pretty.json")
    with open(output, "w") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)
    print(f"Prettified: {output} ({len(json.dumps(data))} chars)")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python 04_json_prettifier.py <file.json>")
        sys.exit(1)
    prettify(sys.argv[1])
