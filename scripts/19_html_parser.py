#!/usr/bin/env python3
"""Day 19: Simple HTML tag stripper"""

import re
import sys

def strip_html(text):
    text = re.sub(r"<script[^>]*>.*?</script>", "", text, flags=re.DOTALL)
    text = re.sub(r"<style[^>]*>.*?</style>", "", text, flags=re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def extract_links(html):
    return re.findall(r'href=["\']([^"\']+)["\']', html)

if __name__ == "__main__":
    html = sys.stdin.read() if not sys.argv[1:] else open(sys.argv[1]).read()
    print("=== Plain Text ===")
    print(strip_html(html)[:500])
    print("\n=== Links Found ===")
    for link in extract_links(html):
        print(f"  {link}")
