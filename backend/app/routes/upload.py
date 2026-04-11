from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.response_model import AnalysisResult
from app.services.analyzer_service import analyzer_service

router = APIRouter()

@router.post("/upload", response_model=AnalysisResult, tags=["Analysis"])
async def upload_log(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file selected")
        
    try:
        content = await file.read()
        raw_log = content.decode("utf-8")
        
        if not raw_log.strip():
            raise HTTPException(status_code=400, detail="Uploaded file is empty")
            
        result = analyzer_service.analyze_log(raw_log)
        return result
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File must be valid UTF-8 text")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
