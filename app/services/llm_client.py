import os

from dotenv import load_dotenv

load_dotenv()


def generate_answer(question, context, history=None):
    provider = os.getenv("LLM_PROVIDER", "gemini").strip().lower()

    if provider == "gemini":
        from app.services.gemini_client import generate_answer as generate
    elif provider == "qwen":
        from app.services.qwen_client import generate_answer as generate
    else:
        raise ValueError(
            f"Unsupported LLM_PROVIDER: {provider}. "
            "Choose 'gemini' or 'qwen'."
        )

    return generate(
        question=question,
        context=context,
        history=history
    )
