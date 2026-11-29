import json
import os
import urllib.request

from dotenv import load_dotenv

load_dotenv()

QWEN_URL = os.getenv(
    "QWEN_API_URL",
    "http://127.0.0.1:8001/generate"
)


def generate_answer(question, context, history=None):
    payload = {
        "question": question,
        "context": context,
        "history": history or []
    }

    request = urllib.request.Request(
        QWEN_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["answer"]
