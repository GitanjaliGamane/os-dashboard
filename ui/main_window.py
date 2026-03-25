from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout

from ui.components.cpu_widget import CPUWidget
from ui.components.memory_widget import MemoryWidget
from ui.components.process_table import ProcessTable
from ui.components.disk_widget import DiskWidget
from ui.components.alerts_panel import AlertsPanel

from threads.update_thread import UpdateThread


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("OS Dashboard")
        self.setGeometry(100, 100, 1200, 800)

        # ===== Layouts =====
        main_layout = QVBoxLayout()
        top_layout = QHBoxLayout()

        # ===== Widgets =====
        self.cpu_widget = CPUWidget()
        self.memory_widget = MemoryWidget()
        self.disk_widget = DiskWidget()
        self.process_table = ProcessTable()
        self.alerts_panel = AlertsPanel()

        # ===== Arrange Layout =====
        top_layout.addWidget(self.cpu_widget)
        top_layout.addWidget(self.memory_widget)

        main_layout.addLayout(top_layout)
        main_layout.addWidget(self.disk_widget)
        main_layout.addWidget(self.process_table)
        main_layout.addWidget(self.alerts_panel)

        self.setLayout(main_layout)

        # ===== Start Background Thread =====
        self.thread = UpdateThread(interval=1)
        self.thread.update_signal.connect(self.update_ui)
        self.thread.start()

    # ===== UI Update Function =====
    def update_ui(self, data, alerts):
        self.cpu_widget.update(data)
        self.memory_widget.update(data)
        self.disk_widget.update(data)
        self.process_table.update(data["processes"])
        self.alerts_panel.update(alerts)

    # ===== Proper Thread Shutdown =====
    def closeEvent(self, event):
        self.thread.stop()
        event.accept()


# ===== Entry Point =====
def run_app():
    import sys
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())