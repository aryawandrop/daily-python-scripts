#!/usr/bin/env python3
"""Day 8: .env file parser"""

from pathlib import Path

def parse_env(filepath=".env"):
    env = {}
    for line in Path(filepath).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, _, value = line.partition("=")
            env[key.strip()] = value.strip().strip("\"'")
    return env

if __name__ == "__main__":
    env = parse_env()
    for k, v in env.items():
        masked = v[:4] + "***" if len(v) > 4 else "***"
        print(f"  {k} = {masked}")
