import pandas as pd
import matplotlib.pyplot as plt
import os
from data_processing import participant_measurement_data as pmd


path = r"C:\Users\admin\Documents\Moje\Praca licencjacka\Python\Aplikacja_Gutenberg_Gait\GutenbergGaitData\RAW"
os.chdir(path)
print(os.listdir())
# Anterior-Posterior GRF
ap_pro_left = pd.read_csv("GRF_F_AP_RAW_left.csv")
ap_pro_right = pd.read_csv("GRF_F_AP_RAW_right.csv")
single_record_ap_left = ap_pro_left.iloc[1, 4:]
single_record_ap_right = ap_pro_right.iloc[1, 4:]
#
#
# plt.plot(single_record_ap_right.index, single_record_ap_right, color='blue')
# plt.plot(single_record_ap_left.index, single_record_ap_left, color='red')
# plt.xlabel("Sample Index")
# plt.ylabel("Anterior-Posterior GRF [N]")
# plt.show()
#
#Medio-lateral GRF
ml_pro_left = pd.read_csv("GRF_F_ML_RAW_left.csv")
ml_pro_right = pd.read_csv("GRF_F_ML_RAW_right.csv")
single_record_ml_left = ml_pro_left.iloc[1, 4:]
single_record_ml_right = ml_pro_right.iloc[1, 4:]

plt.plot(single_record_ml_right.index, single_record_ml_right, color='blue')
plt.plot(single_record_ml_left.index, single_record_ml_left, color='red')
plt.xlabel("Sample Index")
plt.ylabel("Medio-lateral GRF [N]")
plt.show()

os.chdir(r"C:\Users\admin\Documents\Moje\Praca licencjacka\Python\Aplikacja_Gutenberg_Gait\GutenbergGaitData\PRO")

ml_pro_left = pd.read_csv("GRF_F_ML_PRO_left.csv")
ml_pro_right = pd.read_csv("GRF_F_ML_PRO_right.csv")
single_record_ml_left = ml_pro_left.iloc[1, 4:]
single_record_ml_right = ml_pro_right.iloc[1, 4:]

plt.plot(single_record_ml_right.index, single_record_ml_right, color='blue')
plt.plot(single_record_ml_left.index, single_record_ml_left, color='red')
plt.xlabel("Sample Index")
plt.ylabel("Medio-lateral GRF [N]")
plt.show()
#
# #Vertical GRF
# v_pro_left = pd.read_csv("GRF_F_V_PRO_left.csv")
# v_pro_right = pd.read_csv("GRF_F_V_PRO_right.csv")
# single_record_v_left = v_pro_left.iloc[1, 4:]
# single_record_v_right = v_pro_right.iloc[1, 4:]
#
# plt.plot(single_record_v_right.index, single_record_v_right, color='blue')
# plt.plot(single_record_v_left.index, single_record_v_left, color='red')
# plt.xlabel("Sample Index")
# plt.ylabel("Vertical GRF [N]")
# plt.show()
#
# #Cop_ap
# cop_ap_pro_left = pd.read_csv("GRF_COP_AP_PRO_left.csv")
# cop_ap_pro_right = pd.read_csv("GRF_COP_AP_PRO_right.csv")
# single_record_cop_ap_pro_left = cop_ap_pro_left.iloc[1, 4:]
# single_record_cop_ap_pro_right = cop_ap_pro_right.iloc[1, 4:]
#
# plt.plot(single_record_cop_ap_pro_right.index, single_record_cop_ap_pro_right, color='blue')
# plt.plot(single_record_cop_ap_pro_left.index, single_record_cop_ap_pro_left, color='red')
# plt.show()
#
# #Cop_ml
# cop_ml_pro_left = pd.read_csv("GRF_COP_ML_PRO_left.csv")
# cop_ml_pro_right = pd.read_csv("GRF_COP_ML_PRO_right.csv")
# single_record_cop_ml_pro_left = cop_ml_pro_left.iloc[1, 4:]
# single_record_cop_ml_pro_right = cop_ml_pro_right.iloc[1, 4:]
#
# plt.plot(single_record_cop_ml_pro_right.index, single_record_cop_ml_pro_right, color='blue')
# plt.plot(single_record_cop_ml_pro_left.index, single_record_cop_ml_pro_left, color='red')
# plt.show()
#
#
# p1 = pmd.ParticipantMeasurementData(1, path)
#
# p1.load_measurements()
# selected_data = p1.get_measurements(session=1, trial=1)
# fig, axs = plt.subplots(5, 1, figsize=(10, 20), sharex=True)
# fig.suptitle(f"Measurements for Participant ")
#

# Define measurement types and corresponding columns in selected_data
# measurements = [
#     ("Anterior-Posterior COP", 'GRF_COP_AP_PRO_left', 'GRF_COP_AP_PRO_right'),
#     ("Medio-Lateral COP", 'GRF_COP_ML_PRO_left', 'GRF_COP_ML_PRO_right'),
#     ("Anterior-Posterior Force", 'GRF_F_AP_PRO_left', 'GRF_F_AP_PRO_right'),
#     ("Medio-Lateral Force", 'GRF_F_ML_PRO_left', 'GRF_F_ML_PRO_right'),
#     ("Vertical Force", 'GRF_F_V_PRO_left', 'GRF_F_V_PRO_right')
# ]
# measurements = [
#     ("Anterior-Posterior COP", 'GRF_COP_AP_RAW_left', 'GRF_COP_AP_RAW_right'),
#     ("Medio-Lateral COP", 'GRF_COP_ML_RAW_left', 'GRF_COP_ML_RAW_right'),
#     ("Anterior-Posterior Force", 'GRF_F_AP_RAW_left', 'GRF_F_AP_RAW_right'),
#     ("Medio-Lateral Force", 'GRF_F_ML_RAW_left', 'GRF_F_ML_RAW_right'),
#     ("Vertical Force", 'GRF_F_V_RAW_left', 'GRF_F_V_RAW_right')
# ]
# for i, (title, left_col, right_col) in enumerate(measurements):
#     left_data = selected_data.get(left_col).iloc[0, 4:]
#     right_data = selected_data.get(right_col).iloc[0, 4:]
#     print(right_data)
    # if left_data is not None:
    #     axs[i].plot(left_data.index, left_data, color='red', label="Left")
    # if right_data is not None:
    #     axs[i].plot(right_data.index, right_data, color='blue', label="Right")
#
#     axs[i].set_title(title)
#     axs[i].set_ylabel("GRF [N]")
#     axs[i].legend(loc="upper right")
#
# axs[-1].set_xlabel("Sample Index")
# plt.tight_layout(rect=[0, 0.03, 1, 0.95])
# plt.show()