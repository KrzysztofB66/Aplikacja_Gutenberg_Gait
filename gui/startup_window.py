from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QFileDialog, QMessageBox
)
from gui.histogram_window import HistogramWindow


class StartupWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Databse viewer")
        self.setMinimumWidth(700)
        self.setup_ui()

    def setup_ui(self):
        self.label = QLabel("Folder path:")
        self.path_input = QLineEdit()
        self.browse_button = QPushButton("...")
        self.next_button = QPushButton("OK")

        hbox = QHBoxLayout()
        hbox.addWidget(self.path_input)
        hbox.addWidget(self.browse_button)

        vbox = QVBoxLayout()
        vbox.addWidget(self.label)
        vbox.addLayout(hbox)
        vbox.addWidget(self.next_button)

        self.setLayout(vbox)

        self.browse_button.clicked.connect(self.browse_folder)
        self.next_button.clicked.connect(self.launch_main_window)

    def browse_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Choose the folder with the database")
        if folder:
            self.path_input.setText(folder)

    def launch_main_window(self):
        path = self.path_input.text().strip()
        if not path:
            QMessageBox.warning(self, "ERROR", "Please provide the folder path to the databse.")
            return

        self.histogram_window = HistogramWindow(path)
        self.histogram_window.show()
        self.close()
