from PyQt5.QtWidgets import QLabel, QVBoxLayout, QWidget

class DiskWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.label = QLabel("Disk Usage")
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

    def update(self, data):
        disk = data["disk"]["percent"]
        self.label.setText(f"Disk Usage: {disk}%")