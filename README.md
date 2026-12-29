# Lingua — Language Translation Workspace

A focused multilingual text-translation web app built with Python and Streamlit for **CodeAlpha AI Internship — Task 1**.

## Features
- Translation across 32 language options through the MyMemory Translation API.
- Source-language selection, including automatic detection, and a separate target selector.
- Empty-input, identical-language, and 5,000-character validation.
- Readable translation output and UTF-8 text download.
- Human-readable handling of provider errors, rate limits, network failures, timeouts, and malformed responses.
- Unit tests and a GitHub Actions test workflow.

## Run locally
```bash
git clone https://github.com/Mahirlokare/LanguageTranslationTool.git
cd LanguageTranslationTool
python -m venv .venv
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL printed by Streamlit, usually http://localhost:8501.

## Test
```bash
python -m unittest discover -s tests -v
```
Unit tests mock the external API. Passing tests validate application behaviour, not third-party uptime.

## Optional configuration
Copy .env.example to .env and set MYMEMORY_EMAIL if you want to provide a contact email to MyMemory. Never commit credentials or personal data.

## Deploy
On Streamlit Community Cloud, create an app from Mahirlokare/LanguageTranslationTool, select main, and set app.py as the entry point. No secret is required for the default setup.

Docker:
```bash
docker build -t lingua-translation .
docker run --rm -p 8501:8501 lingua-translation
```

## Reliability and privacy
The app calls the third-party HTTPS endpoint https://api.mymemory.translated.net/get. Provider uptime, rate limits, language coverage, and translation quality are outside this project's control. The client uses a finite timeout and bounded retry. Do not submit confidential, sensitive, legal, or medical information. Review important translations with a fluent speaker. For high-volume production use, replace MyMemory with a contracted provider and monitored quotas.

## Structure
- app.py — Streamlit user interface
- translator/languages.py — supported language codes
- translator/service.py — API client and validation
- tests/test_service.py — unit tests
- .github/workflows/tests.yml — CI test workflow

## CodeAlpha checklist
- [ ] Verify live translations with multiple language pairs.
- [ ] Run the unit tests.
- [ ] Deploy and verify the public URL.
- [ ] Record a demo, post on LinkedIn tagging @CodeAlpha, and include this repository link.
- [ ] Submit through the CodeAlpha WhatsApp group form.
