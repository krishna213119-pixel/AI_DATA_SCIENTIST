from state.agent_state import AgentState
from services.data_store import DataStore


class DataCleaningAgent:

    @staticmethod
    def clean_data(state: AgentState):

        try:
            dataframe = DataStore.dataframe

            missing_before = int(
                dataframe.isnull().sum().sum()
            )

            duplicates_before = int(
                dataframe.duplicated().sum()
            )

            dataframe = dataframe.drop_duplicates()

            numeric_columns = dataframe.select_dtypes(
                include="number"
            ).columns

            for column in numeric_columns:

                if dataframe[column].isnull().sum() > 0:

                    median_value = dataframe[column].median()

                    dataframe[column] = dataframe[column].fillna(
                        median_value
                    )

            categorical_columns = dataframe.select_dtypes(
                include="object"
            ).columns

            for column in categorical_columns:

                if dataframe[column].isnull().sum() > 0:

                    mode_value = dataframe[column].mode()

                    if not mode_value.empty:

                        dataframe[column] = dataframe[
                            column
                        ].fillna(
                            mode_value[0]
                        )

            DataStore.dataframe = dataframe

            missing_after = int(
                dataframe.isnull().sum().sum()
            )

            duplicates_after = int(
                dataframe.duplicated().sum()
            )

            cleaning_report = {
                "missing_values_before": missing_before,
                "missing_values_after": missing_after,
                "duplicates_before": duplicates_before,
                "duplicates_after": duplicates_after,
                "rows_after_cleaning": int(
                    dataframe.shape[0]
                )
            }

            return {
                "cleaning_report": cleaning_report,
                "status": "Data cleaned successfully",
                "error": ""
            }

        except Exception as error:

            return {
                "status": "Data cleaning failed",
                "error": str(error)
            }