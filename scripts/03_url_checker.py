#!/usr/bin/env python3
"""Day 3: URL status checker - bulk check HTTP status"""

import urllib.request
import sys

def check_urls(urls):
    results = []
    for url in urls:
        try:
            req = urllib.request.Request(url, method="HEAD")
            resp = urllib.request.urlopen(req, timeout=5)
            results.append((url, resp.status, "OK"))
        except Exception as e:
            results.append((url, 0, str(e)[:60]))
    return results

if __name__ == "__main__":
    urls = sys.argv[1:] or ["https://google.com", "https://github.com"]
    for url, status, note in check_urls(urls):
        icon = "✅" if status == 200 else "❌"
        print(f"{icon} {status} {url} {note}")
