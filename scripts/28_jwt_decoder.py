#!/usr/bin/env python3
"""Day 28: JWT token decoder (no verification)"""

import base64
import json
import sys

def decode_jwt(token):
    parts = token.split(".")
    if len(parts) != 3:
        return "Invalid JWT (expected 3 parts)"
    
    results = {}
    for name, part in [("Header", parts[0]), ("Payload", parts[1])]:
        # Add padding
        padded = part + "=" * (4 - len(part) % 4)
        try:
            decoded = base64.urlsafe_b64decode(padded)
            results[name] = json.loads(decoded)
        except Exception as e:
            results[name] = f"Error: {e}"
    
    return results

if __name__ == "__main__":
    token = sys.argv[1] if len(sys.argv) > 1 else "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dozjgNryP4J3jVmNHl0w5N_XgL0n3I9PlFUP0THsR8U"
    result = decode_jwt(token)
    for section, data in result.items():
        print(f"\n=== {section} ===")
        print(json.dumps(data, indent=2))
