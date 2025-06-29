import sys
from PyQt5.QtWidgets import QApplication
from gui.startup_window import StartupWindow

if __name__ == '__main__':
    app = QApplication(sys.argv)
    startup_window = StartupWindow()
    startup_window.show()
    sys.exit(app.exec_())
