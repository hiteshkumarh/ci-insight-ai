import re
from typing import Dict, Any, Optional

class RuleEngine:
    def __init__(self):
        # We define a structured set of regex patterns to catch known CI/CD errors
        self.rules = [
            {
                "type": "ModuleNotFoundError",
                "pattern": re.compile(r"ModuleNotFoundError:\s*No module named\s*\'?([a-zA-Z0-9_\-]+)\'?"),
                "root_cause_template": "The module '{0}' is missing or not installed in the environment.",
                "fix_suggestion": "Ensure you run `pip install {0}` or that it is included in your requirements.txt.",
                "confidence": 0.95
            },
            {
                "type": "SyntaxError",
                "pattern": re.compile(r"SyntaxError:(.*)"),
                "root_cause_template": "A syntax error was encountered: {0}",
                "fix_suggestion": "Check the code file for missing quotes, parentheses, or incorrect indentation.",
                "confidence": 0.98
            },
            {
                "type": "DependencyInstallationFailure",
                "pattern": re.compile(r"(?:npm ERR!|error:)\s*(.*(?:could not resolve|missing|not found).*)", re.IGNORECASE),
                "root_cause_template": "A dependency could not be installed: {0}",
                "fix_suggestion": "Verify the dependency exists in the registry and that your network allows package downloads.",
                "confidence": 0.90
            },
            {
                "type": "ConnectionError",
                "pattern": re.compile(r"(?:ConnectionError|Timeout(?:Error)?|ConnectionRefusedError):\s*(.*)", re.IGNORECASE),
                "root_cause_template": "Network connection failure: {0}",
                "fix_suggestion": "Verify network connectivity, proxy settings, and whether the targeted external service is online.",
                "confidence": 0.90
            }
        ]

    def analyze(self, important_lines: list[str]) -> Optional[Dict[str, Any]]:
        """Scans important lines for well-known build error patterns."""
        for line in important_lines:
            for rule in self.rules:
                match = rule["pattern"].search(line)
                if match:
                    groups = match.groups()
                    cause_arg = groups[0] if groups else line
                    cause_arg = str(cause_arg).strip()
                    
                    return {
                        "error_type": rule["type"],
                        "root_cause": rule["root_cause_template"].format(cause_arg),
                        "fix_suggestion": rule["fix_suggestion"].format(cause_arg),
                        "confidence_score": rule["confidence"],
                        "matched_line": line.strip()
                    }
        # Return None if no rule matches
        return None

rule_engine = RuleEngine()
