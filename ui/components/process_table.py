from PyQt5.QtWidgets import QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget

class ProcessTable(QWidget):
    def __init__(self):
        super().__init__()
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["PID", "Name", "CPU%", "Memory%", "Status"])

        layout = QVBoxLayout()
        layout.addWidget(self.table)
        self.setLayout(layout)

    def update(self, processes):
        self.table.setRowCount(len(processes))

        for row, p in enumerate(processes):
            self.table.setItem(row, 0, QTableWidgetItem(str(p['pid'])))
            self.table.setItem(row, 1, QTableWidgetItem(p['name']))
            self.table.setItem(row, 2, QTableWidgetItem(str(p['cpu_percent'])))
            self.table.setItem(row, 3, QTableWidgetItem(str(p['memory_percent'])))
            self.table.setItem(row, 4, QTableWidgetItem(p['status']))