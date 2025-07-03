from data_processing.participant_measurement_data import ParticipantMeasurementData
from PyQt5.QtWidgets import (
    QMainWindow, QVBoxLayout, QMessageBox, QCheckBox, QPushButton, QWidget, QTabWidget,  QSplitter, QGroupBox,
    QFileDialog, QFormLayout, QToolBar, QAction
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt
from gui.notepad import Notepad


class PlotWindow(QMainWindow):
    def __init__(self, participant_id, data_folder, session_id, trial_id):
        super().__init__()
        self.resize(1500, 800)
        self.participant_id = participant_id
        self.data_folder = data_folder
        self.session_id = session_id
        self.trial_id = trial_id

        self.toolbar = QToolBar("Toolbar")
        self.addToolBar(self.toolbar)

        self.save_action = QAction("Save", self)
        self.save_action.triggered.connect(self.save_plot_as_image)
        self.toolbar.addAction(self.save_action)

        self.notepad_action = QAction("Notepad", self)
        self.notepad_action.triggered.connect(self.open_notepad)
        self.toolbar.addAction(self.notepad_action)

        self.setWindowTitle(f"Plot for Participant {participant_id} - Session {session_id}, Trial {trial_id}")

        main_layout = QVBoxLayout()
        splitter = QSplitter()
        measurement_groupbox = QGroupBox("Select Measurements")
        measurement_layout = QFormLayout()

        self.checkboxes = {}
        for measurement in [
            "GRF_COP_AP_PRO", "GRF_COP_ML_PRO", "GRF_F_AP_PRO", "GRF_F_ML_PRO", "GRF_F_V_PRO",
            "GRF_COP_AP_RAW", "GRF_COP_ML_RAW", "GRF_F_AP_RAW", "GRF_F_ML_RAW", "GRF_F_V_RAW"
        ]:
            checkbox = QCheckBox(measurement)
            self.checkboxes[measurement] = checkbox
            measurement_layout.addRow(checkbox)

        measurement_groupbox.setLayout(measurement_layout)
        self.tabs_checkbox = QCheckBox("Display plots in tabs")
        self.tabs_checkbox.setChecked(False)
        measurement_layout.addRow(self.tabs_checkbox)
        self.side_by_side_checkbox = QCheckBox("Display left and right plots side by side")
        self.side_by_side_checkbox.setChecked(False)
        measurement_layout.addRow(self.side_by_side_checkbox)

        self.plot_button = QPushButton("Generate Plot")
        measurement_layout.addRow(self.plot_button)
        options_widget = QWidget()
        options_widget.setLayout(measurement_layout)
        self.plots_widget = QWidget()
        self.plots_layout = QVBoxLayout()
        self.plots_widget.setLayout(self.plots_layout)
        splitter.addWidget(options_widget)
        splitter.addWidget(self.plots_widget)
        splitter.setSizes([150, 600])
        main_layout.addWidget(splitter)
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)
        self.plot_button.clicked.connect(self.generate_plots)
        self.current_canvas = None

    def generate_plots(self):
        """
        Generate plots based on selected measurement types and display mode.
        """
        selected_measurements = [
            measurement for measurement, checkbox in self.checkboxes.items() if checkbox.isChecked()
        ]

        if not selected_measurements:
            QMessageBox.warning(self, "No Measurement Selected", "Please select at least one measurement.")
            return

        participant_data = ParticipantMeasurementData(self.participant_id, self.data_folder)
        participant_data.load_measurements()

        # Clear existing plots
        for i in reversed(range(self.plots_layout.count())):
            widget = self.plots_layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()

        if self.tabs_checkbox.isChecked():
            # Display plots in tabs
            tabs = QTabWidget()
            for measurement_type in selected_measurements:
                left_measurement = f"{measurement_type}_left"
                right_measurement = f"{measurement_type}_right"
                left_data = participant_data.get_measurements(left_measurement, session=self.session_id,
                                                              trial=self.trial_id)
                right_data = participant_data.get_measurements(right_measurement, session=self.session_id,
                                                               trial=self.trial_id)

                tab = QWidget()
                tab_layout = QVBoxLayout()

                if self.side_by_side_checkbox.isChecked():
                    canvas = self.create_plot_canvas(left_data, right_data, f"{measurement_type}", is_side_by_side=True)
                else:
                    canvas = self.create_plot_canvas(left_data, right_data, f"{measurement_type}",
                                                     is_side_by_side=False)

                tab_layout.addWidget(canvas)
                tab.setLayout(tab_layout)
                tabs.addTab(tab, measurement_type)

            self.plots_layout.addWidget(tabs)
        else:
            # Display all plots in subplots on a single canvas
            num_plots = len(selected_measurements)
            fig, axes = plt.subplots(num_plots, 2 if self.side_by_side_checkbox.isChecked() else 1,
                                     figsize=(10, 5 * num_plots))
            if num_plots == 1:
                axes = [axes]  # Ensure axes is iterable for a single plot

            for i, measurement_type in enumerate(selected_measurements):
                left_measurement = f"{measurement_type}_left"
                right_measurement = f"{measurement_type}_right"
                left_data = participant_data.get_measurements(left_measurement, session=self.session_id,
                                                              trial=self.trial_id)
                right_data = participant_data.get_measurements(right_measurement, session=self.session_id,
                                                               trial=self.trial_id)

                if self.side_by_side_checkbox.isChecked():
                    ax1, ax2 = axes[i]
                    self.plot_data_on_axes(ax1, left_data, f"{measurement_type} Left", is_left_plot=True)
                    self.plot_data_on_axes(ax2, right_data, f"{measurement_type} Right", is_left_plot=False)

                    # Remove x-axis labels except for the last row
                    if i < num_plots - 1:
                        ax1.set_xlabel("")
                        ax2.set_xlabel("")
                else:
                    ax = axes[i]
                    self.plot_data_on_axes(ax, left_data, f"{measurement_type} Left", is_left_plot=True)
                    self.plot_data_on_axes(ax, right_data, f"{measurement_type} Right", is_left_plot=False)

                    # Remove x-axis labels except for the last row
                    if i < num_plots - 1:
                        ax.set_xlabel("")

            plt.tight_layout()
            canvas = FigureCanvas(fig)
            self.plots_layout.addWidget(canvas)
            self.current_canvas = canvas

    def save_plot_as_image(self):
        """
        Save the current view of the plot to a file.
        If plots are displayed in tabs, save the currently selected tab.
        For grouped view, save the entire subplot page.
        """
        if self.current_canvas is None:
            QMessageBox.warning(self, "No Plot to Save", "There is no plot to save. Generate a plot first.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Plot As", "", "PNG Files (*.png);;JPEG Files (*.jpg);;PDF Files (*.pdf)"
        )
        if not file_path:
            return

        if isinstance(self.plots_layout.itemAt(0).widget(), QTabWidget):
            tabs = self.plots_layout.itemAt(0).widget()  # Get the tab widget
            current_index = tabs.currentIndex()  # Get the currently selected tab
            current_widget = tabs.widget(current_index)  # Get the active tab's widget

            # Ensure the current widget exists
            if current_widget is not None:
                # Iterate over the current widget's layout to find the FigureCanvas
                for i in range(current_widget.layout().count()):
                    widget = current_widget.layout().itemAt(i).widget()
                    if isinstance(widget, FigureCanvas):
                        # Save the current tab's plot
                        widget.figure.savefig(file_path)
                        QMessageBox.information(self, "Save Successful", f"The plot has been saved to:\n{file_path}")
                        return

            QMessageBox.warning(self, "Save Error", "No plot found in the selected tab.")
        else:
            # Save the current canvas directly for grouped view
            self.current_canvas.figure.savefig(file_path)
            QMessageBox.information(self, "Save Successful", f"The plot has been saved to:\n{file_path}")

    def plot_data_on_axes(self, ax, data, label, is_left_plot=True):
        """
        Plots the given data on the provided axes with the given label.
        The `is_left_plot` flag determines if the plot should be red (for left) or blue (for right).
        """
        color = "red" if is_left_plot else "blue"
        if not data.empty:
            ax.plot(range(len(data.iloc[0, 4:])), data.iloc[0, 4:].values, label=label, color=color)

        # Determine Y-axis label based on measurement type
        if "COP" in label:
            y_label = "COP (m)"
        else:
            if "PRO" in label:
                y_label = "Body Weight - Normalized (%)"
            else:
                y_label = "Newton (N)"

        ax.set_title(label)
        ax.set_xlabel("Stance (%)")
        ax.set_ylabel(y_label)
        ax.grid(True)
        ax.legend()

    def create_plot_canvas(self, left_data, right_data=None, title="", is_side_by_side=True):
        """
        Create a Matplotlib canvas with the given data and title.
        If `is_side_by_side` is True, plots the left and right data on the same plot side by side.
        """
        if is_side_by_side:
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
            self.plot_data_on_axes(ax1, left_data, f"{title} Left", is_left_plot=True)
            if right_data is not None:
                self.plot_data_on_axes(ax2, right_data, f"{title} Right", is_left_plot=False)
        else:
            fig, ax = plt.subplots(figsize=(10, 5))
            self.plot_data_on_axes(ax, left_data, f"{title} Left", is_left_plot=True)
            if right_data is not None:
                self.plot_data_on_axes(ax, right_data, f"{title} Right", is_left_plot=False)

        canvas = FigureCanvas(fig)
        return canvas

    def open_notepad(self):
        """
        Open the Notepad widget with the current measurement information.
        """
        measurement_info = f"Participant {self.participant_id}, Session {self.session_id}, Trial {self.trial_id}"
        notepad = Notepad(measurement_info)
        notepad.show()

        if not hasattr(self, 'notepads'):
            self.notepads = []
        self.notepads.append(notepad)
