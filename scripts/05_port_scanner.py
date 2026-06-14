#!/usr/bin/env python3
"""Day 5: Simple TCP port scanner"""

import socket
import sys

def scan(host, ports):
    open_ports = []
    for port in ports:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            result = s.connect_ex((host, port))
            if result == 0:
                open_ports.append(port)
                print(f"  Port {port}: OPEN")
            s.close()
        except Exception:
            pass
    return open_ports

if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    ports = [22, 80, 443, 3000, 8080, 5432, 6379, 27017]
    print(f"Scanning {host}...")
    found = scan(host, ports)
    print(f"\nFound {len(found)} open ports")
