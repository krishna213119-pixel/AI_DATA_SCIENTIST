from typing import Any

from pydantic import BaseModel


class AnalysisResponse(
    BaseModel
):

    success: bool

    status: str

    target_column: str

    question_answer: str = ""

    ml_results: dict[
        str,
        Any
    ]

    insights: list[str]

    final_report: str

    cleaned_data_path: str

    model_path: str

    report_path: str
    visualization_results: dict = {}
    charts: list = []

    error: str = ""