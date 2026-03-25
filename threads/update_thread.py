import time
from PyQt5.QtCore import QThread, pyqtSignal

from services.system_service import get_system_snapshot
from services.alert_service import check_alerts
from services.logging_service import log_system_data


class UpdateThread(QThread):
    update_signal = pyqtSignal(dict, list)

    def __init__(self, interval=1):
        super().__init__()
        self.interval = interval
        self.running = True

    def run(self):
        while self.running:
            # 1. Get system data
            data = get_system_snapshot()

            # 2. Generate alerts
            alerts = check_alerts(data)

            # 3. Log data
            log_system_data(data)

            # 4. Send to UI
            self.update_signal.emit(data, alerts)

            time.sleep(self.interval)

    def stop(self):
        self.running = False
        self.quit()
        self.wait()