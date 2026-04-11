import re
from typing import List

class LogProcessor:
    def __init__(self):
        self.error_keywords = [
            "error", "fail", "exception", "fatal", "traceback", 
            "modulenotfounderror", "syntaxerror", "connectionrefused", "timeout"
        ]
        
    def clean_log(self, raw_log: str) -> str:
        """Removes noise like empty lines and leading timestamps."""
        lines = raw_log.splitlines()
        cleaned_lines = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            # Remove timestamp prefix (e.g., [2023-01-01 12:00:00], 2023-01-01T12:00:00Z)
            # This is a basic cleaning step.
            line = re.sub(r'^(?:\[.*?\]|\d{4}-\d{2}-\d{2}[T\s]\S+)\s*', '', line)
            cleaned_lines.append(line)
        return "\n".join(cleaned_lines)

    def extract_important_lines(self, cleaned_log: str) -> List[str]:
        """Extracts lines that potentially contain errors based on keywords."""
        lines = cleaned_log.splitlines()
        important_lines = []
        for line in lines:
            lower_line = line.lower()
            if any(keyword in lower_line for keyword in self.error_keywords):
                important_lines.append(line)
        return important_lines

log_processor = LogProcessor()
