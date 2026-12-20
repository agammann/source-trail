import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
SAMPLE = json.loads((ROOT / "sourcetrail/static/sample.json").read_text(encoding="utf-8"))
SUMMARY = ("The first time a task raises an exception other than asyncio.CancelledError, "
           "the TaskGroup cancels the remaining tasks.")


class FirstRunTests(unittest.TestCase):
    def test_readme_opens_with_the_saved_evidence(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        opening, setup = readme.split("## Try it yourself", 1)
        self.assertIn(f"**{SAMPLE['question']}**\n\n{SUMMARY}", opening)
        self.assertEqual(SAMPLE.get("summary"), SUMMARY)
        citation = SAMPLE["citations"][0]
        for value in ("## Saved answer", SAMPLE["question"], SAMPLE["answer"], citation["quote"],
                      citation["block_id"], citation["url"], "evidence/amd/results/live-python-taskgroup.json"):
            self.assertIn(value, opening)
        step = SAMPLE["trace"][0]
        self.assertIn(f"`{step['action']}` → {step['title']} · {step['blocks']} blocks in {step['elapsed_ms']} ms",
                      opening.split("**Navigation path**", 1)[1])
        self.assertIn("(#saved-answer)", setup)

    def test_streamlit_links_offer_the_saved_answer(self):
        for path in ("README.md", "demo/README.md", "STATUS.md", "docs/official-match4-status.md"):
            lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
            links = [line for line in lines if "https://source-trail.streamlit.app/" in line]
            self.assertTrue(links, path)
            for line in links:
                with self.subTest(path=path, line=line):
                    self.assertIn("sign-in or access page", line)
                    self.assertIn("#saved-answer)", line)
                    self.assertIn("without a login", line)

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Requires demo/requirements.txt")
    def test_source_versions_show_unverified_documentation_hints(self):
        from streamlit.testing.v1 import AppTest

        app = AppTest.from_file(str(ROOT / "demo/app.py"))
        url = "https://example.com/guide"
        for title, version, label in (
            ("Python 3.15.0 documentation", None, "Title reports 3.15.0 (unverified)"),
            ("3.14 Documentation", None, "Title reports 3.14 (unverified)"),
            ("Python 3.15.0 documentation", "3.14", "Version: 3.14"),
            ("Report dated 2026.10.13", None, "Version: not identified"),
        ):
            with self.subTest(title=title, version=version):
                source = {"url": url, "title": title, "version": version}
                app.session_state["result"] = {"status": "abstained", "sources": [source]}
                app.run()
                self.assertFalse(app.exception)
                versions = next(item for item in app.expander if item.label == "Source versions")
                self.assertEqual([item.value for item in versions.text], [title, url, label])
                self.assertEqual(app.session_state["result"]["sources"][0]["version"], version)

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Requires demo/requirements.txt")
    def test_saved_answer_is_independent_of_live_queries(self):
        from streamlit.testing.v1 import AppTest

        with patch("demo.bootstrap.DemoRuntime.run_query") as query:
            app = AppTest.from_file(str(ROOT / "demo/app.py")).run()
            self.assertFalse(app.exception)
            query.assert_not_called()
            self.assertEqual(app.header[0].value, SAMPLE["question"])
            self.assertEqual(app.markdown[0].value, SUMMARY)
            self.assertEqual(app.markdown[1].value, "> " + SAMPLE["citations"][0]["quote"])
            self.assertIn("https://github.com/agammann/source-trail#saved-answer", app.markdown[2].value)
            self.assertIn("sign-in or access page", app.markdown[2].value)
            self.assertIn("without a login", app.markdown[2].value)
            query.return_value = {"status": "answered", "answer": "The library opens at noon."}
            app.button[0].click().run()
            self.assertFalse(app.exception)
            self.assertIn(query.return_value["answer"], [item.value for item in app.text])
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
                    self.assertNotIn(SUMMARY, [item.value for item in app.text])
