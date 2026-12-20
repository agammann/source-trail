"""Optional live Source Trail demo using a small local model."""

import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

# Community Cloud runs an entrypoint inside demo/; import the unchanged repository core.
repository = str(Path(__file__).resolve().parents[1])
if repository not in sys.path:
    sys.path.insert(0, repository)

import streamlit as st

from demo.bootstrap import DemoBusy, DemoRuntime, PAGE_BUDGET, RuntimeUnavailable


st.set_page_config(page_title="Source Trail", page_icon="🔎", layout="wide")


@st.cache_resource(show_spinner=False)
def runtime():
    return DemoRuntime()


def source_link(url):
    try:
        parsed = urlsplit(url)
        if parsed.scheme in {"http", "https"} and parsed.hostname and not parsed.username and not parsed.password:
            st.link_button("Open source", url)
        st.text(url)
    except (TypeError, ValueError):
        st.text("Source URL unavailable")


def source_version_label(source):
    if source.get("version"):
        return "Version: " + source["version"]
    hint = re.search(r"(?:^|\s)(\d+\.\d+(?:\.\d+)?)\s+documentation\b", source.get("title") or "", re.IGNORECASE)
    return f"Title reports {hint[1]} (unverified)" if hint else "Version: not identified"


st.title("Source Trail")
sample = json.loads((Path(repository) / "sourcetrail/static/sample.json").read_text(encoding="utf-8"))
citation = sample["citations"][0]
with st.container(border=True):
    st.caption("Saved answer · Summary of recorded AMD evidence · No live query required")
    st.header(sample["question"])
    st.markdown(sample["summary"])
    st.markdown("> " + citation["quote"])
    st.caption(f"[Python documentation]({citation['url']}) · Block {citation['block_id']} · "
               "[Recorded result](https://github.com/agammann/source-trail/blob/main/evidence/amd/results/live-python-taskgroup.json)")
    step = sample["trace"][0]
    st.caption(f"**Navigation path** (first step) · `{step['action']}` → {step['title']} · "
               f"{step['blocks']} blocks in {step['elapsed_ms']} ms")
    st.markdown("Streamlit may show a sign-in or access page. "
                "[Read the saved answer on GitHub](https://github.com/agammann/source-trail#saved-answer) "
                "without a login.")

st.header("Live query")
st.markdown("Run a new search to retrieve fresh pages. Qwen3 0.6B selects one passage from up to four "
            "candidates and returns it verbatim. The summary above uses evidence from a separate "
            "Qwen3-4B-Instruct-2507 run on an AMD MI300X.")

left, right = st.columns([1, 1.2], gap="large")
with left:
    with st.form("query"):
        question = st.text_area("Question", max_chars=2000, height=110,
                                placeholder="What happens to other tasks when one task in a TaskGroup fails?")
        urls_text = st.text_area("Starting URLs", max_chars=6000, height=100,
                                 placeholder="https://docs.python.org/3/library/asyncio-task.html")
        version = st.text_input("Target version", max_chars=40, placeholder="Optional")
        st.caption(f"One public URL per line, up to {PAGE_BUDGET} starting pages. "
                   f"Verified retrieval with a {PAGE_BUDGET}-page budget. Static HTML and plain text only.")
        submitted = st.form_submit_button("Run live query", type="primary", width="stretch")
    st.caption("The first model startup may take several minutes. Later queries reuse the local runtime. "
               "The selected passage can be incomplete or irrelevant; inspect its source. "
               "This mode does not synthesize across sources or establish version comparisons.")
    with st.expander("Example inputs"):
        st.text("Question: What happens to other tasks when one task in a TaskGroup fails?")
        st.code("https://docs.python.org/3/library/asyncio-task.html", language=None)
    st.link_button("Source and AMD validation evidence", "https://github.com/agammann/source-trail")

if submitted:
    st.session_state.pop("result", None)
    urls = [url.strip() for url in urls_text.splitlines() if url.strip()]
    try:
        with st.spinner("Retrieving evidence and preparing the local model if needed…"):
            st.session_state["result"] = runtime().run_query(question.strip(), urls, version.strip() or None)
    except DemoBusy as error:
        st.warning(str(error))
    except ValueError as error:
        st.error(str(error))
    except (OSError, RuntimeUnavailable):
        st.error("The local model runtime is unavailable. Try again after startup finishes or the app restarts.")
    except Exception:
        st.error("The query could not be completed. No answer is being supplied.")

with right:
    st.subheader("Live evidence")
    result = st.session_state.get("result")
    if result is None:
        st.text("Run a query to inspect the answer, exact quotes, source versions, and navigation path.")
    else:
        status = result.get("status", "failed")
        st.text("Status: " + status)
        if status == "answered":
            st.caption("Model-selected source passage, copied verbatim")
        explanations = {"abstained": "The available evidence did not establish an answer.",
                        "conflict": "The retrieved sources conflict. Inspect their quotes.",
                        "failed": "The query could not be completed."}
        scope_limit = result.get("demo_selection", {}).get("scope_limit")
        metrics = result.get("metrics", {})
        if status == "failed" and metrics.get("successful_pages") == 0:
            st.error("Source retrieval failed. Open Navigation path and check the public URLs and network.")
        elif status == "failed" and metrics.get("successful_pages"):
            if metrics.get("model_calls") == 0:
                st.error("Pages were read, but the model could not start. Retry after startup finishes.")
            else:
                st.error("Pages were read, but the model did not return a usable passage. Check the error below.")
        else:
            st.text(result.get("answer") or scope_limit or explanations.get(status, "No answer returned."))
        if result.get("error"):
            st.text(result["error"])
        st.caption("Recorded values from this fresh query")
        st.json({key: metrics.get(key) for key in ("pages", "successful_pages", "model_calls", "input_tokens", "output_tokens", "duration_ms")})
        st.subheader("Supporting quotes")
        for citation in result.get("citations", []):
            source_link(citation.get("url"))
            st.text(citation.get("quote", ""))
            st.caption(f"Block {citation.get('block_id', '')} · Version {citation.get('source_version') or 'not identified'}")
        if not result.get("citations"):
            st.text("No supporting quotes returned.")
        with st.expander("Source versions"):
            for source in result.get("sources", []):
                st.text(source.get("title", ""))
                source_link(source.get("url"))
                st.text(source_version_label(source))
        with st.expander("Navigation path"):
            st.json(result.get("trace", []))
        st.download_button("Download JSON", json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                           file_name="source-trail-result.json", mime="application/json")
