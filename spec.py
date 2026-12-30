import os, platform, shutil, subprocess, sys

lines = []
lines.append(f"os={platform.system()} {platform.release()}")
lines.append(f"machine={platform.machine()}")
lines.append(f"processor={platform.processor()}")
lines.append(f"cpu_count={os.cpu_count()}")
total, used, free = shutil.disk_usage(os.getcwd())
lines.append(f"disk_total_gb={total/1e9:.1f} disk_free_gb={free/1e9:.1f}")
lines.append(f"python={sys.version.split()[0]}")
# memory, best effort per OS
mem = "unknown"
try:
    if platform.system() == "Linux":
        for line in open("/proc/meminfo"):
            if line.startswith("MemTotal"):
                mem = f"{int(line.split()[1])/1e6:.1f} GB"
                break
    elif platform.system() == "Darwin":
        out = subprocess.check_output(["sysctl", "-n", "hw.memsize"]).decode().strip()
        mem = f"{int(out)/1e9:.1f} GB"
        cpu = subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"]).decode().strip()
        lines.append(f"cpu_brand={cpu}")
    elif platform.system() == "Windows":
        out = subprocess.check_output(
            ["powershell", "-Command", "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"]
        ).decode().strip()
        mem = f"{int(out)/1e9:.1f} GB"
except Exception as e:
    mem = f"unknown ({e})"
lines.append(f"memory={mem}")
text = "\n".join(lines)
print(text)
with open("spec.txt", "w") as f:
    f.write(text + "\n")
