import sys
from gui.main_window import MainWindow
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from PyQt5.QtWidgets import QApplication



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow(900,900)
    window.show()
    sys.exit(app.exec_())