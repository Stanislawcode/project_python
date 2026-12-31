import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("Coś")
window.setGeometry(100,100,400,200)

label = QLabel("Cos tam cos", parent = window)
label.move(120,80)

window.show()
sys.exit(app.exec())