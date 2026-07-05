#!/usr/bin/env python3
"""Day 26: Cron expression parser"""

import sys

def parse_cron(expr):
    parts = expr.split()
    if len(parts) != 5:
        return "Invalid cron (need 5 fields)"
    
    labels = ["Minute", "Hour", "Day", "Month", "Weekday"]
    descriptions = []
    
    for label, value in zip(labels, parts):
        if value == "*":
            descriptions.append(f"{label}: every")
        elif "/" in value:
            base, step = value.split("/")
            descriptions.append(f"{label}: every {step} (from {base})")
        elif "," in value:
            descriptions.append(f"{label}: at {value}")
        else:
            descriptions.append(f"{label}: {value}")
    
    return "\n  ".join(descriptions)

if __name__ == "__main__":
    expr = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "*/5 * * * *"
    print(f"  Cron: {expr}")
    print(f"  {parse_cron(expr)}")
