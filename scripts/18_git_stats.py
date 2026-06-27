#!/usr/bin/env python3
"""Day 18: Git repository statistics"""

import subprocess
import sys
from collections import Counter

def git_stats(repo_path="."):
    cmd = ["git", "-C", repo_path, "log", "--format=%ae", "--no-merges"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    emails = result.stdout.strip().split("\n")
    
    cmd2 = ["git", "-C", repo_path, "log", "--format=%ad", "--date=format:%Y-%m", "--no-merges"]
    result2 = subprocess.run(cmd2, capture_output=True, text=True)
    months = result2.stdout.strip().split("\n")
    
    print("Top contributors:")
    for email, count in Counter(emails).most_common(5):
        print(f"  {count:4d} commits  {email}")
    print("\nActive months:")
    for month, count in Counter(months).most_common(5):
        print(f"  {count:4d} commits  {month}")

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    git_stats(path)
