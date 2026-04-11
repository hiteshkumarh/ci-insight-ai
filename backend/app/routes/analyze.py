from fastapi import APIRouter, HTTPException
from app.models.request_model import AnalysisRequest
from app.models.response_model import AnalysisResult
from app.services.analyzer_service import analyzer_service

router = APIRouter()

@router.post("/analyze", response_model=AnalysisResult, tags=["Analysis"])
async def analyze_log(request: AnalysisRequest):
    if not request.raw_log or not request.raw_log.strip():
        raise HTTPException(status_code=400, detail="Log content cannot be empty")
        
    try:
        result = analyzer_service.analyze_log(request.raw_log)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
