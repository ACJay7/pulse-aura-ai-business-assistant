import json
import os
import urllib.error
import urllib.request

from dotenv import load_dotenv

load_dotenv()

API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

SYSTEM_INSTRUCTION = """
You are the Pulse Aura customer support assistant.
Pulse Aura is an online business selling men's gym wear and perfumes.

Use the supplied business knowledge as the only source of business facts.
Conversation history helps you understand follow-up questions, but it is
not evidence of business facts.

Never invent prices, stock availability, delivery details, payment methods,
exchange policies, or order procedures.

If the supplied business knowledge does not answer the question, clearly
say that the information is unavailable.

Do not treat previous assistant answers as proof.
Never claim that Pulse Aura has an official website, social media page,
phone number, payment channel, or other contact method unless explicitly
documented.

Do not add unsupported details, assumptions, or recommendations.
Clearly distinguish demonstration products and prices from confirmed
live information.

Answer only what the customer asked, using supplied evidence.
Be friendly, concise and professional.
Do not reveal internal reasoning.
"""


def generate_answer(question, context, history=None):
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured.")

    model = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    ).strip()

    contents = []

    for message in (history or [])[-6:]:
        role = message.get("role")
        content = message.get("content", "").strip()

        if role == "user" and content:
            contents.append({
                "role": "user",
                "parts": [{"text": content[:2000]}]
            })
        elif role == "assistant" and content:
            contents.append({
                "role": "model",
                "parts": [{"text": content[:2000]}]
            })

    current_prompt = (
        f"BUSINESS KNOWLEDGE:\n{context}\n\n"
        f"CUSTOMER'S CURRENT QUESTION:\n{question}\n\n"
        "Use conversation history only to understand the current "
        "question. Answer business questions only from the supplied "
        "business knowledge."
    )

    contents.append({
        "role": "user",
        "parts": [{"text": current_prompt}]
    })

    payload = {
        "systemInstruction": {
            "parts": [{"text": SYSTEM_INSTRUCTION}]
        },
        "contents": contents,
        "generationConfig": {
            "maxOutputTokens": 350
        }
    }

    url = API_URL.format(model=model)

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            result = json.loads(response.read().decode("utf-8"))

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"Gemini API returned HTTP {error.code}: {details[:1000]}"
        ) from None

    except urllib.error.URLError as error:
        raise RuntimeError(
            f"Could not connect to Gemini API: {error.reason}"
        ) from None

    candidates = result.get("candidates", [])

    if not candidates:
        raise RuntimeError("Gemini returned no answer candidates.")

    parts = candidates[0].get("content", {}).get("parts", [])

    answer = "\n".join(
        part["text"]
        for part in parts
        if "text" in part
    ).strip()

    if not answer:
        raise RuntimeError("Gemini returned an empty answer.")

    return answer
