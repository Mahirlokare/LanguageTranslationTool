import unittest
from unittest.mock import Mock, patch

import requests

from translator.service import MAX_CHARS, TranslationError, translate_text


def successful_response(translated="नमस्ते"):
    response = Mock()
    response.raise_for_status.return_value = None
    response.json.return_value = {
        "responseStatus": 200,
        "responseData": {"translatedText": translated},
    }
    return response


class TranslationServiceTests(unittest.TestCase):
    def test_rejects_empty_text(self):
        with self.assertRaisesRegex(TranslationError, "enter text"):
            translate_text("  ", "en", "hi")

    def test_rejects_same_language(self):
        with self.assertRaisesRegex(TranslationError, "different"):
            translate_text("Hello", "en", "en")

    def test_rejects_text_over_limit(self):
        with self.assertRaisesRegex(TranslationError, "5,000"):
            translate_text("x" * (MAX_CHARS + 1), "en", "hi")

    def test_rejects_missing_language_codes(self):
        with self.assertRaises(TranslationError):
            translate_text("Hello", "", "hi")

    @patch("translator.service.requests.get")
    def test_returns_translation_and_sends_language_pair(self, mocked_get):
        mocked_get.return_value = successful_response()
        result = translate_text("Hello", "en", "hi")
        self.assertEqual(result, "नमस्ते")
        self.assertEqual(mocked_get.call_args.kwargs["params"]["langpair"], "en|hi")
        self.assertEqual(mocked_get.call_args.kwargs["timeout"], 20)

    @patch("translator.service.requests.get")
    def test_decodes_html_entities(self, mocked_get):
        mocked_get.return_value = successful_response("Tom &amp; Jerry")
        self.assertEqual(translate_text("Hello", "en", "hi"), "Tom & Jerry")

    @patch("translator.service.requests.get", side_effect=requests.Timeout)
    @patch("translator.service.time.sleep")
    def test_timeout_message_after_bounded_retry(self, mocked_sleep, mocked_get):
        with self.assertRaisesRegex(TranslationError, "timed out"):
            translate_text("Hello", "en", "hi")
        self.assertEqual(mocked_get.call_count, 2)
        mocked_sleep.assert_called_once_with(0.6)

    @patch("translator.service.requests.get")
    @patch("translator.service.time.sleep")
    def test_retries_transient_server_error(self, mocked_sleep, mocked_get):
        failed = Mock()
        error = requests.HTTPError("service unavailable")
        error.response = Mock(status_code=503)
        failed.raise_for_status.side_effect = error
        mocked_get.side_effect = [failed, successful_response("Bonjour")]
        self.assertEqual(translate_text("Hello", "en", "fr"), "Bonjour")
        self.assertEqual(mocked_get.call_count, 2)
        mocked_sleep.assert_called_once_with(0.6)

    @patch("translator.service.requests.get", side_effect=requests.ConnectionError)
    def test_network_error_is_readable(self, mocked_get):
        with self.assertRaisesRegex(TranslationError, "Check your connection"):
            translate_text("Hello", "en", "hi")

    @patch("translator.service.requests.get")
    def test_provider_error_is_reported(self, mocked_get):
        response = Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {
            "responseStatus": 403,
            "responseDetails": "Quota exceeded",
        }
        mocked_get.return_value = response
        with self.assertRaisesRegex(TranslationError, "Quota exceeded"):
            translate_text("Hello", "en", "hi")

    @patch("translator.service.requests.get")
    def test_malformed_json_is_reported(self, mocked_get):
        response = Mock()
        response.raise_for_status.return_value = None
        response.json.side_effect = ValueError("not JSON")
        mocked_get.return_value = response
        with self.assertRaisesRegex(TranslationError, "unreadable response"):
            translate_text("Hello", "en", "hi")

    @patch("translator.service.requests.get")
    def test_empty_provider_translation_is_rejected(self, mocked_get):
        mocked_get.return_value = successful_response(" ")
        with self.assertRaisesRegex(TranslationError, "empty translation"):
            translate_text("Hello", "en", "hi")


if __name__ == "__main__":
    unittest.main()
