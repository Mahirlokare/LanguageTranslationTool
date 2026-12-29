# Askwise — FAQ Chatbot | CodeAlpha Task 2

Askwise is a Streamlit FAQ chatbot that retrieves the most relevant answer from a curated knowledge base. It demonstrates NLP preprocessing, TF-IDF vectorisation and cosine-similarity ranking.

## Features
- 30 curated FAQs across AI, machine learning, Python, data science and software engineering.
- Text normalization and TF-IDF features with unigram/bigram support.
- Cosine-similarity ranking and configurable confidence threshold.
- Helpful fallback when no FAQ reaches the threshold.
- Topic browser, suggested prompts, conversation history and clear-chat action.
- Local retrieval: questions are not sent to an external AI provider.

## Architecture
```text
User question
    ↓
Text normalization
    ↓
TF-IDF vectorization
    ↓
Cosine similarity against FAQ questions + keywords
    ↓
Best matching FAQ ── score below threshold ──> Fallback
    ↓
Answer + match metadata
```

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```bash
pytest -q
```

## Deploy
Deploy the `CodeAlpha-Task2-FAQ-Chatbot` directory as the app root on Streamlit Community Cloud, with `app.py` as the entry point and `requirements.txt` in the same directory.

## Notes and limitations
This is a retrieval-based FAQ chatbot, not a generative LLM. TF-IDF is lexical rather than deep semantic understanding; wording that shares few terms with the FAQ may receive a low score. Expand the FAQ set and tune the threshold using representative evaluation queries before production use.

## Internship task mapping
- Collect FAQs: `data/faqs.json`
- Preprocess text: normalization in `chatbot/engine.py` and TF-IDF vectorizer
- Similarity matching: cosine similarity ranking
- Display best answer: Streamlit chat interface
- Optional simple chat UI: included

Built as CodeAlpha Artificial Intelligence Internship — Task 2.
