import json

from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from services.data_store import (
    DataStore
)

from services.llm_service import (
    LLMService
)

from state.agent_state import AgentState


class QuestionAgent:

    @staticmethod
    def answer_question(
        state: AgentState
    ):

        try:

            dataframe = (
                DataStore.dataframe
            )

            user_question = (
                state["user_goal"]
            )

            columns = (
                dataframe.columns
                .tolist()
            )

            data_types = {
                column: str(dtype)
                for column, dtype
                in dataframe.dtypes.items()
            }

            numeric_columns = (
                dataframe
                .select_dtypes(
                    include="number"
                )
                .columns
                .tolist()
            )

            llm = LLMService.get_llm()

            planner_messages = [

                SystemMessage(
                    content=f"""
You are a safe dataset analysis
planner.

Create a JSON plan for answering
the user's dataset question.

Available columns:

{columns}

Column data types:

{data_types}

Numeric columns:

{numeric_columns}

Use only these operations:

shape
columns
dtypes
missing_values
duplicate_count
summary
mean
median
min
max
sum
value_counts
groupby_mean
correlation

Return only valid JSON.

Do not use Markdown.
Do not use code fences.
Do not explain.

JSON format:

{{
    "operation": "operation_name",
    "column": "",
    "group_column": "",
    "value_column": ""
}}

Rules:

For shape, columns, dtypes,
missing_values, duplicate_count,
or summary:

Leave all column fields empty.

For mean, median, min, max, or sum:

Use "column".

For value_counts:

Use "column".

For groupby_mean:

Use:

"group_column"
"value_column"

For correlation:

Use:

"column"
"value_column"
"""
                ),

                HumanMessage(
                    content=user_question
                )
            ]

            planner_response = (
                llm.invoke(
                    planner_messages
                )
            )

            plan_text = (
                str(
                    planner_response.content
                )
                .strip()
            )

            plan_text = (
                plan_text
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

            plan = json.loads(
                plan_text
            )

            operation = (
                plan.get(
                    "operation",
                    ""
                )
            )

            column = (
                plan.get(
                    "column",
                    ""
                )
            )

            group_column = (
                plan.get(
                    "group_column",
                    ""
                )
            )

            value_column = (
                plan.get(
                    "value_column",
                    ""
                )
            )

            result = (
                QuestionAgent
                .execute_plan(
                    dataframe,
                    operation,
                    column,
                    group_column,
                    value_column
                )
            )

            explanation_messages = [

                SystemMessage(
                    content="""
You are an AI Data Scientist.

Answer the user's question using
only the calculated dataset result.

Do not invent values.

Keep the answer clear and concise.

If the result is unavailable,
say that the requested analysis
could not be completed.
"""
                ),

                HumanMessage(
                    content=f"""
User question:

{user_question}

Calculated dataset result:

{json.dumps(
    result,
    default=str,
    indent=2
)}
"""
                )
            ]

            explanation_response = (
                llm.invoke(
                    explanation_messages
                )
            )

            answer = (
                str(
                    explanation_response
                    .content
                )
                .strip()
            )

            return {
                "question_answer": answer,

                "question_plan": plan,

                "question_result": result,

                "insights": [
                    answer
                ],

                "final_report": answer,

                "status": (
                    "Question answered "
                    "successfully"
                ),

                "error": ""
            }

        except Exception as error:

            return {
                "question_answer": "",

                "question_plan": {},

                "question_result": {},

                "insights": [],

                "final_report": "",

                "status": (
                    "Question answering "
                    "failed"
                ),

                "error": str(error)
            }

    @staticmethod
    def execute_plan(
        dataframe,
        operation,
        column,
        group_column,
        value_column
    ):

        if operation == "shape":

            return {
                "rows": int(
                    dataframe.shape[0]
                ),

                "columns": int(
                    dataframe.shape[1]
                )
            }

        if operation == "columns":

            return {
                "columns": (
                    dataframe.columns
                    .tolist()
                )
            }

        if operation == "dtypes":

            return {
                "data_types": {
                    column_name: str(
                        dtype
                    )
                    for (
                        column_name,
                        dtype
                    )
                    in dataframe.dtypes.items()
                }
            }

        if operation == "missing_values":

            return {
                "missing_values": {
                    column_name: int(
                        count
                    )
                    for (
                        column_name,
                        count
                    )
                    in (
                        dataframe
                        .isnull()
                        .sum()
                        .items()
                    )
                },

                "total_missing": int(
                    dataframe
                    .isnull()
                    .sum()
                    .sum()
                )
            }

        if operation == "duplicate_count":

            return {
                "duplicate_rows": int(
                    dataframe
                    .duplicated()
                    .sum()
                )
            }

        if operation == "summary":

            return (
                dataframe
                .describe(
                    include="all"
                )
                .fillna(
                    "Not available"
                )
                .to_dict()
            )

        if operation in [
            "mean",
            "median",
            "min",
            "max",
            "sum"
        ]:

            QuestionAgent.validate_column(
                dataframe,
                column
            )

            if operation == "mean":

                value = (
                    dataframe[column]
                    .mean()
                )

            elif operation == "median":

                value = (
                    dataframe[column]
                    .median()
                )

            elif operation == "min":

                value = (
                    dataframe[column]
                    .min()
                )

            elif operation == "max":

                value = (
                    dataframe[column]
                    .max()
                )

            else:

                value = (
                    dataframe[column]
                    .sum()
                )

            return {
                "operation": operation,

                "column": column,

                "value": float(
                    value
                )
            }

        if operation == "value_counts":

            QuestionAgent.validate_column(
                dataframe,
                column
            )

            values = (
                dataframe[column]
                .value_counts()
                .to_dict()
            )

            return {
                "column": column,

                "value_counts": {
                    str(key): int(value)
                    for key, value
                    in values.items()
                }
            }

        if operation == "groupby_mean":

            QuestionAgent.validate_column(
                dataframe,
                group_column
            )

            QuestionAgent.validate_column(
                dataframe,
                value_column
            )

            grouped_result = (
                dataframe
                .groupby(
                    group_column
                )[value_column]
                .mean()
                .sort_values(
                    ascending=False
                )
            )

            return {
                "group_column":
                group_column,

                "value_column":
                value_column,

                "grouped_means": {
                    str(key): float(value)
                    for key, value
                    in (
                        grouped_result
                        .items()
                    )
                }
            }

        if operation == "correlation":

            QuestionAgent.validate_column(
                dataframe,
                column
            )

            QuestionAgent.validate_column(
                dataframe,
                value_column
            )

            correlation = (
                dataframe[
                    column
                ]
                .corr(
                    dataframe[
                        value_column
                    ]
                )
            )

            return {
                "column_1": column,

                "column_2":
                value_column,

                "correlation":
                float(
                    correlation
                )
            }

        raise ValueError(
            "Unsupported analysis "
            f"operation: {operation}"
        )

    @staticmethod
    def validate_column(
        dataframe,
        column
    ):

        if column not in (
            dataframe.columns
        ):

            raise ValueError(
                f"Column '{column}' "
                "does not exist."
            )