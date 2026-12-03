import re

from app.core.vector_store import VectorStore
from app.services.llm_client import generate_answer


MAX_DISTANCE = 0.65

FALLBACK = (
    "I don't have that information in the Pulse Aura "
    "business knowledge provided."
)


def extract_product_name(text):
    match = re.search(
        r"(?:Product name|Product)\s*:\s*(.*?)"
        r"(?=\s+(?:Category|Price|Demonstration\s+price)\s*:|\s+This is|\s+The price of|$)",
        text,
        re.IGNORECASE
    )

    if not match:
        return None

    return " ".join(match.group(1).split()).strip()


def asks_about_undocumented_policy(question, results):
    policy_patterns = {
        "delivery": r"\b(delivery|shipping|deliver)\b",
        "payment": r"\b(payment|pay|cash on delivery|cod|transfer|card)\b",
        "exchange": r"\b(exchange|return|refund)\b",
        "order": r"\b(order|purchase)\b",
        "contact": r"\b(website|contact|phone|instagram|social media|official channels)\b",
    }

    profile_text = " ".join(
        result["text"]
        for result in results
        if "pulse_aura_profile" in str(
            result.get("metadata", {}).get("source", "")
        ).casefold()
    )

    if "does not contain confirmed information about" not in profile_text.casefold():
        return False

    for category, pattern in policy_patterns.items():
        if re.search(pattern, question, re.IGNORECASE):
            if category in profile_text.casefold():
                return True

    return False


class RAGEngine:

    def __init__(self):
        self.vector_store = VectorStore()

    def ask(self, question, history=None):
        history = history or []
        recent_history = history[-6:]

        previous_questions = [
            message["content"]
            for message in recent_history
            if message.get("role") == "user"
        ]

        retrieval_query = " ".join(
            previous_questions + [question]
        )

        results = self.vector_store.search(
            retrieval_query,
            top_k=4
        )

        relevant_results = [
            result for result in results
            if result["distance"] <= MAX_DISTANCE
        ]

        if not relevant_results:
            return {
                "answer": FALLBACK,
                "sources": [],
                "retrieved_chunks": 0
            }

        # Deterministic guard: do not ask the LLM to answer
        # policy questions that the business profile marks undocumented.
        if asks_about_undocumented_policy(question, relevant_results):
            return {
                "answer": FALLBACK,
                "sources": [],
                "retrieved_chunks": 0
            }

        product_candidates = {}

        for result in relevant_results:
            product_name = extract_product_name(result["text"])

            if product_name:
                product_candidates.setdefault(product_name, []).append(result)

        question_words = set(
            re.findall(r"[a-z0-9]+", question.casefold())
        )

        # First try the complete product name.
        exact_matches = [
            name for name in product_candidates
            if name.casefold() in question.casefold()
        ]

        if exact_matches:
            matched_names = exact_matches
        else:
            # Then try a distinctive final word, such as Fresh or Midnight.
            alias_matches = [
                name for name in product_candidates
                if name.casefold().split()[-1] in question_words
            ]

            # Only filter when the alias identifies one product.
            matched_names = alias_matches if len(alias_matches) == 1 else []

        if matched_names:
            relevant_results = [
                result for result in relevant_results
                if extract_product_name(result["text"]) in matched_names
            ]

        context_parts = []
        sources = []

        for result in relevant_results:
            metadata = result["metadata"]

            source = metadata["source"]
            page = metadata.get("page")

            source_label = source

            if page is not None:
                source_label += f", page {page}"

            context_parts.append(
                f"SOURCE: {source_label}\n"
                f"CONTENT: {result['text']}"
            )

            if source_label not in sources:
                sources.append(source_label)

        context = "\n\n".join(context_parts)

        answer = generate_answer(
            question=question,
            context=context,
            history=recent_history
        )

        # Enforce the demonstration-price disclaimer.
        has_demo_evidence = any(
            re.search(
                r"fictional demonstration data|demonstration data",
                result["text"],
                re.IGNORECASE
            )
            for result in relevant_results
        )

        answer_mentions_price = bool(
            re.search(r"(?:NGN|â‚¦)\s?[\d,]+", answer, re.IGNORECASE)
        )

        has_disclaimer = bool(
            re.search(
                r"demonstration|unconfirmed|not a confirmed",
                answer,
                re.IGNORECASE
            )
        )

        if has_demo_evidence and answer_mentions_price and not has_disclaimer:
            answer = (
                answer.rstrip()
                + " Please note: this is fictional demonstration data, "
                "not a confirmed live product listing."
            )

        return {
            "answer": answer,
            "sources": sources,
            "retrieved_chunks": len(relevant_results)
        }
