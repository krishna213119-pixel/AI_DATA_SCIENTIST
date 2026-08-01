from langgraph.graph import StateGraph, START, END

from state.agent_state import AgentState

from agents.dataset_inspector import DatasetInspectorAgent
from agents.cleaning_agent import DataCleaningAgent
from agents.eda_agent import EDAAgent
from agents.decision_router import DecisionRouter
from agents.ml_agent import MLAgent
from agents.visualization_agent import VisualizationAgent
from agents.insight_agent import InsightAgent
from agents.report_agent import ReportAgent
from agents.model_evaluator import ModelEvaluator
from agents.ask_user_agent import AskUserAgent
from agents.model_improvement_agent import ModelImprovementAgent
from agents.target_detector import TargetDetector
from agents.output_agent import OutputAgent
from langgraph.checkpoint.memory import MemorySaver
from agents.question_agent import QuestionAgent


def route_after_target_detection(
    state: AgentState
):

    if state["target_found"]:

        return "ml"

    return "ask_user"


graph = StateGraph(AgentState)
graph.add_node(
    "question",
    QuestionAgent.answer_question
)

graph.add_node(
    "dataset_inspector",
    DatasetInspectorAgent.inspect_dataset
)

graph.add_node(
    "data_cleaning",
    DataCleaningAgent.clean_data
)

graph.add_node(
    "eda",
    EDAAgent.analyze_data
)

graph.add_node(
    "decision_router",
    DecisionRouter.decide_next_step
)

graph.add_node(
    "target_detector",
    TargetDetector.detect_target
)

graph.add_node(
    "ask_user",
    AskUserAgent.ask_question
)

graph.add_node(
    "ml",
    MLAgent.train_models
)

graph.add_node(
    "model_evaluator",
    ModelEvaluator.evaluate_model
)

graph.add_node(
    "model_improvement",
    ModelImprovementAgent.improve_model
)

graph.add_node(
    "visualization",
    VisualizationAgent.create_visualizations
)

graph.add_node(
    "insight",
    InsightAgent.generate_insights
)

graph.add_node(
    "report",
    ReportAgent.generate_report
)

graph.add_node(
    "output",
    OutputAgent.save_outputs
)


graph.add_edge(
    START,
    "dataset_inspector"
)

graph.add_edge(
    "dataset_inspector",
    "data_cleaning"
)

graph.add_edge(
    "data_cleaning",
    "eda"
)

graph.add_edge(
    "eda",
    "decision_router"
)


graph.add_conditional_edges(
    "decision_router",
    lambda state: state["next_step"],
    {
        "question": "question",

        "ml": "target_detector",

        "visualization":
        "visualization",

        "analysis":
        "insight"
    }
)

graph.add_edge(
    "question",
    "output"
)
graph.add_conditional_edges(
    "target_detector",
    route_after_target_detection,
    {
        "ml": "ml",
        "ask_user": "ask_user"
    }
)


graph.add_edge(
    "ml",
    "model_evaluator"
)


graph.add_conditional_edges(
    "model_evaluator",
    lambda state: (
        "improve"
        if state["needs_improvement"]
        else "insight"
    ),
    {
        "improve": "model_improvement",
        "insight": "insight"
    }
)


graph.add_conditional_edges(
    "model_improvement",
    lambda state: (
        "ml"
        if state["needs_improvement"]
        else "insight"
    ),
    {
        "ml": "ml",
        "insight": "insight"
    }
)


graph.add_edge(
    "visualization",
    "insight"
)

graph.add_edge(
    "insight",
    "report"
)

graph.add_edge(
    "report",
    "output"
)


graph.add_edge(
    "output",
    END
)


checkpointer = MemorySaver()


workflow = graph.compile(
    checkpointer=checkpointer
)