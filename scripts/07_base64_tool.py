#!/usr/bin/env python3
"""Day 7: Base64 encode/decode tool"""

import base64
import sys

def encode(text):
    return base64.b64encode(text.encode()).decode()

def decode(b64_str):
    return base64.b64decode(b64_str).decode()

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python 07_base64_tool.py <encode|decode> <text>")
        sys.exit(1)
    action, text = sys.argv[1], " ".join(sys.argv[2:])
    if action == "encode":
        print(encode(text))
    elif action == "decode":
        print(decode(text))
