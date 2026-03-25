from config import CPU_ALERT_THRESHOLD, MEMORY_ALERT_THRESHOLD

def check_alerts(system_data):
    alerts = []

    if system_data["cpu"] > CPU_ALERT_THRESHOLD:
        alerts.append(f"⚠️ High CPU Usage: {system_data['cpu']}%")

    if system_data["memory"]["percent"] > MEMORY_ALERT_THRESHOLD:
        alerts.append(f"⚠️ High Memory Usage: {system_data['memory']['percent']}%")

    return alerts