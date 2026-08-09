import psutil
import time
import os

def get_disk_storage():
    DISK_SPACE = psutil.disk_usage("/mnt/c")
    return DISK_SPACE.percent

def get_cpu_usage():
    CPU_USAGE = psutil.cpu_percent(interval=1)
    return CPU_USAGE

def get_memory_usage():
    MEMORY = psutil.virtual_memory()
    return MEMORY.percent

def get_top_processes():
   
    processes =[]
    for proc in psutil.process_iter(["name","cpu_percent","memory_percent"]):
        processes.append(proc.info)
    processes.sort(key=lambda p: p["cpu_percent"], reverse=True)
    return processes[:5]


def render():
    print("=== SYSTEM HEALTH DASHBOARD ===")
    print()
    
    disk = get_disk_storage()
    cpu = get_cpu_usage()
    memory = get_memory_usage()
    top = get_top_processes()

    if disk > 80:
        print(f"Disk space: {disk}% (HIGH)")
    else:
        print(f"Disk space: {disk}%")

    if cpu > 2.0:
        print(f"Cpu usage: {cpu} (CPU IS ACTIVE)")
    else:
        print(f"Cpu usage: {cpu}")
    if memory > 20:
        print(f"Memory : {memory}%(RAM IS IN USAGE)")
    else:
        print(f"Memory : {memory}%")

        print("Top Processes:")


    for p in top:
       print(f"{p['name']} - CPU: {p['cpu_percent']}%")
try:
    while True:
        os.system("clear")
        render()
        time.sleep(5)
except KeyboardInterrupt:
    print("Dashboard stopped")
    

    
