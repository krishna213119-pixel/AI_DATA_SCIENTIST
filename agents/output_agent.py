from state.agent_state import AgentState

from services.output_service import (
    OutputService
)
from services.data_store import DataStore

class OutputAgent:

    @staticmethod
    def save_outputs(
        state: AgentState
    ):

        try:

            cleaned_data_path = (
                OutputService
                .save_cleaned_data(
                    DataStore.dataframe
                )
            )

            model_path = ""

            if DataStore.trained_model:

                model_path = (
                    OutputService
                    .save_model(
                        DataStore.trained_model
                    )
                )

            report_path = ""

            if state["final_report"]:

                report_path = (
                    OutputService
                    .save_report(
                        state[
                            "final_report"
                        ]
                    )
                )

            return {
                "cleaned_data_path": (
                    cleaned_data_path
                ),

                "model_path": (
                    model_path
                ),

                "report_path": (
                    report_path
                ),

                "status": (
                    "Outputs saved successfully"
                ),

                "error": ""
            }

        except Exception as error:

            return {
                "cleaned_data_path": "",

                "model_path": "",

                "report_path": "",

                "status": (
                    "Output saving failed"
                ),

                "error": str(error)
            }