from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QListWidget, QComboBox, QPushButton, QLabel, QHBoxLayout
from gui.plot_canvas import PlotCanvas
from data_processing.participant_measurement_data import ParticipantMeasurementData
from data_processing.participant_measurement_data import plot_measurements

class MeasurementApp(QMainWindow):
    def __init__(self, data_folder):
        super().__init__()
        self.data_folder = data_folder
        self.setWindowTitle("Gait Data Viewer")

        # Main layout
        main_layout = QHBoxLayout()

        # Left side for selection menus and lists
        left_widget = QWidget()
        left_layout = QVBoxLayout()

        # Combo boxes for selecting Subject, Session, and Trial
        self.participant_list = QComboBox()
        self.session_list = QComboBox()
        self.trial_list = QListWidget()
        self.plot_button = QPushButton("Plot Measurement")

        # Add widgets to left layout
        left_layout.addWidget(QLabel("Select Participant"))
        left_layout.addWidget(self.participant_list)
        left_layout.addWidget(QLabel("Select Session"))
        left_layout.addWidget(self.session_list)
        left_layout.addWidget(QLabel("Select Trial"))
        left_layout.addWidget(self.trial_list)
        left_layout.addWidget(self.plot_button)
        left_widget.setLayout(left_layout)

        # Right side for the plot canvas
        self.plot_widget = PlotCanvas()

        # Add both left widget and plot widget to main layout
        main_layout.addWidget(left_widget)
        main_layout.addWidget(self.plot_widget)

        # Main widget and set layout
        main_widget = QWidget()
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)

        # Load metadata and connect signals
        self.load_metadata()
        self.participant_list.currentIndexChanged.connect(self.load_sessions)
        self.session_list.currentIndexChanged.connect(self.load_trials)
        self.plot_button.clicked.connect(self.plot_selected_measurement)

    def load_metadata(self):
        # Load metadata and populate participant list
        metadata_df = ParticipantMeasurementData.load_metadata(self.data_folder)
        self.metadata_df = metadata_df  # Store metadata for further filtering

        # Get unique participant IDs and populate combo box
        participants = metadata_df['SUBJECT_ID'].unique()
        self.participant_list.addItems(map(str, participants))

    def load_sessions(self):
        participant_id = int(self.participant_list.currentText())

        # Clear previous session and trial selections
        self.session_list.clear()
        self.trial_list.clear()

        # Filter metadata for the selected participant and get unique session IDs
        participant_sessions = self.metadata_df[self.metadata_df['SUBJECT_ID'] == participant_id]
        sessions = participant_sessions['SESSION_ID'].unique()

        # Populate session list
        self.session_list.addItems(map(str, sessions))

    def load_trials(self):
        # Ensure participant and session are selected
        if self.participant_list.currentText() and self.session_list.currentText():
            participant_id = int(self.participant_list.currentText())
            session_id = int(self.session_list.currentText())

            # Clear previous trial selection
            self.trial_list.clear()

            # Filter metadata for the selected participant and session to get trials
            trials = self.metadata_df[
                (self.metadata_df['SUBJECT_ID'] == participant_id) &
                (self.metadata_df['SESSION_ID'] == session_id)
                ]['TRIAL_ID'].unique()

            # Populate trial list
            self.trial_list.addItems(map(str, trials))

    def plot_selected_measurement(self):
        participant_id = int(self.participant_list.currentText())
        session_id = int(self.session_list.currentText())
        trial_id = int(self.trial_list.currentItem().text()) if self.trial_list.currentItem() else None

        # Retrieve and filter the data for the selected participant, session, and trial
        participant_data = ParticipantMeasurementData(participant_id, self.data_folder)
        participant_data.load_measurements()
        selected_data = participant_data.get_data(session=session_id, trial=trial_id)
        #print(selected_data.get('GRF_F_V_PRO_left').iloc[0, 4:])
        plot_measurements(selected_data)



