from PyQt5.QtWidgets import QMainWindow, QVBoxLayout, QCheckBox, QTabWidget, QWidget, QHBoxLayout, QGroupBox, \
    QFormLayout, QPushButton, QToolBar, QAction, QMessageBox, QFileDialog
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from gui.notepad import Notepad
from data_processing.convert import convert
import matplotlib.pyplot as plt
import pandas as pd
import os


class HistogramWindow(QMainWindow):
    def __init__(self, data_folder):
        super().__init__()
        self.data_folder = data_folder
        self.df = pd.read_csv(os.path.join(self.data_folder, "GRF_metadata.csv"))
        self.setWindowTitle("Histograms for Entire Dataset")
        self.resize(1500, 800)

        self.toolbar = QToolBar("Toolbar")
        self.addToolBar(self.toolbar)

        open_main_window_action = QAction("Select measurment", self)
        open_main_window_action.triggered.connect(self.open_main_window)
        self.toolbar.addAction(open_main_window_action)

        self.save_action = QAction("Save", self)
        self.save_action.triggered.connect(self.save)
        self.toolbar.addAction(self.save_action)

        self.notepad_action = QAction("Notepad", self)
        self.notepad_action.triggered.connect(self.open_notepad)
        self.toolbar.addAction(self.notepad_action)

        self.convert_action = QAction("Convert", self)
        self.convert_action.triggered.connect(self.convert_data)
        self.toolbar.addAction(self.convert_action)

        main_layout = QHBoxLayout()

        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget)

        checkbox_group = QGroupBox("Select Histograms to Display")
        checkbox_layout = QFormLayout()

        self.age_women_checkbox = QCheckBox("Age for Women")
        self.age_men_checkbox = QCheckBox("Age for Men")
        self.age_both_sexes_checkbox = QCheckBox("Age for Both Sexes")
        self.mass_women_checkbox = QCheckBox("Mass for Women")
        self.mass_men_checkbox = QCheckBox("Mass for Men")
        self.mass_both_sexes_checkbox = QCheckBox("Mass for Both Sexes")
        self.height_women_checkbox = QCheckBox("Height for Women")
        self.height_men_checkbox = QCheckBox("Height for Men")
        self.height_both_sexes_checkbox = QCheckBox("Height for Both Sexes")
        self.walking_speed_women_checkbox = QCheckBox("Walking speed for Women")
        self.walking_speed_men_checkbox = QCheckBox("Walking speed for Men")
        self.walking_speed_both_sexes_checkbox = QCheckBox("Walking speed for Both Sexes")
        self.foot_strike_left_checkbox = QCheckBox("Foot Strike of Vertical Force for Left Foot")
        self.foot_off_left_checkbox = QCheckBox("Foot Off of Vertical Force for Left Foot")
        self.foot_strike_right_checkbox = QCheckBox("Foot Strike of Vertical Force for Right Foot")
        self.foot_off_right_checkbox = QCheckBox("Foot Off of Vertical Force for Right Foot")
        self.vertical_force_left_min_checkbox = QCheckBox("Vertical Force Min for Left Foot")
        self.vertical_force_left_max_checkbox = QCheckBox("Vertical Force Max for Left Foot")
        self.vertical_force_right_min_checkbox = QCheckBox("Vertical Force Min for Right Foot")
        self.vertical_force_right_max_checkbox = QCheckBox("Vertical Force Max for Right Foot")
        self.anterior_posterior_left_min_checkbox = QCheckBox("Anterior-Posterior Force Min for Left Foot")
        self.anterior_posterior_left_max_checkbox = QCheckBox("Anterior-Posterior Force Max for Left Foot")
        self.anterior_posterior_right_min_checkbox = QCheckBox("Anterior-Posterior Force Min for Right Foot")
        self.anterior_posterior_right_max_checkbox = QCheckBox("Anterior-Posterior Force Max for Right Foot")
        self.stance_duration_left_checkbox = QCheckBox("Stance Duration for Left Foot")
        self.stance_duration_right_checkbox = QCheckBox("Stance Duration for Right Foot")

        checkbox_layout.addRow(self.age_women_checkbox)
        checkbox_layout.addRow(self.age_men_checkbox)
        checkbox_layout.addRow(self.age_both_sexes_checkbox)
        checkbox_layout.addRow(self.mass_women_checkbox)
        checkbox_layout.addRow(self.mass_men_checkbox)
        checkbox_layout.addRow(self.mass_both_sexes_checkbox)
        checkbox_layout.addRow(self.height_women_checkbox)
        checkbox_layout.addRow(self.height_men_checkbox)
        checkbox_layout.addRow(self.height_both_sexes_checkbox)
        checkbox_layout.addRow(self.walking_speed_women_checkbox)
        checkbox_layout.addRow(self.walking_speed_men_checkbox)
        checkbox_layout.addRow(self.walking_speed_both_sexes_checkbox)
        checkbox_layout.addRow(self.foot_strike_left_checkbox)
        checkbox_layout.addRow(self.foot_off_left_checkbox)
        checkbox_layout.addRow(self.foot_strike_right_checkbox)
        checkbox_layout.addRow(self.foot_off_right_checkbox)
        checkbox_layout.addRow(self.vertical_force_left_min_checkbox)
        checkbox_layout.addRow(self.vertical_force_left_max_checkbox)
        checkbox_layout.addRow(self.vertical_force_right_min_checkbox)
        checkbox_layout.addRow(self.vertical_force_right_max_checkbox)
        checkbox_layout.addRow(self.anterior_posterior_left_min_checkbox)
        checkbox_layout.addRow(self.anterior_posterior_left_max_checkbox)
        checkbox_layout.addRow(self.anterior_posterior_right_min_checkbox)
        checkbox_layout.addRow(self.anterior_posterior_right_max_checkbox)
        checkbox_layout.addRow(self.stance_duration_left_checkbox)
        checkbox_layout.addRow(self.stance_duration_right_checkbox)

        self.generate_button = QPushButton("Generate Histograms")
        self.generate_button.clicked.connect(self.generate_histograms)

        checkbox_layout.addWidget(self.generate_button)
        checkbox_group.setLayout(checkbox_layout)

        left_widget = QWidget()
        left_layout = QVBoxLayout()
        left_layout.addWidget(checkbox_group)
        left_widget.setLayout(left_layout)

        main_layout.addWidget(left_widget)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def generate_histograms(self):
        """Generate the histograms based on selected checkboxes."""
        self.tab_widget.clear()

        if self.age_women_checkbox.isChecked():
            self.plot_age_distribution(sex="female")
        if self.age_men_checkbox.isChecked():
            self.plot_age_distribution(sex="male")
        if self.age_both_sexes_checkbox.isChecked():
            self.plot_age_distribution(sex="both_sexes")
        if self.mass_women_checkbox.isChecked():
            self.plot_mass_distribution(sex="female")
        if self.mass_men_checkbox.isChecked():
            self.plot_mass_distribution(sex="male")
        if self.mass_both_sexes_checkbox.isChecked():
            self.plot_mass_distribution(sex="both_sexes")
        if self.height_women_checkbox.isChecked():
            self.plot_height_distribution(sex="female")
        if self.height_men_checkbox.isChecked():
            self.plot_height_distribution(sex="male")
        if self.height_both_sexes_checkbox.isChecked():
            self.plot_height_distribution(sex="both_sexes")
        if self.walking_speed_women_checkbox.isChecked():
            self.plot_walking_speed(sex="female")
        if self.walking_speed_men_checkbox.isChecked():
            self.plot_walking_speed(sex="male")
        if self.walking_speed_both_sexes_checkbox.isChecked():
            self.plot_walking_speed(sex="both_sexes")
        if self.foot_strike_left_checkbox.isChecked():
            self.plot_foot_strike_foot_off_verticle_force(foot="left", action="foot_strike")
        if self.foot_off_left_checkbox.isChecked():
            self.plot_foot_strike_foot_off_verticle_force(foot="left", action="foot_off")
        if self.foot_strike_right_checkbox.isChecked():
            self.plot_foot_strike_foot_off_verticle_force(foot="right", action="foot_strike")
        if self.foot_off_right_checkbox.isChecked():
            self.plot_foot_strike_foot_off_verticle_force(foot="right", action="foot_off")
        if self.vertical_force_left_min_checkbox.isChecked():
            self.plot_vertical_force_min_max(foot="left", action="min")
        if self.vertical_force_left_max_checkbox.isChecked():
            self.plot_vertical_force_min_max(foot="left", action="max")
        if self.vertical_force_right_min_checkbox.isChecked():
            self.plot_vertical_force_min_max(foot="right", action="min")
        if self.vertical_force_right_max_checkbox.isChecked():
            self.plot_vertical_force_min_max(foot="right", action="max")
        if self.anterior_posterior_left_min_checkbox.isChecked():
            self.plot_anterior_posterior_min_max(foot="left", action="min")
        if self.anterior_posterior_left_max_checkbox.isChecked():
            self.plot_anterior_posterior_min_max(foot="left", action="max")
        if self.anterior_posterior_right_min_checkbox.isChecked():
            self.plot_anterior_posterior_min_max(foot="right", action="min")
        if self.anterior_posterior_right_max_checkbox.isChecked():
            self.plot_anterior_posterior_min_max(foot="right", action="max")
        if self.stance_duration_left_checkbox.isChecked():
            self.plot_stance_duration(foot="left")
        if self.stance_duration_right_checkbox.isChecked():
            self.plot_stance_duration(foot="right")

    def plot_age_distribution(self, sex="both_sexes"):
        df = self.df

        if sex == "female":
            df = df[df['SEX'] == 0]
        elif sex == "male":
            df = df[df['SEX'] == 1]

        avg_age = df.groupby('SUBJECT_ID')['AGE'].mean().reset_index()

        fig, ax = plt.subplots()
        ax.hist(avg_age['AGE'], bins=20, color='blue', edgecolor='black')
        ax.set_title(f"Age Distribution ({sex.capitalize()})")
        ax.set_xlabel("Age")
        ax.set_ylabel("Frequency")
        ax.grid(True)
        self.add_histogram_to_tab(fig, f"Age Distribution ({sex.capitalize()})")

    def plot_walking_speed(self, sex="both_sexes"):

        df = self.df
        walking_speed_df = pd.read_csv(os.path.join(self.data_folder, "GRF_walking_speed.csv"))

        # Merge the walking speed data with the metadata to get participant sex info
        merged_df = pd.merge(walking_speed_df, df[['SUBJECT_ID', 'SEX']], on='SUBJECT_ID', how='left')

        # Filter by sex if required
        if sex == "female":
            merged_df = merged_df[merged_df['SEX'] == 0]
        elif sex == "male":
            merged_df = merged_df[merged_df['SEX'] == 1]

        session_avg_speed = merged_df.groupby(['SUBJECT_ID', 'SESSION_ID'])['WALKING_SPEED'].mean().reset_index()

        # Calculate the average walking speed per subject (grouping by SUBJECT_ID)
        avg_speed_per_subject = session_avg_speed.groupby('SUBJECT_ID')['WALKING_SPEED'].mean().reset_index()

        # Plot the histogram of average walking speed per participant
        fig, ax = plt.subplots()
        ax.hist(avg_speed_per_subject['WALKING_SPEED'], bins=20, color='blue', edgecolor='black')
        ax.set_title(f"Average walking speed per participant ({sex.capitalize()})")
        ax.set_xlabel("Walking speed (m/s)")
        ax.set_ylabel("Frequency")
        ax.grid(True)

        # Add the histogram to the tab
        self.add_histogram_to_tab(fig, f"Average walking speed ({sex.capitalize()})")

    def plot_mass_distribution(self, sex="both_sexes"):
        df = self.df
        if sex == "female":
            df = df[df['SEX'] == 0]
        elif sex == "male":
            df = df[df['SEX'] == 1]

        avg_weight = df.groupby('SUBJECT_ID')['BODY_MASS'].mean().reset_index()

        fig, ax = plt.subplots()
        ax.hist(avg_weight['BODY_MASS'], bins=20, color='green', edgecolor='black')
        ax.set_title(f"Mass Distribution ({sex.capitalize()})")
        ax.set_xlabel("Mass (kg)")
        ax.set_ylabel("Frequency")
        ax.grid(True)
        self.add_histogram_to_tab(fig, f"Mass Distribution ({sex.capitalize()})")

    def plot_height_distribution(self, sex="both_sexes"):
        df = self.df
        if sex == "female":
            df = df[df['SEX'] == 0]
        elif sex == "male":
            df = df[df['SEX'] == 1]

        avg_weight = df.groupby('SUBJECT_ID')['HEIGHT'].mean().reset_index()

        fig, ax = plt.subplots()
        ax.hist(avg_weight['HEIGHT'], bins=20, color='red', edgecolor='black')
        ax.set_title(f"Height Distribution ({sex.capitalize()})")
        ax.set_xlabel("Height (cm)")
        ax.set_ylabel("Frequency")
        ax.grid(True)
        self.add_histogram_to_tab(fig, f"Height Distribution ({sex.capitalize()})")

    def plot_foot_strike_foot_off_verticle_force(self, foot, action):
        """
        Plots a histogram of foot strike or foot off vertical force values.

        Parameters:
            foot (str): 'left' or 'right' indicating the foot.
            action (str): 'foot_strike' or 'foot_off' indicating which event to plot.
        """

        # Load the data
        df = pd.read_csv(os.path.join(self.data_folder, f"GRF_F_V_RAW_{foot}.csv"))

        # Select the correct column for foot strike (first value) or foot off (last value)
        if action == 'foot_strike':
            values = df['F_V_RAW_1']
            title = f"Foot Strike Vertical Force - {foot.capitalize()} Foot"
        elif action == 'foot_off':
            values = df.apply(lambda row: row.dropna().iloc[-1], axis=1)
            title = f"Foot Off Vertical Force - {foot.capitalize()} Foot"
        else:
            raise ValueError("Invalid action. Use 'foot_strike' or 'foot_off'.")

        fig, ax = plt.subplots()
        ax.hist(values, bins=30, color='orange', edgecolor='black', alpha=0.7)
        ax.set_title(title)
        ax.set_xlabel("Vertical Force (N)")
        ax.set_ylabel("Frequency")
        ax.grid(True)
        self.add_histogram_to_tab(fig, title)

    def plot_vertical_force_min_max(self, foot, action):
        """
        Plots a histogram of minimum or maximum vertical force values for the specified foot.

        Parameters:
            foot (str): 'left' or 'right' indicating the foot.
            action (str): 'min' or 'max' indicating whether to plot minimum or maximum values.
        """
        df = pd.read_csv(os.path.join(self.data_folder, f"GRF_F_V_RAW_{foot}.csv"))

        if action == 'min':
            values = df.iloc[:, 4:].min(axis=1, skipna=True)
            title = f"Minimum Vertical Force - {foot.capitalize()} Foot"
        elif action == 'max':
            values = df.iloc[:, 4:].max(axis=1, skipna=True)
            title = f"Maximum Vertical Force - {foot.capitalize()} Foot"
        else:
            raise ValueError("Invalid action. Use 'min' or 'max'.")

        fig, ax = plt.subplots()
        ax.hist(values, bins=30, color='purple', edgecolor='black', alpha=0.7)
        ax.set_title(title)
        ax.set_xlabel("Vertical Force (N)")
        ax.set_ylabel("Frequency")
        ax.grid(True)

        self.add_histogram_to_tab(fig, title)

    def plot_anterior_posterior_min_max(self, foot, action):
        """
            Plots a histogram of minimum or maximum anterior posterior force values for the specified foot.

            Parameters:
                foot (str): 'left' or 'right' indicating the foot.
                action (str): 'min' or 'max' indicating whether to plot minimum or maximum values.
            """
        df = pd.read_csv(os.path.join(self.data_folder, f"GRF_F_AP_RAW_{foot}.csv"))

        if action == 'min':
            values = df.iloc[:, 4:].min(axis=1, skipna=True)
            title = f"Minimum Anterior Posterior Force - {foot.capitalize()} Foot"
        elif action == 'max':
            values = df.iloc[:, 4:].max(axis=1, skipna=True)
            title = f"Maximum Anterior Posterior Force - {foot.capitalize()} Foot"
        else:
            raise ValueError("Invalid action. Use 'min' or 'max'.")

        fig, ax = plt.subplots()
        ax.hist(values, bins=30, color='pink', edgecolor='black', alpha=0.7)
        ax.set_title(title)
        ax.set_xlabel("Anterior Posterior Force (N)")
        ax.set_ylabel("Frequency")
        ax.grid(True)

        self.add_histogram_to_tab(fig, title)

    def plot_stance_duration(self, foot):
        """
        Plots a histogram of stance phase duration for the specified foot.

        Parameters:
            foot (str): 'left' or 'right' indicating the foot.
        """

        df = pd.read_csv(os.path.join(self.data_folder, f"GRF_F_V_RAW_{foot}.csv"))
        force_columns = df.columns[4:]
        valid_data = df[force_columns].notnull()
        frame_counts = valid_data.sum(axis=1)
        stance_durations = frame_counts * (1 / 250)
        fig, ax = plt.subplots()
        ax.hist(stance_durations, bins=30, color='brown', edgecolor='black', alpha=0.7)
        ax.set_title(f"Stance Duration - {foot.capitalize()} Foot")
        ax.set_xlabel("Duration (seconds)")
        ax.set_ylabel("Frequency")
        ax.grid(True)

        self.add_histogram_to_tab(fig, f"Stance Duration - {foot.capitalize()} Foot")

    def add_histogram_to_tab(self, fig, tab_title):
        """Add the generated histogram to the tab widget."""
        canvas = FigureCanvas(fig)
        tab_widget = QWidget()
        tab_layout = QVBoxLayout()
        tab_layout.addWidget(canvas)
        tab_widget.setLayout(tab_layout)
        self.tab_widget.addTab(tab_widget, tab_title)

    def open_main_window(self):
        from gui.main_window import MeasurementApp
        self.main_window = MeasurementApp(self.data_folder)
        self.main_window.show()

    def save(self):
        """Save the currently active tab's plot directly."""
        current_tab_index = self.tab_widget.currentIndex()
        if current_tab_index != -1:
            current_tab = self.tab_widget.widget(current_tab_index)
            canvas = current_tab.findChild(FigureCanvas)
            if canvas:
                file_path, _ = QFileDialog.getSaveFileName(
                    self, "Save Plot", "", "PDF File (*.pdf);;PNG Image (*.png);;JPEG Image (*.jpg);;All Files (*)"
                )

                if file_path:
                    try:
                        if not file_path.endswith(('.pdf', '.png', '.jpg')):
                            file_path += '.png'

                        canvas.figure.savefig(file_path)
                        QMessageBox.information(self, "Save Successful", f"Plot saved to {file_path}")
                    except Exception as e:
                        QMessageBox.critical(self, "Save Failed", f"Failed to save plot: {e}")
            else:
                QMessageBox.warning(self, "No Plot", "No plot found in the selected tab.")
        else:
            QMessageBox.warning(self, "No Tab", "No tab is selected.")
    def open_notepad(self):
        """
        Open the Notepad widget when the Notepad button is clicked.
        """
        notepad = Notepad("Entire Dataset")
        notepad.show()

        if not hasattr(self, 'notepads'):
            self.notepads = []
        self.notepads.append(notepad)

    def convert_data(self):
        output_folder = QFileDialog.getExistingDirectory(self, "Select Output Folder")
        try:
            convert(self.data_folder, output_folder)
            QMessageBox.information(self, "Convert", "Data conversion completed successfully.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred during conversion:\n{e}")