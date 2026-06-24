#!/usr/bin/env python3
"""Day 15: Process memory monitor"""

import os
import sys

def get_memory_mb(pid):
    try:
        with open(f"/proc/{pid}/status") as f:
            for line in f:
                if line.startswith("VmRSS:"):
                    return int(line.split()[1]) / 1024
    except Exception:
        pass
    return 0

if __name__ == "__main__":
    pid = int(sys.argv[1]) if len(sys.argv) > 1 else os.getpid()
    mem = get_memory_mb(pid)
    print(f"  PID {pid}: {mem:.1f} MB RAM")
