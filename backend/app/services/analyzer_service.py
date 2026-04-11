from app.services.log_processor import log_processor
from app.services.rule_engine import rule_engine
from app.services.llm_service import llm_service
from app.models.response_model import AnalysisResult

class AnalyzerService:
    def analyze_log(self, raw_log: str) -> AnalysisResult:
        # 1. Clean the raw log
        cleaned_log = log_processor.clean_log(raw_log)
        
        # 2. Extract lines containing keywords like ERROR or Exception
        important_lines = log_processor.extract_important_lines(cleaned_log)
        
        # If no explicit "error" lines found, process a chunk of the raw lines just in case
        if not important_lines:
            important_lines = cleaned_log.splitlines()[:50]
            
        # 3. Process via Rule-Based Engine first (high confidence)
        rule_result = rule_engine.analyze(important_lines)
        if rule_result:
            return AnalysisResult(
                error_type=rule_result["error_type"],
                root_cause=rule_result["root_cause"],
                fix_suggestion=rule_result["fix_suggestion"],
                confidence_score=rule_result["confidence_score"],
                matched_line=rule_result["matched_line"],
                source="rule-based"
            )
            
        # 4. Fallback to LLM Service for robust context understanding
        return llm_service.analyze(important_lines)
        
analyzer_service = AnalyzerService()
