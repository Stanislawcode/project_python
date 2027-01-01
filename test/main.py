import sys

from PyQt5.QtCore import Qt, QPointF, QRectF, QLineF, QTimer
from PyQt5.QtGui import QPainter, QPen, QColor, QPolygonF, QFont
from PyQt5.QtWidgets import QApplication, QWidget

WIDTH, HEIGHT = 800, 600
FPS = 60
BLACK = QColor(20, 20, 20)
BLUE = QColor(30, 144, 255)
WHITE = QColor(220, 220, 220)
GRAY = QColor(100, 100, 100)


class TankSimulation(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Symulacja zbiornika")
        self.setFixedSize(WIDTH, HEIGHT)

        # Geometria
        self.center_x = WIDTH / 2
        self.start_y = 100
        self.top_h, self.mid_h, self.bot_h = 80, 200, 80
        self.w_top_wide, self.w_mid, self.w_bot_narrow = 300, 200, 40
        self.total_height = self.top_h + self.mid_h + self.bot_h

        self.current_level = 0.0
        self.is_filling = False
        self.is_draining = False
        self.flow_rate = 2.0

        self.tank_polygon = self._make_tank_polygon()

        # QTimer zastepuje petle while i clock.tick()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(1000 // FPS)

    def _make_tank_polygon(self):
        cx = self.center_x
        y0 = self.start_y
        y1 = y0 + self.top_h
        y2 = y1 + self.mid_h
        y3 = y0 + self.total_height
        top, mid, bot = self.w_top_wide / 2, self.w_mid / 2, self.w_bot_narrow / 2

        points = [
            (cx - top, y0), (cx + top, y0),
            (cx + mid, y1), (cx + mid, y2),
            (cx + bot, y3), (cx - bot, y3),
            (cx - mid, y2), (cx - mid, y1),
        ]
        return QPolygonF([QPointF(x, y) for x, y in points])

    def keyPressEvent(self, event):
        if event.isAutoRepeat():
            return
        if event.key() == Qt.Key_Up:
            self.is_filling = not self.is_filling
        elif event.key() == Qt.Key_Down:
            self.is_draining = not self.is_draining
        elif event.key() == Qt.Key_R:
            self.current_level = 0.0
            self.is_filling = False
            self.is_draining = False

    def tick(self):
        if self.is_filling:
            self.current_level += self.flow_rate
        if self.is_draining:
            self.current_level -= self.flow_rate
        self.current_level = max(0.0, min(self.current_level, self.total_height))
        self.update()  # zleca ponowne rysowanie (paintEvent)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.fillRect(self.rect(), BLACK)

        liquid_top = self.start_y + self.total_height - self.current_level
        bottom = self.start_y + self.total_height

        # Ciecz: caly ksztalt zbiornika przyciety do aktualnego poziomu
        if self.current_level > 0:
            painter.save()
            painter.setClipRect(QRectF(0, liquid_top, WIDTH, self.current_level))
            painter.setPen(Qt.NoPen)
            painter.setBrush(BLUE)
            painter.drawPolygon(self.tank_polygon)
            painter.restore()

        # Obrys zbiornika
        painter.setPen(QPen(GRAY, 4))
        painter.setBrush(Qt.NoBrush)
        painter.drawPolygon(self.tank_polygon)

        # Strumienie
        cx = self.center_x
        if self.is_filling and self.current_level < self.total_height:
            painter.setPen(QPen(BLUE, 8, Qt.SolidLine, Qt.FlatCap))
            painter.drawLine(QLineF(cx, self.start_y - 50, cx, liquid_top))
        if self.is_draining and self.current_level > 0:
            painter.setPen(QPen(BLUE, 6, Qt.SolidLine, Qt.FlatCap))
            painter.drawLine(QLineF(cx, bottom, cx, HEIGHT))

        self.draw_ui(painter)

    def draw_ui(self, painter):
        painter.setFont(QFont("Arial", 14))
        painter.setPen(WHITE)

        status_in = "OTWARTY" if self.is_filling else "ZAMKNIĘTY"
        status_out = "OTWARTY" if self.is_draining else "ZAMKNIĘTY"
        percent = int(self.current_level / self.total_height * 100)

        painter.drawText(10, 30, f"Poziom: {percent}%")
        painter.drawText(10, 60, f"Stan wejścia: {status_in}")
        painter.drawText(10, 90, f"Stan wyjścia: {status_out}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TankSimulation()
    window.show()
    sys.exit(app.exec_())
