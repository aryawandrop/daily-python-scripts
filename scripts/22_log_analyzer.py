#!/usr/bin/env python3
"""Day 22: Log file analyzer - count errors by hour"""

import re
import sys
from collections import Counter

def analyze_log(filepath):
    errors = Counter()
    warnings = Counter()
    with open(filepath) as f:
        for line in f:
            hour_match = re.search(r"(\d{2}):\d{2}:\d{2}", line)
            if not hour_match:
                continue
            hour = hour_match.group(1)
            if "ERROR" in line.upper():
                errors[hour] += 1
            elif "WARN" in line.upper():
                warnings[hour] += 1
    return errors, warnings

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "/var/log/syslog"
    errors, warnings = analyze_log(path)
    print("Errors by hour:")
    for h in sorted(errors):
        print(f"  {h}:00  {'█' * errors[h]} ({errors[h]})")
    print(f"\nTotal: {sum(errors.values())} errors, {sum(warnings.values())} warnings")
