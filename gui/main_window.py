import sys
from PyQt5.QtWidgets import QApplication, QMainWindow

from .tank_ui import Render_tank  
from model.tank import Tank


class MainWindow(QMainWindow):
    def __init__(self, WIDTH, HEIGHT):
        super().__init__()
        self.setWindowTitle("Tank")
        self.resize(WIDTH, HEIGHT)

        self.canvas = Render_tank(Tank(100,50,200 ,80,200,80,WIDTH,100,2))
        self.setCentralWidget(self.canvas)  



