from pydantic import BaseModel
from typing import Optional

class AnalysisResult(BaseModel):
    error_type: str
    root_cause: str
    fix_suggestion: Optional[str] = None
    confidence_score: float
    matched_line: Optional[str] = None
    source: str  # e.g., "rule-based", "llm-based"
