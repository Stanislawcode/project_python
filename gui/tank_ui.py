import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from PyQt5.QtCore import Qt, QPointF
from PyQt5.QtGui import QPainter, QPen, QBrush, QPolygonF
from PyQt5.QtWidgets import QApplication, QWidget

from model.tank import Tank
WIDTH = 900
HEIGHT = 900
class Render_tank(QWidget):
    def __init__(self, shape):
        super().__init__()
        self.shape = shape
        self.setWindowTitle("Drawing example")
        self.resize(WIDTH,HEIGHT)
 
    def paintEvent(self, event):
        # Qt calls this whenever the widget needs repainting
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(QPen(Qt.black, 3))
        painter.setBrush(QBrush(Qt.cyan))
 
        polygon = QPolygonF([QPointF(x, y) for x, y in self.shape.tank_shape()])
        painter.drawPolygon(polygon)
 
 
if __name__ == "__main__":
    app = QApplication(sys.argv)
    canvas = Render_tank(Tank(100,50,200 ,80,200,80,WIDTH,100,2))
    canvas.show()
    sys.exit(app.exec_())