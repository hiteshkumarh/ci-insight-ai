import requests
from typing import Dict, Any, Tuple

API_URL = "http://127.0.0.1:8000"

def analyze_log(raw_log: str) -> Tuple[bool, Dict[str, Any]]:
    """Sends log text to the FastAPI backend and returns (success, dict_result)"""
    try:
        response = requests.post(f"{API_URL}/analyze", json={"raw_log": raw_log}, timeout=30)
        
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, {"error": f"API Error {response.status_code}: {response.text}"}
    except requests.exceptions.ConnectionError:
        return False, {"error": "Could not connect to the backend server. Make sure FastAPI is running on port 8000."}
    except requests.exceptions.Timeout:
        return False, {"error": "The analysis request timed out. Either the chunk is too large or the LLM is slow."}
    except Exception as e:
        return False, {"error": f"An unexpected error occurred: {str(e)}"}
