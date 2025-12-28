# auto_question_generator.py

import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "phi3:mini"   # FAST CPU MODEL


def generate_all_questions_from_page(page_text):
    # VERY SMALL CONTEXT
    context = page_text[:1200]

    prompt = f"""
Generate from the given content:

1. 5 important exam questions
2. 5 viva questions
3. 5 MCQs (A–D options only)

Rules:
- Short questions
- No explanations
- English only

Content:
{context}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": True,
            "options": {
                "num_predict": 150,
                "temperature": 0.3
            }
        },
        stream=True,
        timeout=None   # ✅ NO TIMEOUT
    )

    output = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            if "response" in data:
                output += data["response"]
            if data.get("done"):
                break

    return output.strip()
