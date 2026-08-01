from state.agent_state import AgentState


class ModelEvaluator:

    @staticmethod
    def evaluate_model(state: AgentState):

        try:
            ml_results = state[
                "ml_results"
            ]

            task_type = ml_results[
                "task_type"
            ]

            best_score = ml_results[
                "best_score"
            ]

            if task_type == "classification":

                minimum_score = 0.75

            else:

                minimum_score = 0.60

            needs_improvement = (
                best_score < minimum_score
            )

            if needs_improvement:

                decision = (
                    "The model score is below "
                    "the required threshold."
                )

            else:

                decision = (
                    "The model performance "
                    "is acceptable."
                )

            evaluation_results = {
                "best_model": (
                    ml_results[
                        "best_model"
                    ]
                ),

                "best_score": (
                    best_score
                ),

                "minimum_score": (
                    minimum_score
                ),

                "decision": decision
            }

            return {
                "evaluation_results": (
                    evaluation_results
                ),

                "needs_improvement": (
                    needs_improvement
                ),

                "status": (
                    "Model evaluation "
                    "completed successfully"
                ),

                "error": ""
            }

        except Exception as error:

            return {
                "evaluation_results": {},

                "needs_improvement": False,

                "status": (
                    "Model evaluation failed"
                ),

                "error": str(error)
            }