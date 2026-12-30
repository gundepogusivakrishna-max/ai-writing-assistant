import os
import unittest
from unittest.mock import patch

from assistant import FORMATS, TEMPLATES, generate, make_prompt


class PromptTests(unittest.TestCase):
    def test_all_templates_and_formats(self):
        for task in TEMPLATES:
            for fmt in FORMATS:
                with self.subTest(task=task, fmt=fmt):
                    prompt = make_prompt(task, "Sample source", "Students", "Friendly", "", fmt)
                    self.assertIn("Sample source", prompt)
                    self.assertIn("Students", prompt)
                    self.assertIn(TEMPLATES[task]["instruction"], prompt)

    def test_missing_keys(self):
        with patch.dict(os.environ, {}, clear=True):
            for provider in ("OpenAI", "Gemini"):
                with self.subTest(provider=provider), self.assertRaisesRegex(ValueError, "API_KEY"):
                    generate(provider, "model", 0.5, "prompt")

    def test_unknown_provider(self):
        with self.assertRaisesRegex(ValueError, "Unknown provider"):
            generate("Unknown", "model", 0.5, "prompt")


if __name__ == "__main__":
    unittest.main()
