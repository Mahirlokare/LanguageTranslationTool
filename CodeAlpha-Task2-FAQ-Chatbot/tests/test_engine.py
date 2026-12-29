import json
from pathlib import Path
import pytest
from chatbot.engine import FAQEngine

@pytest.fixture
def engine():
    data=json.loads((Path(__file__).parents[1]/"data"/"faqs.json").read_text(encoding="utf-8"))
    return FAQEngine(data)

def test_matches_semantically_related_question(engine):
    result=engine.answer("Can you explain how a neural network learns?")
    assert result is not None
    assert result["question"] == "How does a neural network learn?"
    assert "backpropagation" in result["answer"]

def test_matches_python_dictionary(engine):
    result=engine.answer("How do key value mappings work in Python?")
    assert result is not None
    assert result["category"] == "Python"

def test_empty_query_returns_no_match(engine):
    assert engine.answer("") is None
    assert engine.answer("   ") is None

def test_unrelated_query_uses_fallback(engine):
    assert engine.answer("What is the capital of France?") is None

def test_empty_faq_collection_is_rejected():
    with pytest.raises(ValueError):
        FAQEngine([])
