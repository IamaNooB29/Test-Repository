import psutil

cpu_usage = psutil.cpu_percent(interval=5)

disk = psutil.disk_usage("/mnt/c")
disk_usage = disk.percent

print(f"CPU usage: {cpu_usage}%")
print(f"Disk usage: {disk_usage}%")

if cpu_usage > 5.5:
    print(" Warning: CPU is on spirit now!")

if disk_usage > 75:
    print(" Warning: Damn its tight in here!")
