import os
import pandas as pd
import matplotlib.pyplot as plt

data_folder = r"C:\Users\admin\Documents\Moje\Praca licencjacka\Python\Aplikacja_Gutenberg_Gait\GutenbergGaitData"


# def load_metadata_data():
#         metadata_file = os.path.join(data_folder, "GRF_metadata.csv")
#         return pd.read_csv(metadata_file)
#
# # os.chdir(data_folder)
#
# data = load_metadata_data()
# # print(data)
#
#
#
# sex = "both"
#
#
# if sex == "female":
#         data = data[data['SEX'] == 0]
# elif sex == "male":
#         data = data[data['SEX'] == 1]
#
# average_age = data.groupby('SUBJECT_ID')['AGE'].mean().reset_index()
#
# print(average_age)
# # Plot the histogram
# fig, ax = plt.subplots()
# ax.hist(average_age["AGE"], bins=20, color='blue', edgecolor='black')
# ax.set_title(f"Age Distribution ({sex.capitalize()})")
# ax.set_xlabel("Age")
# ax.set_ylabel("Frequency")
# ax.grid(True)
# plt.show()

#
# action = 'foot_off'
# foot = 'left'
#
# df = pd.read_csv(os.path.join(data_folder, f"GRF_F_V_RAW_{foot}.csv"))
#
#         # Select the correct column for foot strike (first value) or foot off (last value)
# if action == 'foot_strike':
#         values = df['F_V_RAW_1']
#         title = f"Foot Strike Vertical Force - {foot.capitalize()} Foot"
# elif action == 'foot_off':
#         values = df.apply(lambda row: row.dropna().iloc[-1], axis=1)
#         title = f"Foot Off Vertical Force - {foot.capitalize()} Foot"
# else:
#         raise ValueError("Invalid action. Use 'foot_strike' or 'foot_off'.")
#
# # Round values to 4 decimal places
# values = values.round(4)
#
# # Plot histogram
# plt.figure(figsize=(10, 5))
# plt.hist(values, bins=30, color='skyblue', edgecolor='black', alpha=0.7)
# plt.xlabel("Vertical Force (N)")
# plt.ylabel("Frequency")
# plt.title(title)
# plt.grid(axis="y", linestyle="--", alpha=0.6)
#
# # Show plot
# plt.show()


    # Load the vertical force data file
# df = pd.read_csv(os.path.join(data_folder, f"GRF_F_V_RAW_left.csv"))

    # Initialize a list to store stance durations
# stance_durations = []

    # Iterate over each row to calculate stance duration
# for _, row in df.iterrows():
#     # Initialize the counter for frames
#     frame_count = 0
#
#     # Iterate over the columns starting from 'F_V_RAW_1'
#     for col in range(4, len(row)):  # Starting from column 1 ('F_V_RAW_1')
#         if not pd.notnull(row[col]):  # Stop when NaN is encountered
#             break
#         frame_count += 1
#     print(frame_count)
#
#     # Add the frame count for this row to the list
#     stance_durations.append(frame_count*(1/250))


# Get columns starting from 'F_V_RAW_1' (assuming the first vertical force column is 'F_V_RAW_1')
# force_columns = df.columns[4:]  # Assuming 'F_V_RAW_1' is in the 4th column (index 3)
#
#     # Use `notnull()` to create a boolean DataFrame where True means the value is valid
# valid_data = df[force_columns].notnull()
#
#     # Count the number of valid frames (True values) across the columns for each row
# frame_counts = valid_data.sum(axis=1)
#
#     # Convert frame counts to seconds (each frame represents 1/250 seconds)
# stance_durations = frame_counts * (1 / 250)
#
#
#
# print(stance_durations)
#
#     # Plot histogram of the stance durations
# plt.figure(figsize=(10, 5))
# plt.hist(stance_durations, bins=30, color='skyblue', edgecolor='black', alpha=0.7)
# plt.xlabel("Vertical Force (N)")
# plt.ylabel("Frequency")
# plt.title("A")
# plt.grid(axis="y", linestyle="--", alpha=0.6)
#
# # Show plot
# plt.show()


# metadata_df = pd.read_csv(os.path.join(data_folder, "GRF_metadata.csv"))
# walking_speed_df = pd.read_csv(os.path.join(data_folder, "GRF_walking_speed.csv"))
#
#
# # Merge the walking speed data with the metadata to get participant sex info
# merged_df = pd.merge(walking_speed_df, metadata_df[['SUBJECT_ID', 'SEX']], on='SUBJECT_ID', how='left')
# merged_df = merged_df[merged_df['SEX'] == 0]
# print(merged_df.tail(20))
#
# session_avg_speed = merged_df.groupby(['SUBJECT_ID', 'SESSION_ID'])['WALKING_SPEED'].mean().reset_index()
# # print(session_avg_speed.head(20))
#
# avg_speed_per_subject = session_avg_speed.groupby('SUBJECT_ID')['WALKING_SPEED'].mean().reset_index()
#
# # print(avg_speed_per_subject)

data = pd.read_csv(os.path.join(data_folder, "GRF_metadata.csv"))
sex = "female"
if sex == "female":
        data = data[data['SEX'] == 0]
elif sex == "male":
        data = data[data['SEX'] == 1]

data = data[data['BODY_MASS'] > 100]
print(data)