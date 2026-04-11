import json
import requests
from typing import List
from app.core.config import settings
from app.models.response_model import AnalysisResult

import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self):
        self.api_key = settings.GROQ_API_KEY
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = settings.GROQ_MODEL
        
    def analyze(self, important_lines: List[str]) -> AnalysisResult:
        """Analyzes log lines using the Groq API."""
        if not self.api_key:
            logger.error("Groq API key not configured.")
            return self._build_fallback("API key not configured.")
            
        # Chunking: Only send the top 30 relevant lines to avoid massive prompt sizes
        context = "\n".join(important_lines[:30])
        
        prompt = f"""
You are an expert CI/CD failure analysis assistant. Analyze the following CI/CD log extract and determine why the build failed.

Log Extract:
{context}

Respond ONLY with a valid JSON object matching this schema. Do not return explanations outside JSON.
{{
  "error_type": "Brief error name",
  "root_cause": "Technical explanation of the failure",
  "fix_suggestion": "Actionable steps to fix it",
  "confidence_score": 0.75
}}
"""

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system", 
                    "content": "You are a strict JSON API response generator for CI contexts. Never generate markdown or text outside of the JSON block."
                },
                {
                    "role": "user", 
                    "content": prompt
                }
            ],
            "temperature": 0.1,
            "max_tokens": 512,
            "response_format": {"type": "json_object"}
        }
        
        try:
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=12)
            response.raise_for_status()
            data = response.json()
            
            content = data["choices"][0]["message"]["content"]
            parsed_json = json.loads(content)
            
            # Clamp the confidence score between 0.6 and 0.85 per requirements
            conf_score = float(parsed_json.get("confidence_score", 0.75))
            conf_score = max(0.6, min(0.85, conf_score))
            
            return AnalysisResult(
                error_type=str(parsed_json.get("error_type", "Unknown Error")),
                root_cause=str(parsed_json.get("root_cause", "Analysis could not yield a definitive cause.")),
                fix_suggestion=str(parsed_json.get("fix_suggestion", "Please review full logs and check environment settings.")),
                confidence_score=conf_score,
                matched_line=None,
                source="llm-based"
            )
        except json.JSONDecodeError as jde:
            logger.error(f"JSON Decode Error from LLM: {str(jde)}")
            return self._build_fallback("Malformed response from LLM.")
        except requests.exceptions.HTTPError as he:
            logger.error(f"HTTP Error from Groq API: {str(he)}")
            return self._build_fallback("External API error occurred.")
        except Exception as e:
            logger.error(f"Unexpected error in LLM service: {str(e)}")
            return self._build_fallback("An unexpected error occurred during analysis.")
            
    def _build_fallback(self, reason: str) -> AnalysisResult:
        """Failsafe mechanism maintaining reliability if LLM integration breaks."""
        # Note: 'reason' is logged internally but not exposed directly to UI for cleaner UX
        return AnalysisResult(
            error_type="Unknown Error",
            root_cause="The analysis engine missed the pattern and automated diagnostics were temporarily unavailable.",
            fix_suggestion="Review the full logs for explicit stack traces, check dependency versions, and verify CI environment variables.",
            confidence_score=0.55,
            matched_line=None,
            source="llm-fallback-failed"
        )

llm_service = LLMService()
