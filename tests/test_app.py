import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class StreamlitAppTests(unittest.TestCase):
    def test_app_renders_without_runtime_errors(self):
        app_path = Path(__file__).parents[1] / "app.py"
        app = AppTest.from_file(str(app_path)).run(timeout=20)
        self.assertFalse(app.exception)
        self.assertTrue(any("Keep the meaning" in item.value for item in app.markdown))
        self.assertTrue(any(button.label == "Translate text" for button in app.button))


if __name__ == "__main__":
    unittest.main()
