"""Validated MyMemory API client with bounded retries and readable failures."""
import os
import time
from html import unescape
import requests

API_URL = "https://api.mymemory.translated.net/get"
MAX_CHARS = 5000
TIMEOUT_SECONDS = 20
MAX_ATTEMPTS = 2

class TranslationError(Exception):
    """Raised when a translation request cannot be completed safely."""

def translate_text(text: str, source: str, target: str) -> str:
    """Translate text with MyMemory; source may be autodetect."""
    if not isinstance(text, str) or not text.strip():
        raise TranslationError("Please enter text to translate.")
    if len(text) > MAX_CHARS:
        raise TranslationError(f"Text is too long. The limit is {MAX_CHARS:,} characters.")
    if not isinstance(source, str) or not source.strip() or not isinstance(target, str) or not target.strip():
        raise TranslationError("Please select both source and target languages.")
    if source == target:
        raise TranslationError("Source and target languages must be different.")
    params = {"q":text.strip(), "langpair":f"{source}|{target}"}
    email = os.getenv("MYMEMORY_EMAIL", "").strip()
    if email: params["de"] = email
    payload = None
    for attempt in range(MAX_ATTEMPTS):
        try:
            response = requests.get(API_URL, params=params, timeout=TIMEOUT_SECONDS)
            response.raise_for_status()
            payload = response.json()
            break
        except requests.Timeout as exc:
            if attempt + 1 == MAX_ATTEMPTS:
                raise TranslationError("The translation service timed out. Please try again in a moment.") from exc
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else None
            if status in (429,500,502,503,504) and attempt + 1 < MAX_ATTEMPTS:
                time.sleep(0.6)
                continue
            if status == 429:
                raise TranslationError("The translation service is receiving too many requests. Wait a little and try again.") from exc
            raise TranslationError("The translation provider could not process this request. Please try again later.") from exc
        except requests.RequestException as exc:
            raise TranslationError("Could not reach the translation service. Check your connection and try again.") from exc
        except ValueError as exc:
            raise TranslationError("The translation service returned an unreadable response. Please try again.") from exc
        if attempt + 1 < MAX_ATTEMPTS: time.sleep(0.6)
    if not isinstance(payload, dict):
        raise TranslationError("The translation service returned an unexpected response. Please try again.")
    if payload.get("responseStatus") != 200:
        details = payload.get("responseDetails")
        if isinstance(details, str) and details.strip():
            raise TranslationError(f"Translation failed: {details.strip()}")
        raise TranslationError("The translation provider could not complete this language pair. Try another pair.")
    data = payload.get("responseData")
    translated = data.get("translatedText") if isinstance(data, dict) else None
    if not isinstance(translated, str) or not translated.strip():
        raise TranslationError("The provider returned an empty translation. Try again or choose another language pair.")
    return unescape(translated).strip()
