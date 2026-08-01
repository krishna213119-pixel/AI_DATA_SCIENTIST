import json

from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from state.agent_state import AgentState
from services.llm_service import LLMService


class InsightAgent:

    @staticmethod
    def generate_insights(state: AgentState):

        try:
            system_message = SystemMessage(
                content="""
You are an AI Data Scientist.

Generate useful insights using only the
information provided.

Do not invent values.

Do not claim a relationship unless it is
supported by the provided EDA results.

Write clear and simple insights.

Return only valid JSON.

Use exactly this format:

{
    "insights": [
        "First insight",
        "Second insight",
        "Third insight"
    ]
}

Generate between 4 and 7 insights.
"""
            )

            analysis_data = {
                "dataset_info": state[
                    "dataset_info"
                ],

                "cleaning_report": state[
                    "cleaning_report"
                ],

                "eda_results": state[
                    "eda_results"
                ],

                "ml_results": state[
                    "ml_results"
                ],

                "evaluation_results": state[
                    "evaluation_results"
                ]
            }

            human_message = HumanMessage(
                content=(
                    "Analyze these results:\n\n"
                    + json.dumps(
                        analysis_data,
                        default=str
                    )
                )
            )

            llm = LLMService.get_llm()

            response = llm.invoke(
                [
                    system_message,
                    human_message
                ]
            )

            response_text = (
                response.content
                .strip()
            )

            if response_text.startswith(
                "```"
            ):

                response_text = (
                    response_text
                    .replace(
                        "```json",
                        ""
                    )
                    .replace(
                        "```",
                        ""
                    )
                    .strip()
                )

            result = json.loads(
                response_text
            )

            insights = result.get(
                "insights",
                []
            )

            if not isinstance(
                insights,
                list
            ):

                raise ValueError(
                    "Insights must be a list"
                )

            return {
                "insights": insights,

                "status": (
                    "LLM insights generated "
                    "successfully"
                ),

                "error": ""
            }

        except Exception as error:

            return {
                "insights": [
                    "The system could not "
                    "generate AI insights."
                ],

                "status": (
                    "LLM insight generation "
                    "failed"
                ),

                "error": str(error)
            }