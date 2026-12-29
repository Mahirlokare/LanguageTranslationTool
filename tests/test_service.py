import unittest
from unittest.mock import Mock, patch
import requests
from translator.service import TranslationError, translate_text

class TranslationServiceTests(unittest.TestCase):
    def test_rejects_empty_text(self):
        with self.assertRaises(TranslationError): translate_text("  ", "en", "hi")
    def test_rejects_same_language(self):
        with self.assertRaises(TranslationError): translate_text("Hello", "en", "en")
    @patch("translator.service.requests.get")
    def test_returns_translation(self, mocked_get):
        response=Mock()
        response.raise_for_status.return_value=None
        response.json.return_value={"responseStatus":200,"responseData":{"translatedText":"नमस्ते"}}
        mocked_get.return_value=response
        self.assertEqual(translate_text("Hello","en","hi"),"नमस्ते")
    @patch("translator.service.requests.get", side_effect=requests.Timeout)
    def test_timeout_message(self, mocked_get):
        with self.assertRaisesRegex(TranslationError,"timed out"): translate_text("Hello","en","hi")
    @patch("translator.service.requests.get")
    def test_provider_error(self, mocked_get):
        response=Mock()
        response.raise_for_status.return_value=None
        response.json.return_value={"responseStatus":403,"responseDetails":"Quota exceeded"}
        mocked_get.return_value=response
        with self.assertRaisesRegex(TranslationError,"Quota exceeded"): translate_text("Hello","en","hi")

if __name__ == "__main__": unittest.main()
