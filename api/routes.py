import os
import shutil
import uuid

from fastapi import (
    APIRouter,
    File,
    Form,
    UploadFile
)

from graph.workflow import workflow

from schemas.response_schema import (
    AnalysisResponse
)


router = APIRouter(
    prefix="/api",
    tags=["AI Data Scientist"]
)


@router.post(
    "/analyze",
    response_model=AnalysisResponse
)
def analyze_dataset(
    file: UploadFile = File(...),
    user_goal: str = Form(...),
    target_column: str = Form("")
):

    if not file.filename.endswith(
        ".csv"
    ):

        return {
            "success": False,
            "status": "Invalid file",
            "target_column": "",
            "ml_results": {},
            "insights": [],
            "final_report": "",
            "cleaned_data_path": "",
            "model_path": "",
            "report_path": "",
            "error": "Only CSV files are allowed"
        }

    os.makedirs(
        "uploads",
        exist_ok=True
    )

    file_id = str(
        uuid.uuid4()
    )

    file_path = os.path.join(
        "uploads",
        f"{file_id}.csv"
    )

    with open(
        file_path,
        "wb"
    ) as uploaded_file:

        shutil.copyfileobj(
            file.file,
            uploaded_file
        )

    initial_state = {
        "file_path": file_path,

        "user_goal": user_goal,

        "dataset_info": {},

        "cleaning_report": {},

        "eda_results": {},

        "next_step": "",
        "router_reason": "",

        "needs_user_input": False,
        "question": "",
        "user_response": "",
        "input_type": "",
        "question_answer": "",

        "question_plan": {},

        "question_result": {},

        "target_column": target_column,

        "target_detection_reason": "",
        "target_found": bool(
            target_column
        ),

        "ml_results": {},

        "model_attempt": 1,
        "max_attempts": 3,

        "evaluation_results": {},

        "needs_improvement": False,

        "visualization_results": {},

        "insights": [],

        "final_report": "",

        "cleaned_data_path": "",
        "model_path": "",
        "report_path": "",

        "status": "",
        "error": ""
    }

    config = {
        "configurable": {
            "thread_id": str(
                uuid.uuid4()
            )
        }
    }

    result = workflow.invoke(
        initial_state,
        config=config
    )

    if result.get("error"):

        return {
            "success": False,
            "status": "Pipeline failed",
            "target_column": "",
            "ml_results": {},
            "insights": [],
            "question_answer": "",
            "final_report": "",
            "cleaned_data_path": "",
            "model_path": "",
            "report_path": "",
            "charts": [],
            "error": result["error"]
        }

    return {
        "success": True,

        "status": result.get(
            "status",
            ""
        ),

        "target_column": result.get(
            "target_column",
            ""
        ),
        "question_answer": result.get(
            "question_answer",
            ""
        ),

        "ml_results": result.get(
            "ml_results",
            {}
        ),

        "insights": result.get(
            "insights",
            []
        ),

        "final_report": result.get(
            "final_report",
            ""
        ),

        "cleaned_data_path": result.get(
            "cleaned_data_path",
            ""
        ),

        "model_path": result.get(
            "model_path",
            ""
        ),

        "report_path": result.get(
            "report_path",
            ""
        ),
        "visualization_results": result.get(
            "visualization_results",
            {}
        ),
        "charts": result.get(
            "charts",
            []
        ),

        "error": ""
    }