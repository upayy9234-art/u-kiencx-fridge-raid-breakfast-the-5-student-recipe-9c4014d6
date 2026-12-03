import os
import tempfile
import unittest
from pathlib import Path

import main


class RecipeEntryTest(unittest.TestCase):
    def run_entry(self, directory):
        previous = os.environ.get("MAKEFUN_OUTPUT_DIR")
        os.environ["MAKEFUN_OUTPUT_DIR"] = directory
        try:
            main.main()
        finally:
            if previous is None:
                del os.environ["MAKEFUN_OUTPUT_DIR"]
            else:
                os.environ["MAKEFUN_OUTPUT_DIR"] = previous
        return Path(directory) / "entry.txt"

    def test_writes_valid_recipe(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.run_entry(directory)
            text = path.read_text(encoding="utf-8")

            self.assertTrue(1 <= len(text) <= 1000)
            self.assertTrue(text.strip())
            self.assertIn("Crispy Oat-Egg Skillet", text)
            self.assertIn("40g rolled oats", text)
            self.assertIn("100g Greek yogurt", text)
            self.assertIn("Protein: about 42g per serving", text)
            for step in ("1.", "2.", "3.", "4.", "5."):
                self.assertIn(f"\n{step} ", text)

    def test_output_is_deterministic(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            first_text = self.run_entry(first).read_bytes()
            second_text = self.run_entry(second).read_bytes()
            self.assertEqual(first_text, second_text)


if __name__ == "__main__":
    unittest.main()
