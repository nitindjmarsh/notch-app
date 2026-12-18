import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import Qt, QRectF, QRect, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QPainter, QPainterPath, QColor


class Notch(QWidget):
    RADIUS = 20
    COLLAPSED = (350, 30)
    EXPANDED = (650, 250)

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

        screen = QApplication.primaryScreen().geometry()
        self.collapsed_rect = self._centered_rect(*self.COLLAPSED, screen)
        self.expanded_rect = self._centered_rect(*self.EXPANDED, screen)
        self.setGeometry(self.collapsed_rect)

        self.anim = QPropertyAnimation(self, b"geometry")
        self.anim.setDuration(490)
        self.anim.setEasingCurve(QEasingCurve.OutQuad)

    def _centered_rect(self, w, h, screen):
        return QRect(screen.x() + (screen.width() - w) // 2, screen.y(), w, h)

    def _animate_to(self, rect):
        self.anim.stop()
        self.anim.setStartValue(self.geometry())
        self.anim.setEndValue(rect)
        self.anim.start()

    def enterEvent(self, event):
        self.label.setText("Expanded")
        self._animate_to(self.expanded_rect)

    def leaveEvent(self, event):
        self.label.setText("Notch")
        self._animate_to(self.collapsed_rect)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)

        w, h = self.width(), self.height()
        r = min(self.RADIUS, h // 2)

        path = QPainterPath()
        path.moveTo(0, 0)
        path.lineTo(w, 0)
        path.lineTo(w, h - r)
        path.arcTo(QRectF(w - 2 * r, h - 2 * r, 2 * r, 2 * r), 0, -90)
        path.lineTo(r, h)
        path.arcTo(QRectF(0, h - 2 * r, 2 * r, 2 * r), 270, -90)
        path.closeSubpath()

        p.fillPath(path, QColor(0, 0, 0))

    def mouseDoubleClickEvent(self, event):
        QApplication.quit()


app = QApplication(sys.argv)
notch = Notch()
notch.show()
sys.exit(app.exec())