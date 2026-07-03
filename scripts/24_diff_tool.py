#!/usr/bin/env python3
"""Day 24: Simple line diff tool"""

import sys

def diff_files(file1, file2):
    with open(file1) as f:
        lines1 = f.readlines()
    with open(file2) as f:
        lines2 = f.readlines()
    
    max_len = max(len(lines1), len(lines2))
    changes = 0
    for i in range(max_len):
        a = lines1[i].rstrip() if i < len(lines1) else "<EOF>"
        b = lines2[i].rstrip() if i < len(lines2) else "<EOF>"
        if a != b:
            changes += 1
            print(f"  Line {i+1}:")
            print(f"    - {a}")
            print(f"    + {b}")
    if changes == 0:
        print("  Files are identical")
    else:
        print(f"\n  {changes} lines differ")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python 24_diff_tool.py <file1> <file2>")
        sys.exit(1)
    diff_files(sys.argv[1], sys.argv[2])
