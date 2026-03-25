def format_memory(memory):
    return {
        "total": memory.total,
        "used": memory.used,
        "free": memory.available,
        "percent": memory.percent
    }