import psutil
import time

def get_processes():
    procs = list(psutil.process_iter(['pid', 'name', 'memory_percent']))
    for p in procs:
        p.cpu_percent(None)
    time.sleep(0.5)
    result = []
    for p in procs:
        try:
            info = p.info
            info['cpu_percent'] = p.cpu_percent(None)
            result.append(info)
        except psutil.NoSuchProcess:
            continue
    return result

def sort_processes(procs, by='cpu_percent', top_n=10):
    return sorted(procs, key=lambda x: x[by], reverse=True)[:top_n]

def print_table(procs):
    print(f"{'PID':<8}{'NAME':<20}{'CPU%':<8}{'MEM%':<8}")
    for p in procs:
        print(f"{p['pid']:<8}{p['name']:<20}{p['cpu_percent']:<8.1f}{p['memory_percent']:<8.1f}")

if __name__ == "__main__":
    data = get_processes()
    top = sort_processes(data)
    print_table(top)
