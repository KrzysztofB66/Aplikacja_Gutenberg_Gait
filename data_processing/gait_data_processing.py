import pandas as pd
import os


class ParticipantData:
    def __init__(self, participant_id, data_folder):
        """
        Inicjalizuje obiekt ParticipantData.

        :param participant_id: ID uczestnika, którego dane chcemy załadować
        :param data_folder: Ścieżka do folderu zawierającego pliki CSV z danymi
        """
        self.participant_id = participant_id
        self.data_folder = data_folder
        self.data = pd.DataFrame()

    def load_data(self):
        """
        Ładuje dane o uczestniku z wielu plików CSV i zapisuje je w jednym DataFrame.
        """
        all_data = []  # Lista na dane z różnych plików

        # Iteracja przez wszystkie pliki CSV w folderze
        for file_name in os.listdir(self.data_folder):
            if file_name.endswith('.csv'):
                file_path = os.path.join(self.data_folder, file_name)

                # Wczytaj dane z pliku CSV
                df = pd.read_csv(file_path)

                # Filtrowanie danych dla konkretnego uczestnika
                participant_data = df[df['participant_id'] == self.participant_id]

                if not participant_data.empty:
                    all_data.append(participant_data)

        # Konkatenacja wszystkich danych w jeden DataFrame
        if all_data:
            self.data = pd.concat(all_data, ignore_index=True)
        else:
            print(f"Nie znaleziono danych dla uczestnika o ID {self.participant_id}")

    def get_data(self):
        """
        Zwraca załadowane dane o uczestniku w postaci DataFrame.

        :return: pandas.DataFrame z danymi o uczestniku
        """
        return self.data

# Przykład użycia:
# participant = ParticipantData(participant_id=123, data_folder="sciezka/do/folderu/z/plikami")
# participant.load_data()
# data_df = participant.get_data()
# print(data_df)
