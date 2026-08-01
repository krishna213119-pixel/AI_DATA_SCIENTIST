import os

import joblib


class OutputService:

    @staticmethod
    def create_output_folder():

        os.makedirs(
            "outputs",
            exist_ok=True
        )

    @staticmethod
    def save_cleaned_data(
        dataframe
    ):

        OutputService.create_output_folder()

        file_path = (
            "outputs/"
            "cleaned_data.csv"
        )

        dataframe.to_csv(
            file_path,
            index=False
        )

        return file_path

    @staticmethod
    def save_model(
        model
    ):

        OutputService.create_output_folder()

        file_path = (
            "outputs/"
            "trained_model.joblib"
        )

        joblib.dump(
            model,
            file_path
        )

        return file_path

    @staticmethod
    def save_report(
        report
    ):

        OutputService.create_output_folder()

        file_path = (
            "outputs/"
            "final_report.md"
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                report
            )

        return file_path