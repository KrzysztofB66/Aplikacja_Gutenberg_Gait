from data_processing import participant_measurement_data as gdp
import matplotlib.pyplot as plt

# path = r"C:\Users\admin\Documents\Moje\Praca licencjacka\Python\Aplikacja_Gutenberg_Gait\GutenbergGaitData\PRO"
# participant = gdp.ParticipantMeasurementData(participant_id=111, data_folder=path)
# participant.load_measurements()
# data_df = participant.get_data('GRF_F_AP_PRO_left')
# print(data_df)
#
#
# single_record_ap_left = data_df.iloc[1, 4:]
# plt.plot(single_record_ap_left.index, single_record_ap_left, color='blue')
# plt.xlabel("Sample Index")
# plt.ylabel("Anterior-Posterior GRF [N]")
# plt.show()
#

import sys
from PyQt5.QtWidgets import QApplication
from gui.main_window import MeasurementApp  # Import main window from GUI package

if __name__ == '__main__':
    app = QApplication(sys.argv)
    data_folder = r"C:\Users\admin\Documents\Moje\Praca licencjacka\Python\Aplikacja_Gutenberg_Gait\GutenbergGaitData\PRO"
    main_window = MeasurementApp(data_folder)
    main_window.show()
    sys.exit(app.exec_())
