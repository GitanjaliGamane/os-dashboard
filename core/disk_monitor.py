import psutil

def get_disk_stats():
    usage = psutil.disk_usage('/')
    io = psutil.disk_io_counters()

    return {
        "total": usage.total,
        "used": usage.used,
        "free": usage.free,
        "percent": usage.percent,
        "read_bytes": io.read_bytes,
        "write_bytes": io.write_bytes
    }