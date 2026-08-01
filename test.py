from graph.workflow import workflow


user_goal = (
    "Build a machine learning model "
    "to predict employee salary"
)

target_column = input(
    "Enter the target column "
    "(for example, Salary): "
).strip()


initial_state = {
    "file_path": "data/sample.csv",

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

    "target_column": target_column,
    "target_detection_reason": "",
    "target_found": bool(target_column),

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


result = workflow.invoke(
    initial_state
)


if result["error"]:

    print("\nPIPELINE ERROR\n")

    print(
        result["error"]
    )

else:

    print(
        "\nPIPELINE COMPLETED "
        "SUCCESSFULLY"
    )


print("\nFINAL PIPELINE SUMMARY\n")

print(
    "Status:",
    result["status"]
)


if result["target_column"]:

    print(
        "Target column:",
        result["target_column"]
    )


if result["ml_results"]:

    print(
        "Task type:",
        result["ml_results"].get(
            "task_type",
            "Not available"
        )
    )

    print(
        "Best model:",
        result["ml_results"].get(
            "best_model",
            "Not available"
        )
    )

    print(
        "Best score:",
        result["ml_results"].get(
            "best_score",
            "Not available"
        )
    )


if result["cleaned_data_path"]:

    print(
        "Cleaned dataset:",
        result["cleaned_data_path"]
    )


if result["model_path"]:

    print(
        "Saved model:",
        result["model_path"]
    )


if result["report_path"]:

    print(
        "Saved report:",
        result["report_path"]
    )


if result["final_report"]:

    print("\nFINAL REPORT\n")

    print(
        result["final_report"]
    )