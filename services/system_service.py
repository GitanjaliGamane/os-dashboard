from core import data_collector
from core import memory_manager
from core import disk_monitor
from core.scheduler import CPUScheduler

scheduler = CPUScheduler()

def get_system_snapshot():
    cpu = data_collector.get_cpu_usage()
    cores = data_collector.get_per_core_usage()
    memory_raw = data_collector.get_memory_info()
    swap = data_collector.get_swap_info()
    processes = data_collector.get_process_list()
    disk = disk_monitor.get_disk_stats()

    memory = memory_manager.format_memory(memory_raw)

    # update scheduler timeline
    scheduler.update(processes)

    return {
        "cpu": cpu,
        "cores": cores,
        "memory": memory,
        "swap": swap.percent,
        "processes": processes,
        "disk": disk,
        "timeline": scheduler.get_timeline()
    }