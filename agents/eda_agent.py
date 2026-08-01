from state.agent_state import AgentState
from services.data_store import DataStore

class EDAAgent:

    @staticmethod
    def analyze_data(state: AgentState):

        try:
            dataframe = DataStore.dataframe

            numeric_columns = dataframe.select_dtypes(
                include="number"
            ).columns.tolist()

            categorical_columns = dataframe.select_dtypes(
                include="object"
            ).columns.tolist()

            numeric_summary = {}

            if numeric_columns:

                numeric_summary = (
                    dataframe[numeric_columns]
                    .describe()
                    .to_dict()
                )

            correlations = {}

            if len(numeric_columns) > 1:

                correlations = (
                    dataframe[numeric_columns]
                    .corr()
                    .round(2)
                    .to_dict()
                )

            categorical_summary = {}

            for column in categorical_columns:

                categorical_summary[column] = (
                    dataframe[column]
                    .value_counts()
                    .to_dict()
                )

            eda_results = {
                "numeric_columns": numeric_columns,
                "categorical_columns": categorical_columns,
                "numeric_summary": numeric_summary,
                "correlations": correlations,
                "categorical_summary": categorical_summary
            }

            return {
                "eda_results": eda_results,
                "status": "EDA completed successfully",
                "error": ""
            }

        except Exception as error:

            return {
                "status": "EDA failed",
                "error": str(error)
            }