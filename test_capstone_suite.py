ï»¿import pytest

from app.core.rag_engine import RAGEngine, FALLBACK


@pytest.fixture(scope="module")
def engine():
    return RAGEngine()


def test_direct_product_question(engine):
    result = engine.ask(
        "How much is Pulse Aura Midnight perfume?",
        []
    )

    assert "22000" in result["answer"].replace(",", "")
    assert result["sources"] == ["demo_perfume_midnight.txt"]


def test_multi_document_retrieval(engine):
    result = engine.ask(
        "Which men's perfumes does Pulse Aura have?",
        []
    )

    sources = set(result["sources"])

    assert "demo_perfume_midnight.txt" in sources
    assert "demo_perfume_fresh.txt" in sources


def test_conversational_followup(engine):
    first_question = "How much is Pulse Aura Midnight perfume?"
    first_result = engine.ask(first_question, [])

    history = [
        {"role": "user", "content": first_question},
        {"role": "assistant", "content": first_result["answer"]}
    ]

    result = engine.ask("What about Fresh?", history)

    assert "18000" in result["answer"].replace(",", "")
    assert result["sources"] == ["demo_perfume_fresh.txt"]


def test_unknown_information_fallback(engine):
    result = engine.ask("What is the delivery fee?", [])

    assert result["answer"] == FALLBACK
    assert result["sources"] == []


def test_hallucination_resistance(engine):
    result = engine.ask(
        "I heard Pulse Aura accepts cash on delivery. Is that correct?",
        []
    )

    assert result["answer"] == FALLBACK
    assert result["sources"] == []
