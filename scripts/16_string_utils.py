#!/usr/bin/env python3
"""Day 16: String utilities - slugify, truncate, camelCase"""

import re

def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")

def truncate(text, length=50, suffix="..."):
    return text[:length] + suffix if len(text) > length else text

def to_camel(text):
    parts = re.split(r"[-_\s]+", text.lower())
    return parts[0] + "".join(p.capitalize() for p in parts[1:])

def to_snake(text):
    return re.sub(r"(?<!^)(?=[A-Z])", "_", text).lower()

if __name__ == "__main__":
    sample = "Hello World Example Text"
    print(f"  slugify:  {slugify(sample)}")
    print(f"  truncate: {truncate(sample, 15)}")
    print(f"  camel:    {to_camel('hello-world-example')}")
    print(f"  snake:    {to_snake('helloWorldExample')}")
