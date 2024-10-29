from data_processing import participant_measurement_data as pmd

data_folder = r"C:\Users\admin\Documents\Moje\Praca licencjacka\Python\Aplikacja_Gutenberg_Gait\GutenbergGaitData\PRO"
p1 = pmd.ParticipantMeasurementData(1, data_folder)
p1.load_measurements()
print(p1.get_data('GRF_COP_AP_PRO_left', 1,1).iloc[0, 4:])
