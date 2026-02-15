from core.json_utils import call_llm_json

def generate_code(step: str):
    prompt = f"""
You are a senior Python backend developer.

Generate complete production-ready code for this step:

STEP:
{step}

STRICT RULES:
- Return ONLY valid JSON.
- Do NOT include markdown.
- Do NOT include explanations.
- "files" must be a list.
- Each file must include full working content.
- Include necessary imports.
- If step is about project setup, create appropriate files.

Return EXACTLY this format:

{{
  "files": [
    {{
      "filename": "filename.py",
      "content": "full file content here"
    }}
  ]
}}
"""

    result = call_llm_json(prompt)

    if "files" not in result or not isinstance(result["files"], list):
        raise Exception("Coder returned invalid structure.")

    return result["files"]
