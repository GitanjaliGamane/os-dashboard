import psutil

def get_cpu_usage():
    return psutil.cpu_percent(interval=None)

def get_per_core_usage():
    return psutil.cpu_percent(interval=None, percpu=True)

def get_memory_info():
    return psutil.virtual_memory()

def get_swap_info():
    return psutil.swap_memory()

def get_process_list():
    processes = []
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'status', 'num_threads']):
        try:
            processes.append(p.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return processes

def get_disk_usage():
    return psutil.disk_usage('/')

def get_disk_io():
    return psutil.disk_io_counters()