def bytes_to_mb(bytes_value):
    return round(bytes_value / (1024 * 1024), 2)


def bytes_to_gb(bytes_value):
    return round(bytes_value / (1024 * 1024 * 1024), 2)


def format_percentage(value):
    return f"{round(value, 2)}%"


def format_memory(memory_dict):
    return (
        f"Used: {bytes_to_gb(memory_dict['used'])} GB / "
        f"Total: {bytes_to_gb(memory_dict['total'])} GB "
        f"({memory_dict['percent']}%)"
    )