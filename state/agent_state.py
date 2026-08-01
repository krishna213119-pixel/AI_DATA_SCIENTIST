from typing import Any, TypedDict


class AgentState(TypedDict):

    file_path: str
    user_goal: str

    
    dataset_info: dict

    cleaning_report: dict

    eda_results: dict

    next_step: str
    router_reason: str

    needs_user_input: bool
    question: str
    user_response: str

    target_column: str
    target_detection_reason: str
    target_found: bool
    input_type: str

    ml_results: dict
    question_answer: str

    question_plan: dict

    question_result: dict

    model_attempt: int
    max_attempts: int

    evaluation_results: dict
    needs_improvement: bool

    visualization_results: dict

    insights: list[str]

    final_report: str
    cleaned_data_path: str

    model_path: str

    report_path: str


    status: str
    error: str

