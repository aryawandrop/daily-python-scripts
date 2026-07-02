#!/usr/bin/env python3
"""Day 23: Number utilities - convert bases, format"""

import sys

def to_bases(n):
    return {
        "decimal": str(n),
        "binary": bin(n),
        "octal": oct(n),
        "hex": hex(n),
    }

def format_number(n):
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f}M"
    elif n >= 1_000:
        return f"{n/1_000:.1f}K"
    return str(n)

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 42
    for name, val in to_bases(n).items():
        print(f"  {name:10} {val}")
    print(f"\n  Formatted: {format_number(n)}")
