import os
import sys
import json
import requests
import time
from typing import Dict, Any, List

# Configuration - these can be overridden via environment variables
LLM_API_KEY = os.getenv("LLM_API_KEY", "sk-your-llm-key")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-3.5-turbo")

class Classifier:
    def classify(self, title: str, body: str) -> Dict[str, Any]:
        """
        Classify a GitHub issue using LLM.
        Returns: {type, priority, summary, suggested_labels}
        """
        prompt = self._build_prompt(title, body)
        response = self._call_llm(prompt)
        return self._parse_response(response)

    def _build_prompt(self, title: str, body: str) -> str:
        """Create the prompt for LLM classification."""
        prompt = f"""You are a GitHub issue triage expert. Analyze this issue and return a JSON object with the following keys:

type: one of "bug", "enhancement", "question", "discussion", "duplicate"
priority: one of "high", "medium", "low" (based on urgency and keywords)
summary: one-sentence summary of the issue
suggested_labels: list of recommended GitHub labels (e.g. ["bug", "priority-high"])

Issue title: {title}
Issue body: {body}

Return ONLY a JSON object with these fields. Do not include any additional text or explanation."""
        return prompt

    def _call_llm(self, prompt: str) -> str:
        """Call the LLM API and return the response."""
        headers = {
            "Authorization": f"Bearer {LLM_API_KEY}",
            "Content-Type": "application/json",
        }
        
        payload = {
            "model": LLM_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3,
            "max_tokens": 150
        }
        
        try:
            response = requests.post(LLM_BASE_URL, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except Exception as e:
            print(f"LLM API error: {e}", file=sys.stderr)
            # Return a safe fallback response
            return '{"type": "unknown", "priority": "medium", "summary": "Error classifying issue", "suggested_labels": []}'

    def _parse_response(self, response: str) -> Dict[str, Any]:
        """Parse the LLM response into a structured dict."""
        try:
            # Try to extract JSON from the response
            json_str = response.strip()
            if json_str.startswith("```json") and json_str.endswith("```"):
                json_str = json_str.split("```")[1].strip()
            elif json_str.startswith("{") and json_str.endswith("}"):
                pass
            else:
                # Try to find JSON in text
                import re
                match = re.search(r'\{.*\}', json_str, re.DOTALL)
                if match:
                    json_str = match.group(0)
            
            result = json.loads(json_str)
            # Validate required fields
            required = ["type", "priority", "summary"]
            for field in required:
                if field not in result:
                    result[field] = "unknown"
            return result
        except Exception as e:
            print(f"Parsing error: {e}", file=sys.stderr)
            return {
                "type": "unknown",
                "priority": "medium",
                "summary": "Could not parse classification",
                "suggested_labels": []
            }