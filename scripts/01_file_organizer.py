#!/usr/bin/env python3
"""Day 1: Auto file organizer - sorts files by extension"""

import os
import shutil
from pathlib import Path

def organize(downloads_dir="."):
    extensions = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
        "Documents": [".pdf", ".docx", ".txt", ".md"],
        "Scripts": [".py", ".sh", ".js"],
        "Data": [".json", ".csv", ".xlsx"],
        "Archives": [".zip", ".tar", ".gz", ".7z"],
    }
    
    for f in Path(downloads_dir).iterdir():
        if f.is_file():
            for folder, exts in extensions.items():
                if f.suffix.lower() in exts:
                    dest = Path(downloads_dir) / folder
                    dest.mkdir(exist_ok=True)
                    shutil.move(str(f), str(dest / f.name))
                    print(f"  {f.name} -> {folder}/")
                    break

if __name__ == "__main__":
    organize()
