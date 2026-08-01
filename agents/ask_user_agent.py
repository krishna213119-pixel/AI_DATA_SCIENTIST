from state.agent_state import AgentState


class AskUserAgent:

    @staticmethod
    def ask_question(state: AgentState):

        try:

            if state["question"]:

                question = state[
                    "question"
                ]

            else:

                question = (
                    "Your request is unclear. "
                    "What would you like to "
                    "do with this dataset?\n\n"
                    "1. Analyze the dataset\n"
                    "2. Create visualizations\n"
                    "3. Build a prediction model\n"
                    "4. Generate a complete report"
                )

            return {
                "needs_user_input": True,

                "question": question,

                "user_response": "",

                "status": (
                    "Waiting for user input"
                ),

                "error": ""
            }

        except Exception as error:

            return {
                "needs_user_input": False,

                "question": "",

                "status": (
                    "Failed to generate "
                    "a user question"
                ),

                "error": str(error)
            }