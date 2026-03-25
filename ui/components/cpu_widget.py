from PyQt5.QtWidgets import QLabel, QVBoxLayout, QWidget

class CPUWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.label = QLabel("CPU: 0%")
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

    def update(self, data):
        self.label.setText(f"CPU Usage: {data['cpu']}%")