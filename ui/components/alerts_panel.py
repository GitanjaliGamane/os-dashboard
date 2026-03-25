from PyQt5.QtWidgets import QLabel, QVBoxLayout, QWidget

class AlertsPanel(QWidget):
    def __init__(self):
        super().__init__()
        self.label = QLabel("No Alerts")
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        self.setLayout(layout)

    def update(self, alerts):
        if alerts:
            self.label.setText("\n".join(alerts))
        else:
            self.label.setText("No Alerts")