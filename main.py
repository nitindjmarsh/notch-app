import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import Qt


class Notch(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.label = QLabel("Notch", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet(
            "background: black; color: white;"
            "border-radius: 18px; font-size: 14px;"
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.label)

        w, h = 200, 36
        screen = QApplication.primaryScreen().geometry()
        self.setGeometry(screen.x() + (screen.width() - w) // 2, screen.y(), w, h)

    def mouseDoubleClickEvent(self, event):
        QApplication.quit()


app = QApplication(sys.argv)
notch = Notch()
notch.show()
sys.exit(app.exec())