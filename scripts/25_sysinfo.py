#!/usr/bin/env python3
"""Day 25: System info collector"""

import os
import platform
import shutil

def sysinfo():
    info = {
        "OS": platform.system(),
        "Kernel": platform.release(),
        "Arch": platform.machine(),
        "Python": platform.python_version(),
        "CPU Cores": os.cpu_count(),
        "Hostname": platform.node(),
    }
    
    # Disk usage
    total, used, free = shutil.disk_usage("/")
    info["Disk Total"] = f"{total // (1024**3)} GB"
    info["Disk Free"] = f"{free // (1024**3)} GB"
    
    # Load average
    try:
        load = os.getloadavg()
        info["Load (1/5/15m)"] = f"{load[0]:.2f} / {load[1]:.2f} / {load[2]:.2f}"
    except Exception:
        pass
    
    return info

if __name__ == "__main__":
    for k, v in sysinfo().items():
        print(f"  {k:20} {v}")
