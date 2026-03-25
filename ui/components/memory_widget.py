from PyQt5.QtWidgets import QLabel, QVBoxLayout, QWidget

class MemoryWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.label = QLabel("Memory: 0%")
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

    def update(self, data):
        mem = data["memory"]["percent"]
        self.label.setText(f"Memory Usage: {mem}%")