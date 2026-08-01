from langgraph.types import interrupt

from state.agent_state import AgentState
from services.data_store import DataStore

class TargetDetector:

    @staticmethod
    def detect_target(
        state: AgentState
    ):

        try:

            dataframe = DataStore.dataframe

            target_column = (
                state.get(
                    "target_column",
                    ""
                )
                .strip()
            )

            if target_column:

                if (
                    target_column
                    in dataframe.columns
                ):

                    return {
                        "target_column": (
                            target_column
                        ),

                        "target_found": True,

                        "target_detection_reason": (
                            "The target column was "
                            "provided by the user."
                        ),

                        "status": (
                            "Target column found"
                        ),

                        "error": ""
                    }

                raise ValueError(
                    f"Column '{target_column}' "
                    "does not exist."
                )

            common_targets = [
                "target",
                "label",
                "class",
                "outcome",
                "salary",
                "price",
                "sales",
                "survived"
            ]

            for column in dataframe.columns:

                if (
                    column.lower()
                    in common_targets
                ):

                    return {
                        "target_column": (
                            column
                        ),

                        "target_found": True,

                        "target_detection_reason": (
                            "A common target column "
                            "was detected automatically."
                        ),

                        "status": (
                            "Target column detected"
                        ),

                        "error": ""
                    }

            user_answer = interrupt(
                {
                    "type": (
                        "target_column"
                    ),

                    "question": (
                        "Which column would you "
                        "like to predict?"
                    ),

                    "columns": (
                        dataframe.columns
                        .tolist()
                    )
                }
            )

            target_column = (
                str(user_answer)
                .strip()
            )

            if (
                target_column
                not in dataframe.columns
            ):

                raise ValueError(
                    f"Column '{target_column}' "
                    "does not exist."
                )

            return {
                "target_column": (
                    target_column
                ),

                "target_found": True,

                "target_detection_reason": (
                    "The target column was "
                    "selected by the user."
                ),

                "status": (
                    "Target column confirmed"
                ),

                "error": ""
            }

        except Exception as error:

            return {
                "target_found": False,

                "status": (
                    "Target detection failed"
                ),

                "error": str(error)
            }