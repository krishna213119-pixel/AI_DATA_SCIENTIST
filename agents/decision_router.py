from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from services.llm_service import (
    LLMService
)

from state.agent_state import AgentState


class DecisionRouter:

    @staticmethod
    def decide_next_step(
        state: AgentState
    ):

        try:

            user_goal = (
                state["user_goal"]
                .strip()
            )

            llm = LLMService.get_llm()

            messages = [

                SystemMessage(
                    content="""
You are the decision router for an
AI Data Scientist application.

Classify the user's request into
exactly one category:

question
ml
visualization
analysis

CATEGORY RULES:

question:
The user asks a specific question
about the uploaded dataset.

Examples:
- How many rows are there?
- What are the column names?
- Which city has the highest salary?
- What is the average age?
- Is age related to salary?
- Which department has the most employees?

ml:
The user wants a machine learning
model, prediction, classification,
regression, or forecasting.

visualization:
The user wants charts, graphs,
plots, or visualizations.

analysis:
The user requests complete EDA,
dataset analysis, insights, or a
full report.

Return only one word.

Do not add explanations.
Do not use punctuation.
"""
                ),

                HumanMessage(
                    content=user_goal
                )
            ]

            response = llm.invoke(
                messages
            )

            next_step = (
                str(
                    response.content
                )
                .strip()
                .lower()
            )

            valid_routes = [
                "question",
                "ml",
                "visualization",
                "analysis"
            ]

            if next_step not in valid_routes:

                next_step = "question"

            return {
                "next_step": next_step,

                "router_reason": (
                    "The LLM classified "
                    "the request as "
                    f"'{next_step}'."
                ),

                "needs_user_input": False,

                "question": "",

                "input_type": "",

                "status": (
                    "LLM route selected"
                ),

                "error": ""
            }

        except Exception:

            return {
                "next_step": "question",

                "router_reason": (
                    "The LLM router failed. "
                    "The request was sent "
                    "to the question agent."
                ),

                "needs_user_input": False,

                "question": "",

                "input_type": "",

                "status": (
                    "Router fallback selected"
                ),

                "error": ""
            }