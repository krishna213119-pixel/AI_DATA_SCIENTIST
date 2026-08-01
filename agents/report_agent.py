from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from state.agent_state import AgentState
from services.llm_service import LLMService


class ReportAgent:

    @staticmethod
    def generate_report(
        state: AgentState
    ):

        try:

            dataset_info = (
                state.get(
                    "dataset_info",
                    {}
                )
            )

            cleaning_report = (
                state.get(
                    "cleaning_report",
                    {}
                )
            )

            ml_results = (
                state.get(
                    "ml_results",
                    {}
                )
            )

            insights = (
                state.get(
                    "insights",
                    []
                )
            )

            report_data = {
                "user_goal": (
                    state.get(
                        "user_goal",
                        ""
                    )
                ),

                "rows": (
                    dataset_info.get(
                        "rows",
                        0
                    )
                ),

                "columns": (
                    dataset_info.get(
                        "columns",
                        0
                    )
                ),

                "column_names": (
                    dataset_info.get(
                        "column_names",
                        []
                    )
                ),

                "cleaning_report": (
                    cleaning_report
                ),

                "task_type": (
                    ml_results.get(
                        "task_type",
                        ""
                    )
                ),

                "best_model": (
                    ml_results.get(
                        "best_model",
                        ""
                    )
                ),

                "best_score": (
                    ml_results.get(
                        "best_score",
                        ""
                    )
                ),

                "insights": (
                    insights
                )
            }

            system_message = SystemMessage(
                content=(
                    "You are an AI Data Scientist. "
                    "Create a professional final "
                    "data analysis report. "
                    "Use only the provided data. "
                    "Do not invent results."
                )
            )

            human_message = HumanMessage(
                content=f"""
Create a final report using:

{report_data}

Use these sections:

1. Project Goal

2. Dataset Overview

3. Data Cleaning

4. Machine Learning Results

5. Key Insights

6. Conclusion
"""
            )

            llm = LLMService.get_llm()

            response = llm.invoke(
                [
                    system_message,
                    human_message
                ]
            )

            final_report = (
                response.content
                .strip()
            )

            if not final_report:

                raise ValueError(
                    "The LLM returned "
                    "an empty report."
                )

            return {
                "final_report": (
                    final_report
                ),

                "status": (
                    "Final report generated "
                    "successfully"
                ),

                "error": ""
            }

        except Exception as error:

            print(
                "\nREPORT ERROR:"
            )

            print(
                error
            )

            return {
                "final_report": (
                    "The final report could "
                    "not be generated."
                ),

                "status": (
                    "Final report generation "
                    "failed"
                ),

                "error": str(error)
            }