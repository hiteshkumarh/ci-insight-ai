from pydantic import BaseModel, Field

class AnalysisRequest(BaseModel):
    raw_log: str = Field(..., description="The raw CI/CD log text to analyze")
