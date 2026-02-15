import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

def call_llm(prompt, temperature=0.2):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "temperature": temperature,
            "stream": False
        }
    )

    if response.status_code != 200:
        raise Exception(f"LLM HTTP Error: {response.text}")

    raw_text = response.text.strip()

    full_response = ""

    # Ollama may return newline separated JSON objects
    for line in raw_text.split("\n"):
        try:
            data = json.loads(line)
            full_response += data.get("response", "")
        except json.JSONDecodeError:
            continue

    return full_response.strip()
