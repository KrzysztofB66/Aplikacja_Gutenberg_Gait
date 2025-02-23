from data_processing import participant_measurement_data as pmd

data_folder = r"C:\Users\admin\Documents\Moje\Praca licencjacka\Python\Aplikacja_Gutenberg_Gait\GutenbergGaitData\RAW"
p1 = pmd.ParticipantMeasurementData(4, data_folder)
p1.load_measurements()
measurments = p1.get_measurements(None, 25,1)
walking_speed = measurments.get('GRF_walking_speed')
print(walking_speed.iloc[0, 4])