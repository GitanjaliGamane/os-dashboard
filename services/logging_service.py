import logging

logging.basicConfig(
    filename="logs/system.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def log_system_data(system_data):
    log_msg = (
        f"CPU: {system_data['cpu']}% | "
        f"Memory: {system_data['memory']['percent']}% | "
        f"Processes: {len(system_data['processes'])}"
    )
    logging.info(log_msg)