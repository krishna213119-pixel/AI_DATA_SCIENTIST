from state.agent_state import AgentState


class ModelImprovementAgent:

    @staticmethod
    def improve_model(state: AgentState):

        model_attempt = state[
            "model_attempt"
        ]

        max_attempts = state[
            "max_attempts"
        ]

        if model_attempt >= max_attempts:

            return {
                "needs_improvement": False,

                "status": (
                    "Maximum model attempts "
                    "reached"
                ),

                "error": ""
            }

        return {
            "model_attempt": (
                model_attempt + 1
            ),

            "needs_improvement": True,

            "status": (
                "Preparing model "
                "improvement"
            ),

            "error": ""
        }