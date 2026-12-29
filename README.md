# Lingua — Language Translation Tool

A multilingual text-translation workspace built with Python and Streamlit for **CodeAlpha Artificial Intelligence Internship — Task 1**.

Lingua lets a user enter text, choose a source and target language, request a translation from the MyMemory Translation API, review the result, and download it as a UTF-8 text file.

## Features

- 32 language options, including English, Hindi, Marathi, Bengali, Arabic, French, German, Japanese, Spanish, Tamil and Telugu.
- Optional source-language auto-detection.
- Separate source and target language selectors.
- Input validation for empty text, identical languages and the 5,000-character limit.
- Translation output with a downloadable `.txt` file.
- Readable handling of provider errors, rate limits, network failures, timeouts and malformed responses.
- Bounded retry behaviour and request timeouts.
- Responsive, keyboard-friendly Streamlit interface with reduced-motion support.
- Unit tests for the translation service and a Streamlit app smoke test.

## Technology

- Python 3.11+
- Streamlit
- Requests
- MyMemory Translation API
- unittest and Streamlit AppTest

## Run locally

### Windows PowerShell

```powershell
git clone https://github.com/Mahirlokare/LanguageTranslationTool.git
cd LanguageTranslationTool
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

### macOS / Linux

```bash
git clone https://github.com/Mahirlokare/LanguageTranslationTool.git
cd LanguageTranslationTool
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`. Stop the server with `Ctrl+C`.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

The test suite mocks the external translation provider. It verifies application behaviour and error handling without depending on the provider's uptime or consuming its quota. The Streamlit smoke test checks that the application renders without runtime exceptions.

## Translation provider and reliability

The app sends translation requests to the MyMemory HTTPS endpoint:

`https://api.mymemory.translated.net/get`

An internet connection is required for actual translations. The provider may impose rate limits, return incomplete language coverage, or be temporarily unavailable. Lingua uses a finite request timeout and a bounded retry for transient failures, then displays a readable error instead of hanging indefinitely.

Do not submit passwords, private records or confidential text. Machine translation can miss tone, context and specialist terminology. Review important, legal, medical or formal translations with a fluent speaker.

Optional: copy `.env.example` to `.env` and set `MYMEMORY_EMAIL` if you want to provide a contact email to MyMemory. Never commit secrets or personal data.

## Project structure

```text
LanguageTranslationTool/
├── .github/workflows/tests.yml
├── tests/
│   ├── test_app.py
│   └── test_service.py
├── translator/
│   ├── __init__.py
│   ├── languages.py
│   └── service.py
├── .env.example
├── .gitignore
├── Dockerfile
├── README.md
├── app.py
└── requirements.txt
```

## Optional local Docker run

```bash
docker build -t lingua-translation .
docker run --rm -p 8501:8501 lingua-translation
```

Docker is an optional local packaging method; this repository does not require a public deployment for the code to run locally.

## Demo recording outline

1. Open the app and show the source and target language selectors.
2. Enter a short English sentence and translate it into Hindi.
3. Show the translated output and download the text file.
4. Change the target language and demonstrate another translation.
5. Show empty-input validation and the clear-workspace action.
6. Briefly explain the translation service, timeout/retry handling and test suite.

## CodeAlpha submission checklist

- [x] Task 1 source code and project documentation are in this repository.
- [x] Automated unit and UI smoke tests are included.
- [x] GitHub Actions runs the test suite on pushes and pull requests.
- [ ] Perform a live translation check when the MyMemory service is reachable.
- [ ] Record a short demo and include the repository link in the official batch submission form.
- [ ] Follow the exact submission instructions and deadline shared by CodeAlpha for your batch.

**Deployment is not part of this local project handoff.** If your batch specifically requests a hosted demo, follow that separate instruction.

## Acknowledgement

Built as a project for the CodeAlpha Artificial Intelligence Internship — Task 1: Language Translation Tool.
