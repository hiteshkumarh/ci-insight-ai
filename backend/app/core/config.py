import os
from dotenv import load_dotenv

# Load explicitly from root backend logic
load_dotenv()

class Settings:
    PROJECT_NAME: str = "CI Insight AI"
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL: str = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

settings = Settings()
