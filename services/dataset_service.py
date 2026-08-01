import pandas as pd


class DatasetService:

    @staticmethod
    def load_dataset(
        file_path
    ) :

        dataframe = pd.read_csv(
            file_path
        )

        return dataframe