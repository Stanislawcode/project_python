import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from PyQt5.QtCore import Qt, QPointF, QRectF, QLineF, QTimer
from PyQt5.QtGui import QPainter, QPen, QColor, QPolygonF, QFont
from PyQt5.QtWidgets import QWidget


FPS = 60
BLACK = QColor(20, 20, 20)
BLUE = QColor(30, 144, 255)
WHITE = QColor(220, 220, 220)
GRAY = QColor(100, 100, 100)
WIDTH = 900
HEIGHT = 900
class Render_tank(QWidget):
    def __init__(self, shape):
        super().__init__()
        self.shape = shape
        self.setFocusPolicy(Qt.StrongFocus)
        self.resize(WIDTH,HEIGHT)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(1000//FPS)

    def tick(self):
        self.shape.update()
        self.update()

    
    def keyPressEvent(self, event):
        if event.isAutoRepeat():
            return
        tank = self.shape
        if event.key() == Qt.Key_Up:
            tank.is_filling = not tank.is_filling
        elif event.key() == Qt.Key_Down:
            tank.is_draining = not tank.is_draining
        elif event.key() == Qt.Key_R:
            tank.current_level = 0.0
            tank.is_filling = tank.is_draining = False


 
    def paintEvent(self, event):
        polygon = QPolygonF([QPointF(x, y) for x, y in self.shape.tank_shape()])
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.fillRect(self.rect(), BLACK)

        liquid_top = self.shape.start_y + self.shape.total_height - self.shape.current_level
        bottom = self.shape.start_y + self.shape.total_height

        if self.shape.current_level > 0:
            painter.save()
            painter.setClipRect(QRectF(0, liquid_top, WIDTH, self.shape.current_level))
            painter.setPen(Qt.NoPen)
            painter.setBrush(BLUE)
            painter.drawPolygon(polygon)
            painter.restore()

        painter.setPen(QPen(GRAY,4))
        painter.setBrush(Qt.NoBrush)
        painter.drawPolygon(polygon)

        cx = self.shape.center_x
        if self.shape.is_filling and self.shape.current_level < self.shape.total_height:
            painter.setPen(QPen(BLUE, 8, Qt.SolidLine, Qt.FlatCap))
            painter.drawLine(QLineF(cx, self.shape.start_y - 50, cx, liquid_top))
        if self.shape.is_draining and self.shape.current_level > 0:
            painter.setPen(QPen(BLUE, 6, Qt.SolidLine, Qt.FlatCap))
            painter.drawLine(QLineF(cx, bottom, cx, HEIGHT))
        self.draw_ui(painter)

    def draw_ui(self, painter):
        painter.setFont(QFont("Arial", 14))
        painter.setPen(WHITE)

        status_in = "OTWARTY" if self.shape.is_filling else "ZAMKNIĘTY"
        status_out = "OTWARTY" if self.shape.is_draining else "ZAMKNIĘTY"
        percent = int(self.shape.current_level / self.shape.total_height * 100)
 
        painter.drawText(10, 30, f"Poziom: {percent}%")
        painter.drawText(10, 60, f"Stan wejścia: {status_in}")
        painter.drawText(10, 90, f"Stan wyjścia: {status_out}")

        
 
 
