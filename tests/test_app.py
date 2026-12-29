import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class StreamlitAppTests(unittest.TestCase):
    def setUp(self):
        app_path = Path(__file__).parents[1] / "app.py"
        self.app = AppTest.from_file(str(app_path)).run(timeout=20)

    def test_app_renders_without_runtime_errors(self):
        self.assertFalse(self.app.exception)
        self.assertTrue(any("Keep the meaning" in item.value for item in self.app.markdown))
        self.assertTrue(any(button.label == "Translate text" for button in self.app.button))

    def test_clear_workspace_resets_input_without_widget_state_error(self):
        self.app.text_area[0].set_value("Hello, world.").run()
        self.assertEqual(self.app.text_area[0].value, "Hello, world.")
        self.app.button[1].click().run()
        self.assertFalse(self.app.exception)
        self.assertEqual(self.app.text_area[0].value, "")


if __name__ == "__main__":
    unittest.main()
