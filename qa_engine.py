# qa_engine.py

import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "phi3:mini"   # FAST + STABLE


def ask_question(context, question):
    context = context[:800]

    prompt = f"""
Answer briefly.

Context:
{context}

Question:
{question}

Answer in 1–2 lines.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": True,   # ✅ STREAMING ENABLED
            "options": {
                "num_predict": 80,
                "temperature": 0.2
            }
        },
        stream=True,
        timeout=None      # ✅ NO TIMEOUT
    )

    answer = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            if "response" in data:
                answer += data["response"]
            if data.get("done"):
                break

    return answer.strip()
