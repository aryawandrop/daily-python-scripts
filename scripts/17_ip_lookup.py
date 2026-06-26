#!/usr/bin/env python3
"""Day 17: IP geolocation lookup"""

import urllib.request
import json
import sys

def lookup(ip=None):
    target = ip or ""
    url = f"https://ipapi.co/{target}/json/"
    req = urllib.request.Request(url, headers={"User-Agent": "python"})
    resp = urllib.request.urlopen(req, timeout=5)
    return json.loads(resp.read())

if __name__ == "__main__":
    ip = sys.argv[1] if len(sys.argv) > 1 else None
    data = lookup(ip)
    print(f"  IP:       {data.get('ip')}")
    print(f"  Location: {data.get('city')}, {data.get('country_name')}")
    print(f"  ISP:      {data.get('org')}")
    print(f"  Timezone: {data.get('timezone')}")
