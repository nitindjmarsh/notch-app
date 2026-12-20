import sys
from datetime import datetime
import psutil

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton
)
from PySide6.QtCore import (
    Qt, QRectF, QRect, QLineF,
    QPropertyAnimation, QEasingCurve, QTimer
)
from PySide6.QtGui import QPainter, QPainterPath, QColor, QPen


class ChipIcon(QWidget):
    """A small CPU chip icon drawn with QPainter (body, die and pins)."""

    def __init__(self, parent=None, size=18):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self.setAttribute(Qt.WA_TranslucentBackground)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)

        pen = QPen(QColor("white"))
        pen.setWidthF(1.4)
        p.setPen(pen)
        p.setBrush(Qt.NoBrush)

        s = self.width()

        # chip body and inner die
        p.drawRoundedRect(QRectF(4.5, 4.5, s - 9, s - 9), 1.5, 1.5)
        p.drawRect(QRectF(7.5, 7.5, s - 15, s - 15))

        # pins: 3 on each side
        for t in (6.0, 9.0, 12.0):
            p.drawLine(QLineF(t, 1.5, t, 4.5))              # top
            p.drawLine(QLineF(t, s - 4.5, t, s - 1.5))      # bottom
            p.drawLine(QLineF(1.5, t, 4.5, t))              # left
            p.drawLine(QLineF(s - 4.5, t, s - 1.5, t))      # right


class TabBar(QWidget):
    def __init__(self, on_tab_selected):
        super().__init__()

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        tabs = ["Home", "Music", "System"]

        for index, name in enumerate(tabs):
            button = QPushButton(name)

            button.clicked.connect(
                lambda checked=False, i=index: on_tab_selected(i)
            )

            layout.addWidget(button)


class Notch(QWidget):
    RADIUS = 20
    COLLAPSED = (353, 33)
    EXPANDED = (650, 250)

    def __init__(self):
        super().__init__()

        self.setWindowFlags(
            Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Main layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # Logo (centre)
        self.logo = QLabel("⏣", self)
        self.logo.setAlignment(Qt.AlignCenter)
        self.logo.setFixedSize(50, 33)
        self.logo.setStyleSheet("""
            color: white;
            font-family: Segoe UI Symbol;
            font-size: 21px;
            background: transparent;
        """)

        # Clock (left)
        self.clock = QLabel(self)
        self.clock.setFixedSize(60, 33)
        self.clock.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.clock.setStyleSheet("""
            color: white;
            font-size: 15px;
            font-family: Segoe UI;
            background: transparent;
        """)

        self.clock_timer = QTimer(self)
        self.clock_timer.timeout.connect(self.update_clock)
        self.clock_timer.start(1000)

        self.update_clock()

        # CPU (right) with chip icon
        self.chip = ChipIcon(self)

        self.cpu = QLabel("--%", self)
        self.cpu.setFixedSize(44, 33)
        self.cpu.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.cpu.setStyleSheet("""
            color: white;
            font-size: 15px;
            font-family: Segoe UI;
            background: transparent;
        """)

        psutil.cpu_percent()  # prime: the first reading is always 0.0
        self.cpu_timer = QTimer(self)
        self.cpu_timer.timeout.connect(self.update_cpu)
        self.cpu_timer.start(1000)

        # Expanded content container
        self.expanded_content = QWidget(self)
        expanded_layout = QVBoxLayout(self.expanded_content)

        expanded_layout.setContentsMargins(15, 40, 15, 10)

        # Tab bar
        self.tabs = TabBar(self.switch_tab)
        expanded_layout.addWidget(self.tabs)

        # Content area
        self.content = QVBoxLayout()
        expanded_layout.addLayout(self.content)

        self.label = QLabel("Home")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet(
            "color: white; font-size: 16px; background: transparent;"
        )

        self.content.addWidget(self.label)

        layout.addWidget(self.expanded_content)

        self.expanded_content.hide()

        # Window positioning
        screen = QApplication.primaryScreen().geometry()

        self.collapsed_rect = self._centered_rect(
            *self.COLLAPSED, screen
        )
        self.expanded_rect = self._centered_rect(
            *self.EXPANDED, screen
        )

        self.setGeometry(self.collapsed_rect)

        # Animation
        self.anim = QPropertyAnimation(self, b"geometry")
        self.anim.setDuration(490)
        self.anim.setEasingCurve(QEasingCurve.OutQuad)

    def _centered_rect(self, w, h, screen):
        return QRect(
            screen.x() + (screen.width() - w) // 2,
            screen.y(),
            w,
            h
        )

    def _animate_to(self, rect):
        self.anim.stop()
        self.anim.setStartValue(self.geometry())
        self.anim.setEndValue(rect)
        self.anim.start()

    def enterEvent(self, event):
        self.clock.hide()
        self.cpu.hide()
        self.chip.hide()
        self.expanded_content.show()
        self._animate_to(self.expanded_rect)

    def leaveEvent(self, event):
        self.expanded_content.hide()
        self.clock.show()
        self.cpu.show()
        self.chip.show()
        self._animate_to(self.collapsed_rect)

    def resizeEvent(self, event):
        self.clock.move(24, 0)
        self.cpu.move(self.width() - self.cpu.width() - 24, 0)
        self.place_chip()

        self.logo.move((self.width() - self.logo.width()) // 2, 0)
        super().resizeEvent(event)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)

        w, h = self.width(), self.height()
        r = min(self.RADIUS, h // 2)

        path = QPainterPath()
        path.moveTo(0, 0)
        path.lineTo(w, 0)
        path.lineTo(w, h - r)
        path.arcTo(
            QRectF(w - 2 * r, h - 2 * r, 2 * r, 2 * r),
            0, -90
        )
        path.lineTo(r, h)
        path.arcTo(
            QRectF(0, h - 2 * r, 2 * r, 2 * r),
            270, -90
        )
        path.closeSubpath()

        p.fillPath(path, QColor(0, 0, 0))

    def update_clock(self):
        current_time = datetime.now().strftime("%H:%M")
        self.clock.setText(current_time)

    def update_cpu(self):
        self.cpu.setText(f"{psutil.cpu_percent():.0f}%")
        self.place_chip()

    def place_chip(self):
        # Sit the chip right next to the text, whatever its width ("5%" or "100%")
        self.cpu.ensurePolished()
        text_w = self.cpu.fontMetrics().horizontalAdvance(self.cpu.text())
        cpu_right = self.cpu.x() + self.cpu.width()
        x = cpu_right - text_w - self.chip.width() - 6
        y = (self.COLLAPSED[1] - self.chip.height()) // 2
        self.chip.move(x, y)

    def switch_tab(self, index):
        names = ["Home", "Music", "System"]
        self.label.setText(names[index])

    def mouseDoubleClickEvent(self, event):
        QApplication.quit()


app = QApplication(sys.argv)
notch = Notch()
notch.show()
sys.exit(app.exec())
