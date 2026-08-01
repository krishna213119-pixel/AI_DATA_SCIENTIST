from pydantic import BaseModel


class AnalysisRequest(BaseModel):

    file_path: str

    user_goal: str

    target_column: str = ""