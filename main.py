import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QPainter, QPainterPath, QColor


class Notch(QWidget):
    RADIUS = 14

    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.label = QLabel("Notch", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet(
            "color: white; font-size: 13px; background: transparent;"
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.label)

        w, h = 200, 34
        screen = QApplication.primaryScreen().geometry()
        self.setGeometry(screen.x() + (screen.width() - w) // 2, screen.y(), w, h)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)

        r = self.RADIUS
        w, h = self.width(), self.height()

        path = QPainterPath()
        path.moveTo(0, 0)                        # top-left (square)
        path.lineTo(w, 0)                        # top edge
        path.lineTo(w, h - r)                    # right edge down
        path.arcTo(QRectF(w - 2 * r, h - 2 * r, 2 * r, 2 * r), 0, -90)  # bottom-right curve
        path.lineTo(r, h)                        # bottom edge
        path.arcTo(QRectF(0, h - 2 * r, 2 * r, 2 * r), 270, -90)        # bottom-left curve
        path.closeSubpath()

        p.fillPath(path, QColor(0, 0, 0))

    def mouseDoubleClickEvent(self, event):
        QApplication.quit()


app = QApplication(sys.argv)
notch = Notch()
notch.show()
sys.exit(app.exec())