from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QTextEdit, QPushButton, QFileDialog, QMessageBox
)
from PyQt5.QtCore import QDateTime


class Notepad(QWidget):
    def __init__(self, measurement_info):
        """
        Initialize the Notepad widget.

        :param measurement_info: A string containing details about the measurement (e.g., from the window title).
        """
        super().__init__()

        self.measurement_info = measurement_info
        self.setWindowTitle("Notepad")

        # Layout
        layout = QVBoxLayout()

        # Text editor
        self.text_edit = QTextEdit(self)
        layout.addWidget(self.text_edit)

        # Buttons
        self.save_button = QPushButton("Save to File")
        self.load_button = QPushButton("Load from File")
        layout.addWidget(self.save_button)
        layout.addWidget(self.load_button)

        self.setLayout(layout)

        # Populate the text editor with initial content
        self.initialize_content()

        # Connect buttons
        self.save_button.clicked.connect(self.save_to_file)
        self.load_button.clicked.connect(self.load_from_file)

    def initialize_content(self):
        """
        Populate the text editor with the date and measurement information.
        """
        current_date = QDateTime.currentDateTime().toString("yyyy-MM-dd HH:mm:ss")
        initial_content = f"Date: {current_date}\nMeasurement Info: {self.measurement_info}\n\n"
        self.text_edit.setPlainText(initial_content)

    def save_to_file(self):
        """
        Save the content of the text editor to a text file.
        """
        file_path, _ = QFileDialog.getSaveFileName(self, "Save File", "", "Text Files (*.txt);;All Files (*)")

        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as file:
                    file.write(self.text_edit.toPlainText())
                QMessageBox.information(self, "Success", f"File saved to {file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to save file: {e}")

    def load_from_file(self):
        """
        Load content from a text file into the text editor.
        """
        file_path, _ = QFileDialog.getOpenFileName(self, "Open File", "", "Text Files (*.txt);;All Files (*)")

        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    content = file.read()
                self.text_edit.setPlainText(content)
                QMessageBox.information(self, "Success", f"File loaded from {file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to load file: {e}")
