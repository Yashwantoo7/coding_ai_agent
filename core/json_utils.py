import json
import re
from core.llm import call_llm

def extract_json(text):
    """
    Extract JSON object from messy model output.
    """
    # Remove markdown formatting if exists
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    # Find first { ... }
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group(0)

    return None


def call_llm_json(prompt, max_retries=3):
    """
    Calls LLM and ensures valid JSON output.
    Retries if invalid.
    """

    strict_prompt = f"""
You MUST respond with valid JSON only.
Do NOT add explanations.
Do NOT add markdown.
Return ONLY JSON.

{prompt}
"""

    for attempt in range(max_retries):
        response = call_llm(strict_prompt)

        json_text = extract_json(response)

        if json_text:
            try:
                return json.loads(json_text)
            except json.JSONDecodeError:
                pass

        # Ask model to fix itself
        strict_prompt = f"""
Your previous output was invalid JSON.
Fix it and return ONLY valid JSON.

Previous output:
{response}
"""

    raise Exception("Failed to get valid JSON from LLM after retries.")
