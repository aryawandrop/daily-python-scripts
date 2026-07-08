#!/usr/bin/env python3
"""Day 29: Batch file renamer"""

import os
import re
import sys

def batch_rename(directory, pattern, replacement, dry_run=True):
    renamed = []
    for f in sorted(os.listdir(directory)):
        new_name = re.sub(pattern, replacement, f)
        if new_name != f:
            renamed.append((f, new_name))
            if not dry_run:
                os.rename(
                    os.path.join(directory, f),
                    os.path.join(directory, new_name),
                )
    return renamed

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python 29_batch_rename.py <dir> <pattern> <replacement> [--apply]")
        print('  Example: python 29_batch_rename.py . "IMG_(\d+)" "photo_\1"')
        sys.exit(1)
    
    directory = sys.argv[1]
    pattern = sys.argv[2]
    replacement = sys.argv[3]
    apply = "--apply" in sys.argv
    
    changes = batch_rename(directory, pattern, replacement, dry_run=not apply)
    action = "Renamed" if apply else "Would rename"
    for old, new in changes:
        print(f"  {action}: {old} -> {new}")
    print(f"\n  Total: {len(changes)} files")
