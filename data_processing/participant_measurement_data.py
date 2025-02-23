import pandas as pd
import os
import matplotlib.pyplot as plt


class ParticipantMeasurementData:
    def __init__(self, participant_id, data_folder):
        """
        Initialization of object ParticipantMeasurementData

        :param participant_id: Participant ID we want to load
        :param data_folder: Path to folder containing files with measurements
        """
        self.participant_id = participant_id
        self.data_folder = data_folder
        self.data = {}  # Dictionary for DataFrames for each measurment
        self.measurement_files = [
            'GRF_COP_AP_PRO_left.csv', 'GRF_COP_AP_PRO_right.csv',
            'GRF_COP_ML_PRO_left.csv', 'GRF_COP_ML_PRO_right.csv',
            'GRF_F_AP_PRO_left.csv', 'GRF_F_AP_PRO_right.csv',
            'GRF_F_ML_PRO_left.csv', 'GRF_F_ML_PRO_right.csv',
            'GRF_F_V_PRO_left.csv', 'GRF_F_V_PRO_right.csv',
            'GRF_COP_AP_RAW_left.csv', 'GRF_COP_AP_RAW_right.csv',
            'GRF_COP_ML_RAW_left.csv', 'GRF_COP_ML_RAW_right.csv',
            'GRF_F_AP_RAW_left.csv', 'GRF_F_AP_RAW_right.csv',
            'GRF_F_ML_RAW_left.csv', 'GRF_F_ML_RAW_right.csv',
            'GRF_F_V_RAW_left.csv', 'GRF_F_V_RAW_right.csv',
            'GRF_walking_speed.csv', "GRF_metadata.csv"
        ]

    def load_measurements(self):
        """
        Loads measurement data from CSV to separate DataFrame for participant.
        """
        for file_name in self.measurement_files:
            file_path = os.path.join(self.data_folder, file_name)

            df = pd.read_csv(file_path)

            participant_data = df[df['SUBJECT_ID'] == self.participant_id]

            # Add DataFrame to dictionary, if data for this participant exists
            if not participant_data.empty:
                self.data[file_name.replace('.csv', '')] = participant_data

    def get_measurements(self, measurement_type=None, session=None, trial=None):
        """
        Returns loaded measurement data as a dictionary of DataFrames, or a single DataFrame
        for a specific measurement type, filtered by trial ID and session ID if provided.

        :param measurement_type: (optional) The name of the file for a specific measurement type
        :param trial: (optional) Trial ID to filter the data
        :param session: (optional) Session ID to filter the data
        :return: A dictionary of DataFrames or a single DataFrame for the specified measurement type
        """
        if measurement_type:
            # Get the DataFrame for the specific measurement type
            df = self.data.get(measurement_type, pd.DataFrame())

            # Apply filtering based on session_id and trial_id if provided
            if session is not None:
                df = df[df['SESSION_ID'] == session]
            if trial is not None and 'GRF_metadata' not in measurement_type:  # Exclude trial filtering for GRF_metadata
                df = df[df['TRIAL_ID'] == trial]

            return df

        # For all measurement types, apply filtering to each DataFrame if session_id or trial_id is provided
        filtered_data = {}
        for file_name, df in self.data.items():
            if 'GRF_metadata' not in file_name:  # Skip trial filtering for GRF_metadata
                if session is not None:
                    df = df[df['SESSION_ID'] == session]
                if trial is not None:
                    df = df[df['TRIAL_ID'] == trial]
            else:
                if session is not None:
                    df = df[df['SESSION_ID'] == session]

            filtered_data[file_name] = df

        return filtered_data

    def load_metadata(data_folder):
        # Load metadata file
        metadata_file = os.path.join(data_folder, 'GRF_F_V_PRO_left.csv')
        if not os.path.exists(metadata_file):
            raise FileNotFoundError(f"{metadata_file} does not exist.")

        # Read metadata into a DataFrame
        metadata_df = pd.read_csv(metadata_file)
        return metadata_df


def plot_measurements(selected_data):
    """
    Plots five subplots for each measurement type based specific session and trial data.
    """
    fig, axs = plt.subplots(5, 1, figsize=(10, 20), sharex=True)
    fig.suptitle("Measurements for Participant")

    measurements = [
        ("Anterior-Posterior COP", 'GRF_COP_AP_PRO_left', 'GRF_COP_AP_PRO_right'),
        ("Medio-Lateral COP", 'GRF_COP_ML_PRO_left', 'GRF_COP_ML_PRO_right'),
        ("Anterior-Posterior Force", 'GRF_F_AP_PRO_left', 'GRF_F_AP_PRO_right'),
        ("Medio-Lateral Force", 'GRF_F_ML_PRO_left', 'GRF_F_ML_PRO_right'),
        ("Vertical Force", 'GRF_F_V_PRO_left', 'GRF_F_V_PRO_right')
    ]

    # Plot each measurement type in a separate subplot
    for i, (title, left_col, right_col) in enumerate(measurements):
        left_data = selected_data.get(left_col).iloc[0, 4:]
        right_data = selected_data.get(right_col).iloc[0, 4:]

        if left_data is not None:
            axs[i].plot(range(len(left_data)), left_data.values, color='red', label="Left")
        if right_data is not None:
            axs[i].plot(range(len(right_data)), right_data.values, color='blue', label="Right")

        axs[i].set_title(title)
        if 'COP' in title:
            axs[i].set_ylabel("COP (m)")
        else:
            axs[i].set_ylabel("BW (%)")
        axs[i].legend(loc="upper right")
        axs[i].grid(True)

    axs[-1].set_xlabel("Stance (%)")
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()



