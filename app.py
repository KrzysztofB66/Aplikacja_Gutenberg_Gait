import sys
from PyQt5.QtWidgets import QApplication
from gui.main_window import MeasurementApp

if __name__ == '__main__':
    app = QApplication(sys.argv)
    data_folder = r"C:\Users\admin\Documents\Moje\Praca licencjacka\Python\Aplikacja_Gutenberg_Gait\GutenbergGaitData\PRO"
    main_window = MeasurementApp(data_folder)
    main_window.show()
    sys.exit(app.exec_())
