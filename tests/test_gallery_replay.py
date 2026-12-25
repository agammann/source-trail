"""Keep the static gallery replay's provenance and limits visible."""
from pathlib import Path
import unittest


class GalleryReplayCopyTests(unittest.TestCase):
    def test_saved_and_guided_answers_are_distinguished(self):
        html = (Path(__file__).resolve().parents[1] / "docs" / "try-it.html").read_text(
            encoding="utf-8"
        )
        self.assertIn("Interactive replay.", html)
        self.assertIn("one saved model answer and two guided questions", html)
        self.assertIn("No live retrieval or model responses.", html)
        self.assertIn('aria-describedby="replay-context"', html)
        self.assertIn("Saved answer · AMD run", html)
        self.assertIn("Guided question · Retained evidence", html)
        self.assertIn("A child task’s asyncio.CancelledError alone does not trigger this rule.", html)
        self.assertIn("exception other than asyncio.CancelledError", html)
