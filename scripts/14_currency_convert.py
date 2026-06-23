#!/usr/bin/env python3
"""Day 14: Currency converter using exchangerate.host"""

import urllib.request
import json
import sys

def convert(amount, from_cur, to_cur):
    url = f"https://open.er-api.com/v6/latest/{from_cur.upper()}"
    try:
        resp = urllib.request.urlopen(url, timeout=5)
        data = json.loads(resp.read())
        rate = data["rates"][to_cur.upper()]
        return amount * rate, rate
    except Exception as e:
        return None, str(e)

if __name__ == "__main__":
    amt = float(sys.argv[1])
    src = sys.argv[2]
    dst = sys.argv[3]
    result, rate = convert(amt, src, dst)
    if result:
        print(f"  {amt} {src.upper()} = {result:.2f} {dst.upper()} (rate: {rate})")
    else:
        print(f"  Error: {rate}")
