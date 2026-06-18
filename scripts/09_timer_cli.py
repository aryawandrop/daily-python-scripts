#!/usr/bin/env python3
"""Day 9: CLI countdown timer"""

import time
import sys

def countdown(seconds):
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        print(f"\r  ⏱  {mins:02d}:{secs:02d}", end="", flush=True)
        time.sleep(1)
        seconds -= 1
    print("\r  ⏰ Time's up!          ")

if __name__ == "__main__":
    s = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    countdown(s)
