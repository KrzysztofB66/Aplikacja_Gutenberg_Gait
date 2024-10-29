import pandas as pd
import matplotlib.pyplot as plt
import os


path = r"C:\Users\admin\Documents\Moje\Praca licencjacka\Python\Aplikacja_Gutenberg_Gait\GutenbergGaitData\PRO"
os.chdir(path)
print(os.listdir())
# Anterior-Posterior GRF
ap_pro_left = pd.read_csv("GRF_F_AP_PRO_left.csv")
ap_pro_right = pd.read_csv("GRF_F_AP_PRO_right.csv")
single_record_ap_left = ap_pro_left.iloc[1, 4:]
single_record_ap_right = ap_pro_right.iloc[1, 4:]


plt.plot(single_record_ap_right.index, single_record_ap_right, color='blue')
plt.plot(single_record_ap_left.index, single_record_ap_left, color='red')
plt.xlabel("Sample Index")
plt.ylabel("Anterior-Posterior GRF [N]")
plt.show()

#Medio-lateral GRF
ml_pro_left = pd.read_csv("GRF_F_ML_PRO_left.csv")
ml_pro_right = pd.read_csv("GRF_F_ML_PRO_right.csv")
single_record_ml_left = ml_pro_left.iloc[1, 4:]
single_record_ml_right = ml_pro_right.iloc[1, 4:]

plt.plot(single_record_ml_right.index, single_record_ml_right, color='blue')
plt.plot(single_record_ml_left.index, single_record_ml_left, color='red')
plt.xlabel("Sample Index")
plt.ylabel("Medio-lateral GRF [N]")
plt.show()

#Vertical GRF
v_pro_left = pd.read_csv("GRF_F_V_PRO_left.csv")
v_pro_right = pd.read_csv("GRF_F_V_PRO_right.csv")
single_record_v_left = v_pro_left.iloc[1, 4:]
single_record_v_right = v_pro_right.iloc[1, 4:]

plt.plot(single_record_v_right.index, single_record_v_right, color='blue')
plt.plot(single_record_v_left.index, single_record_v_left, color='red')
plt.xlabel("Sample Index")
plt.ylabel("Vertical GRF [N]")
plt.show()

#Cop_ap
cop_ap_pro_left = pd.read_csv("GRF_COP_AP_PRO_left.csv")
cop_ap_pro_right = pd.read_csv("GRF_COP_AP_PRO_right.csv")
single_record_cop_ap_pro_left = cop_ap_pro_left.iloc[1, 4:]
single_record_cop_ap_pro_right = cop_ap_pro_right.iloc[1, 4:]

plt.plot(single_record_cop_ap_pro_right.index, single_record_cop_ap_pro_right, color='blue')
plt.plot(single_record_cop_ap_pro_left.index, single_record_cop_ap_pro_left, color='red')
plt.show()

#Cop_ml
cop_ml_pro_left = pd.read_csv("GRF_COP_ML_PRO_left.csv")
cop_ml_pro_right = pd.read_csv("GRF_COP_ML_PRO_right.csv")
single_record_cop_ml_pro_left = cop_ml_pro_left.iloc[1, 4:]
single_record_cop_ml_pro_right = cop_ml_pro_right.iloc[1, 4:]

plt.plot(single_record_cop_ml_pro_right.index, single_record_cop_ml_pro_right, color='blue')
plt.plot(single_record_cop_ml_pro_left.index, single_record_cop_ml_pro_left, color='red')
plt.show()

