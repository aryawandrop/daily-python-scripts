#!/usr/bin/env python3
"""Day 10: CSV column statistics"""

import csv
import sys
from statistics import mean, median, stdev

def stats(filepath, column):
    values = []
    with open(filepath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                values.append(float(row[column]))
            except (ValueError, KeyError):
                pass
    if not values:
        print("No numeric data found")
        return
    print(f"Column: {column}")
    print(f"  Count:  {len(values)}")
    print(f"  Mean:   {mean(values):.2f}")
    print(f"  Median: {median(values):.2f}")
    print(f"  Stdev:  {stdev(values):.2f}" if len(values) > 1 else "")
    print(f"  Min:    {min(values):.2f}")
    print(f"  Max:    {max(values):.2f}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python 10_csv_stats.py <file.csv> <column>")
        sys.exit(1)
    stats(sys.argv[1], sys.argv[2])
