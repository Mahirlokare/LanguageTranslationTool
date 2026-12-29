"""Lightweight FAQ retrieval using TF-IDF and cosine similarity."""
import json
import re
from pathlib import Path
from typing import Any
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class FAQEngine:
    def __init__(self, faqs: list[dict[str, str]], threshold: float = 0.12):
        if not faqs:
            raise ValueError("FAQ collection must not be empty")
        self.faqs = faqs
        self.threshold = threshold
        self.vectorizer = TfidfVectorizer(
            lowercase=True, stop_words="english", ngram_range=(1, 2),
            strip_accents="unicode", sublinear_tf=True
        )
        self.matrix = self.vectorizer.fit_transform([
            self._document(item) for item in faqs
        ])

    @staticmethod
    def _clean(text: str) -> str:
        text = re.sub(r"[^\w\s]", " ", text.lower())
        return re.sub(r"\s+", " ", text).strip()

    @classmethod
    def _document(cls, item: dict[str, str]) -> str:
        return cls._clean(" ".join([
            item.get("question", ""), item.get("category", ""),
            " ".join(item.get("keywords", []))
        ]))

    @classmethod
    def from_json(cls, path: str | Path, threshold: float = 0.12) -> "FAQEngine":
        with open(path, encoding="utf-8") as handle:
            faqs = json.load(handle)
        return cls(faqs, threshold)

    def answer(self, query: str) -> dict[str, Any] | None:
        if not isinstance(query, str) or not query.strip():
            return None
        cleaned = self._clean(query)
        if not cleaned:
            return None
        query_vector = self.vectorizer.transform([cleaned])
        scores = cosine_similarity(query_vector, self.matrix).ravel()
        best_index = int(scores.argmax())
        score = float(scores[best_index])
        if score < self.threshold:
            return None
        item = self.faqs[best_index]
        return {
            "question": item["question"],
            "answer": item["answer"],
            "category": item["category"],
            "score": score,
        }
