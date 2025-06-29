import pandas as pd
import os


def convert(input_dir, output_base):
    files = {
        "firstVForce": "GRF_F_V_PRO_right.csv",
        "firstAPForce": "GRF_F_AP_PRO_right.csv",
        "firstMLForce": "GRF_F_ML_PRO_right.csv",
        "firstAPCoP": "GRF_COP_AP_PRO_right.csv",
        "firstMLCoP": "GRF_COP_ML_PRO_right.csv",
        "secondVForce": "GRF_F_V_PRO_left.csv",
        "secondAPForce": "GRF_F_AP_PRO_left.csv",
        "secondMLForce": "GRF_F_ML_PRO_left.csv",
        "secondAPCoP": "GRF_COP_AP_PRO_left.csv",
        "secondMLCoP": "GRF_COP_ML_PRO_left.csv",
    }

    data = {}
    for label, filename in files.items():
        df = pd.read_csv(os.path.join(input_dir, filename))
        data[label] = df

    cols = ["SUBJECT_ID", "SESSION_ID", "TRIAL_ID"]

    all_keys = data["firstVForce"][cols].drop_duplicates()

    for subject_id in all_keys["SUBJECT_ID"].unique():
        subject_data = all_keys[all_keys["SUBJECT_ID"] == subject_id]

        for session_id in subject_data["SESSION_ID"].unique():
            session_data = subject_data[subject_data["SESSION_ID"] == session_id]

            output_dir = os.path.join(output_base, str(subject_id), str(session_id))
            os.makedirs(output_dir, exist_ok=True)
            i = 0
            for _, row in session_data.iterrows():
                trial_id = row["TRIAL_ID"]
                print(i)
                signal_parts = {}
                for signal_name, df in data.items():
                    mask = (
                            (df["SUBJECT_ID"] == subject_id) &
                            (df["SESSION_ID"] == session_id) &
                            (df["TRIAL_ID"] == trial_id)
                    )

                    measurement_cols = df.columns[4:]
                    values = df.loc[mask, measurement_cols]
                    signal_parts[signal_name] = values.iloc[0].reset_index(drop=True)

                if signal_parts:
                    merged = pd.DataFrame(signal_parts)
                    output_file = os.path.join(output_dir, f"{trial_id}.csv")
                    merged.to_csv(output_file, index=False)



