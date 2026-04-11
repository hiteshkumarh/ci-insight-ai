from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import health, analyze, upload
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME, 
    description="LLM-Powered CI/CD Failure Analysis API"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(health.router)
app.include_router(analyze.router)
app.include_router(upload.router)

@app.get("/", tags=["Root"])
async def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME} API. Visit /docs for the API reference."}
