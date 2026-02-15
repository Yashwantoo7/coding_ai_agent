from core.json_utils import call_llm_json

def generate_plan(task: str):
    prompt = f"""
You are a senior software architect.

Break the task into ordered development steps.

CRITICAL RULES:
- Return ONLY valid JSON.
- Do NOT use nested objects.
- "steps" must be a LIST of STRINGS.
- Each step must be a simple sentence.
- Do NOT include commands like pip install.
- Do NOT include explanations.

Task:
{task}

Return EXACTLY this format:

{{
  "steps": [
    "Step description 1",
    "Step description 2",
    "Step description 3"
  ]
}}
"""

    result = call_llm_json(prompt)

    if "steps" not in result or not isinstance(result["steps"], list):
        raise Exception("Planner returned invalid structure.")

    return result["steps"]
