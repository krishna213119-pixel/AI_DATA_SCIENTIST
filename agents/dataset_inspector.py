from state.agent_state import AgentState

from services.dataset_service import (
    DatasetService
)

from services.data_store import DataStore


class DatasetInspectorAgent:

    @staticmethod
    def inspect_dataset(
        state: AgentState
    ):

        try:

            dataframe = (
                DatasetService.load_dataset(
                    state["file_path"]
                )
            )

            DataStore.dataframe = dataframe

            dataset_info = {
                "rows": int(
                    dataframe.shape[0]
                ),

                "columns": int(
                    dataframe.shape[1]
                ),

                "column_names": (
                    dataframe.columns
                    .tolist()
                ),

                "data_types": {
                    column: str(data_type)

                    for (
                        column,
                        data_type
                    )

                    in dataframe.dtypes.items()
                },

                "missing_values": {
                    column: int(
                        missing_count
                    )

                    for (
                        column,
                        missing_count
                    )

                    in (
                        dataframe
                        .isnull()
                        .sum()
                        .items()
                    )
                },

                "duplicate_rows": int(
                    dataframe
                    .duplicated()
                    .sum()
                )
            }

            return {
                "dataset_info": dataset_info,

                "status": (
                    "Dataset inspected "
                    "successfully"
                ),

                "error": ""
            }

        except Exception as error:

            return {
                "status": (
                    "Dataset inspection "
                    "failed"
                ),

                "error": str(error)
            }