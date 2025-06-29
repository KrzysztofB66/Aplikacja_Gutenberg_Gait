from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QListWidget, QComboBox, QPushButton,
    QLabel, QHBoxLayout, QMessageBox
)
from PyQt5.QtCore import Qt
from gui.plot_window import PlotWindow
from data_processing.participant_measurement_data import *
import pandas as pd
import os


class MeasurementApp(QMainWindow):
    def __init__(self, data_folder):
        super().__init__()
        self.data_folder = data_folder
        self.setWindowTitle("Gait Data Viewer")
        self.resize(800, 600)

        main_layout = QHBoxLayout()

        left_widget = QWidget()
        left_layout = QVBoxLayout()

        self.participant_list = QComboBox()
        self.session_list = QComboBox()
        self.trial_list = QListWidget()
        self.load_button = QPushButton("Load Measurement")
        self.histogram_button = QPushButton("Open Histogram Window")

        left_layout.addWidget(QLabel("Select Participant"))
        left_layout.addWidget(self.participant_list)
        left_layout.addWidget(QLabel("Select Session"))
        left_layout.addWidget(self.session_list)
        left_layout.addWidget(QLabel("Select Trial"))
        left_layout.addWidget(self.trial_list)
        left_layout.addWidget(self.load_button)
        left_layout.addWidget(self.histogram_button)

        self.loading_label = QLabel("Loading measurment...")
        self.loading_label.setAlignment(Qt.AlignCenter)
        self.loading_label.setStyleSheet("color: blue; font-weight: bold;")
        self.loading_label.setVisible(False)
        left_layout.addWidget(self.loading_label)

        left_widget.setLayout(left_layout)
        main_layout.addWidget(left_widget)

        main_widget = QWidget()
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)

        self.data_cache = {}
        self.plot_windows = []  # Lista do przechowywania otwartych okienek wykresów

        self.load_list_data()
        self.participant_list.currentIndexChanged.connect(self.load_sessions)
        self.session_list.currentIndexChanged.connect(self.load_trials)
        self.load_button.clicked.connect(self.plot_selected_measurement)
        self.histogram_button.clicked.connect(self.open_histogram_window)

    def load_list_data(self):
        self.metadata_df = pd.read_csv(os.path.join(self.data_folder, 'GRF_F_V_PRO_left.csv'))
        participants = self.metadata_df['SUBJECT_ID'].unique()
        self.participant_list.addItems(map(str, participants))

    def load_sessions(self):
        participant_id = int(self.participant_list.currentText())
        self.session_list.clear()
        self.trial_list.clear()
        participant_sessions = self.metadata_df[self.metadata_df['SUBJECT_ID'] == participant_id]
        sessions = participant_sessions['SESSION_ID'].unique()
        self.session_list.addItems(map(str, sessions))

    def load_trials(self):
        if self.participant_list.currentText() and self.session_list.currentText():
            participant_id = int(self.participant_list.currentText())
            session_id = int(self.session_list.currentText())
            self.trial_list.clear()
            trials = self.metadata_df[
                (self.metadata_df['SUBJECT_ID'] == participant_id) &
                (self.metadata_df['SESSION_ID'] == session_id)
            ]['TRIAL_ID'].unique()
            self.trial_list.addItems(map(str, trials))

    def plot_selected_measurement(self):
        try:
            participant_id = int(self.participant_list.currentText())
            session_id = int(self.session_list.currentText())
            trial_id = int(self.trial_list.currentItem().text()) if self.trial_list.currentItem() else None

            if trial_id is None:
                raise ValueError("Please select a trial.")

            self.loading_label.setVisible(True)
            self.repaint()

            if (participant_id, session_id) not in self.data_cache:
                participant_data = ParticipantMeasurementData(participant_id, self.data_folder)
                participant_data.load_measurements()
                self.data_cache[(participant_id, session_id)] = participant_data
            else:
                participant_data = self.data_cache[(participant_id, session_id)]

            plot_window = PlotWindow(participant_id, self.data_folder, session_id, trial_id)
            self.plot_windows.append(plot_window)
            plot_window.show()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
        finally:
            self.loading_label.setVisible(False)

    def open_histogram_window(self):
        try:
            from gui.histogram_window import HistogramWindow
            self.histogram_window = HistogramWindow(self.data_folder)
            self.histogram_window.show()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))