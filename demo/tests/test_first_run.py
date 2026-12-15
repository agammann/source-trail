import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
SAMPLE = json.loads((ROOT / "sourcetrail/static/sample.json").read_text(encoding="utf-8"))


class FirstRunTests(unittest.TestCase):
    def test_readme_opens_with_the_saved_evidence(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        opening, setup = readme.split("## Try it yourself", 1)
        citation = SAMPLE["citations"][0]
        for value in ("## Saved answer", SAMPLE["question"], SAMPLE["answer"], citation["quote"],
                      citation["block_id"], citation["url"], "evidence/amd/results/live-python-taskgroup.json"):
            self.assertIn(value, opening)
        step = SAMPLE["trace"][0]
        self.assertIn(f"`{step['action']}` → {step['title']} · {step['blocks']} blocks in {step['elapsed_ms']} ms",
                      opening.split("**Navigation path**", 1)[1])
        self.assertIn("(#saved-answer)", setup)

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Requires demo/requirements.txt")
    def test_saved_answer_is_independent_of_live_queries(self):
        from streamlit.testing.v1 import AppTest

        with patch("demo.bootstrap.DemoRuntime.run_query") as query:
            app = AppTest.from_file(str(ROOT / "demo/app.py")).run()
            self.assertFalse(app.exception)
            query.assert_not_called()
            self.assertEqual(app.header[0].value, SAMPLE["question"])
            self.assertEqual(app.markdown[0].value, SAMPLE["answer"])
            self.assertEqual(app.markdown[1].value, "> " + SAMPLE["citations"][0]["quote"])
            self.assertIn("https://github.com/agammann/source-trail#saved-answer", app.markdown[2].value)
            for pages, calls, message in ((0, 0, "Source retrieval failed"),
                                          (1, 0, "model could not start"),
                                          (1, 1, "usable passage")):
                with self.subTest(pages=pages, calls=calls):
                    query.return_value = {"status": "failed", "error": "Test failure",
                                          "metrics": {"successful_pages": pages, "model_calls": calls}}
                    app.button[0].click().run()
                    self.assertFalse(app.exception)
                    self.assertIn(message, app.error[0].value)
                    self.assertIn("Test failure", [item.value for item in app.text])
                    self.assertNotIn(SAMPLE["answer"], [item.value for item in app.text])
