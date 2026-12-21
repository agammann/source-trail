# Source Trail

**[Explore the saved source trail](https://project-demos.alx21.chatgpt.site/source-trail/)** · [Demo source](https://github.com/agammann/source-trail/blob/main/docs/try-it.html)

Explore the recorded answer without a model or sign-in.

## Saved answer

**What happens to other tasks when one task in a TaskGroup fails?**

The first time a task raises an exception other than asyncio.CancelledError, the TaskGroup cancels the remaining tasks.

> The first time any of the tasks belonging to the group fails with an exception other than asyncio.CancelledError, the remaining tasks in the group are cancelled.

**Navigation path** (first step) · `read` → Coroutines and tasks — Python 3.15.0 documentation · 464 blocks in 274 ms · cited block `P1B147`

The [recorded AMD run](evidence/amd/results/live-python-taskgroup.json) returned “The remaining tasks in the group are cancelled.” The [saved excerpt](sourcetrail/static/sample.json) keeps that wording alongside a summary of the [Python documentation](https://docs.python.org/3/library/asyncio-task.html). You can read both here without a login, Python, Streamlit or a model.

Source Trail is a local web evidence reader. It answers a question from retrieved pages and shows the supporting quotes, source versions, and navigation path. **agammann** [submitted it to the AMD AI League under Ammann Labs](https://lablab.ai/ai-hackathons/amd-lablab-ai-academy-challenge/ammann-labs/source-trail).

## Try it yourself

- **Hosted demo.** [Open Streamlit](https://source-trail.streamlit.app/) to see the saved answer and try a new question. Streamlit may show a sign-in or access page. [Read the saved answer on GitHub](#saved-answer) without a login. The app waits for you to submit a question before retrieving pages or starting the model.
- **Local inspector.** With Python 3.11 or newer, run `python3 -m sourcetrail serve --host 127.0.0.1 --port 8765` from the repository root. Open [the inspector](http://127.0.0.1:8765) and choose **View saved answer (offline)**. No model or source connection is needed.

**Run live query** in Streamlit and **Run query** in the inspector both start fresh retrieval. If no pages were read, open **Navigation path**, look for `read_failed` and check the public URLs, network and DNS. No model was called. If pages were read but model startup failed, the first load can take several minutes. Retry after startup. For the local inspector, check that Ollama is running and `ollama list` includes the configured model.

## Project background

The project explores a specific question: can a retrieval workflow handle stale pages, conflicting sources, and missing answers more reliably than a simpler workflow under the same page budget? Its synthetic fixtures provide a way to inspect those cases. They do not establish originality, broad web performance, or a competitive score.

## Challenge status

Checked on **October 13, 2026**: the organizer lists Match 4, *Intelligent Web Information Retrieval*, as live for October 13–27. Its public description calls for an agent that navigates websites and retrieves specific information from a natural-language request. The Match 4 detail link still opens the overview, and the visible starter kit is labeled Match 3. The organizer's infrastructure PDF supplies common container rules, but its task interface describes OCR rather than Match 4. See the [contract review](docs/official-match4-status.md) and [official challenge page](https://lablab.ai/ai-hackathons/amd-lablab-ai-academy-challenge). Match 4's request/output interface and evaluator remain unavailable.

The LabLab project entry was successfully submitted under **Ammann Labs**. Its public page displays October 14, 2026; the [submission receipt](evidence/lablab-submission.json) records verification at 2026-10-14 04:45:39 UTC and the local date of October 13. This published entry precedes the detailed Match 4 brief and does not establish an official evaluator score or runtime compatibility. A specific development run on an AMD Instinct MI300X through the general notebook tutorial service is verified. The default connector uses local Ollama; an operator-selected local vLLM connector supports the tested AMD runtime.

The submitted source snapshot is `babe608e31d5f672baf27550487102ba6a06f550`; AMD model validation used `7e406424b14ce49a77352111c51f5ae7980df4f0`. The existing source ZIP, evidence ZIP, manifest and wheel remain frozen at that submitted snapshot. These later receipt and documentation updates do not change those downloads.

## Interactive extractive demo

Try the free [public Streamlit demo](https://source-trail.streamlit.app/), or follow its [local run instructions](demo/README.md). Streamlit may show a sign-in or access page. [Read the saved answer on GitHub](#saved-answer) without a login.

The demo accepts a new question and public starting URLs. It uses the same retrieval and quote/version validator as the AMD application, with a separate Qwen3 0.6B prompt that selects one source passage from up to four candidates and returns it verbatim. It does not synthesize across sources or establish version comparisons. This smaller configuration has not been scored against the AMD benchmark.

Fresh local and hosted browser checks answered the Python TaskGroup question with its qualified source passage and identified the repository's MIT license. The two hosted queries completed with the pinned Ollama 0.40.3 runtime; [their results and checks](evidence/demo/cloud-checks.json) retain exact quotes, model usage, and limitations. The original full-answer prompt abstained on three initial small-model queries; those results are also retained. At that recorded checkpoint, the extractive adapter had 24 focused tests in addition to 114 core tests. Run the core verification commands below and the [demo verification commands](demo/README.md) for the current checkout's adapter totals; these historical receipts are not a current test-count claim. Free hosting can sleep or restart, and runtime/model files may need downloading again. These observed checks do not establish uptime or general retrieval quality.

The [submission media release](https://github.com/agammann/source-trail/releases/tag/submission-media-2026-10-13) contains the 1:59 MP4, six-page PDF, editable PowerPoint and 2560 × 1440 cover. The video records the actual local extractive demo, with shortened idle intervals labeled. All four uploaded asset sizes and SHA-256 digests match the [local validation record](evidence/media-release.json).

## Run locally

Use Python 3.11 or later and a running [Ollama](https://ollama.com/) instance. The Python coordinator has no third-party runtime dependencies. Run commands from the project root.

On Windows, the helper selects a working interpreter from an explicit `-PythonPath`, the `SOURCETRAIL_PYTHON` environment variable, a project `.venv`, or the standard Python launcher/commands. It rejects candidates that fail the version check, including inactive Microsoft Store aliases.

```powershell
.\run.ps1 -Check
ollama list
```

To choose an interpreter explicitly, replace this example path with your Python executable:

```powershell
.\run.ps1 -PythonPath "C:\Python312\python.exe" -Check
```

A project virtual environment is optional. Create one with a working Python interpreter using `python -m venv .venv`. In the CLI examples below, `python` means that working interpreter; on Windows, you can use `.\.venv\Scripts\python.exe` in its place if it is not on `PATH`.

The default model is `qwen3.5:4b-q4_K_M`. If it is not already installed, pull it before running a query:

```powershell
ollama pull qwen3.5:4b-q4_K_M
```

An endpoint and model can be configured for the local process:

```powershell
$env:SOURCETRAIL_OLLAMA_URL = "http://127.0.0.1:11434"
$env:SOURCETRAIL_MODEL = "qwen3.5:4b-q4_K_M"
```

Start the evidence inspector on Windows:

```powershell
.\run.ps1
```

Use `-Port 8766` to choose another local port. On Linux or macOS, start it directly:

```bash
python3 -m sourcetrail serve --host 127.0.0.1 --port 8765
```

Open [the local inspector](http://127.0.0.1:8765). Enter a question and one URL per line, optionally add a target version, and select **Run query**. Use the example buttons to fill the form with a public documentation question. After running the query, inspect quotes, source versions and the navigation path, or download its JSON. Editing the inputs clears the previous result.

Keep the service bound to loopback. The browser does not select or change the model endpoint.

## Run with local vLLM on an AMD notebook

The general [AMD notebook portal](https://notebooks.amd.com/) provides One-Click Tutorials separately from hackathon registration. The recorded run used its vLLM tutorial environment with one MI300X virtual function, ROCm-enabled PyTorch, and the pinned [Qwen3-4B-Instruct-2507 model](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507). The full runtime versions and weight revision are in [the AMD verification record](evidence/amd/verification.json).

In an environment with ROCm-enabled vLLM already installed, start the model server:

```bash
vllm serve Qwen/Qwen3-4B-Instruct-2507 \
  --revision cdbee75f17c01a7cc42f958dc650907174af0554 \
  --served-model-name Qwen3-4B-Instruct-2507 \
  --host 127.0.0.1 --port 8000 --max-model-len 8192 \
  --gpu-memory-utilization 0.2 --max-num-seqs 1 \
  --enforce-eager --generation-config vllm --dtype bfloat16
```

Run Source Trail in another terminal in the same environment:

```bash
export SOURCETRAIL_PROVIDER=vllm
export SOURCETRAIL_VLLM_URL=http://127.0.0.1:8000/v1
export SOURCETRAIL_MODEL=Qwen3-4B-Instruct-2507
python -m sourcetrail query --question "What happens to other tasks when one task in a TaskGroup fails?" --url "https://docs.python.org/3/library/asyncio-task.html" --mode verified --output results/taskgroup.json
```

The CLI also accepts `--provider vllm --model Qwen3-4B-Instruct-2507`. The endpoint must be loopback HTTP(S), with an optional `/v1` base path. Optional `SOURCETRAIL_VLLM_API_KEY` authentication stays in the operator's environment and is sent only as a header to that local runtime. The vLLM client bypasses proxies and redirects, requests structured JSON, rejects incomplete responses, and preserves unavailable token counts as null. Both connectors share the evidence prompt and final quote/version validation.

The AMD run completed 44 model requests with recorded responses, server token metrics, and overlapping GPU activity samples. Its fresh [Python TaskGroup query](evidence/amd/results/live-python-taskgroup.json) answered with an exact quote retaining the exception qualifier. These records establish that particular development run; official evaluator and container validation remain pending.

## Query from the CLI

```powershell
python -m sourcetrail query --question "What happens to other tasks when one task in a TaskGroup fails?" --url "https://docs.python.org/3/library/asyncio-task.html" --mode verified --max-pages 6 --output results\taskgroup.json
```

Optional controls include `--target-version`, `--model`, and `--allow-local`. The last option is intended for a trusted loopback fixture server. Public queries use the default URL checks. Use `python -m sourcetrail query --help` for the complete interface.

Long text blocks are split into overlapping exact passages before relevance ranking. Table rows retain their HTML heading and column context. Each proposed quote is checked before duplicate source-and-quote pairs are collapsed; results contain at most ten distinct citations.

Two modes are available:

- **Verified** uses requested-version filtering and current/stale-page signals when selecting evidence.
- **Baseline** selects evidence by relevance without those version and authority adjustments. Both modes share the traversal, model settings, prompt caps, and exact-quote validation. This is a project baseline, not a reproduction of another retrieval product or paper.

Quote presence establishes that a passage occurs in the retrieved text. It does not by itself prove that the passage entails the answer. Inspect the quotes and the surrounding source when making a decision.

## Result contract

CLI output and the inspector's JSON download use the same result structure:

| Field | Content |
| --- | --- |
| `answer` | A short factual value or answer; empty for abstention, conflict, or failure. |
| `status` | `answered`, `abstained`, `conflict`, or `failed`. |
| `citations` | Supporting passages, each with `url`, `quote`, `block_id`, and `source_version`. |
| `sources` | Retrieved pages, including `url`, `title`, and detected `version`. |
| `trace` | Navigation and evidence-processing events. |
| `metrics` | Pages, model calls, input/output tokens, and elapsed milliseconds. Unavailable token counts are null; usage_recorded identifies complete usage records. |
| `error` | Failure details when present. |

Version detection is a retrieval aid; an unidentified version is not proof that the page is current. Resource metrics report the coordinator's recorded values, not AMD GPU utilization or an official challenge score.

The local inspector uses `GET /api/health` and `POST /api/query`. A query request contains `question`, `urls`, optional `target_version`, `mode`, and `max_pages`. External page text is evidence data, not executable instructions. The inspector renders returned text as text and restricts clickable source links to HTTP(S).

## Validation and synthetic evaluation

Run the local unit suite:

```powershell
python -m unittest discover -s tests -v
```

The main benchmark contains **16 fictional cases**: eight documentation tasks and eight general website retrieval tasks. They exercise stale pages, unavailable versions, conflicting current sources, tables, conditions, missing answers, and navigation across multiple pages. They are engineering fixtures rather than the organizer's hidden tasks. Model-backed fixture runs use the configured local inference endpoint; the web pages and expected facts remain synthetic. For vLLM runs, set the provider environment above and pass its served name using `--model Qwen3-4B-Instruct-2507` to either benchmark command.

Start with a bounded run:

```powershell
python -m benchmark.run --report-dir work\benchmark-smoke --limit 2 --modes baseline verified
```

Run the complete fixture set when the local model is available for exclusive use:

```powershell
python -m benchmark.run --report-dir work\benchmark-all --modes baseline verified
```

The runner retains output JSON, process logs, `summary.json`, and a human-readable report. It supplies the app with questions and starting URLs, not expected answers. Scoring checks expected status, complete normalized answer aliases, the necessary set of source paths, quote presence, and the page budget. Answer aliases are not a semantic judge; citation block IDs are shape-checked by the benchmark. All failures are retained. See [benchmark/README.md](benchmark/README.md) for the scoring limits.

A separate set adds six synthetic stress-development cases for late code facts, numeric version boundaries, prereleases, conflicts on one page, multiple tables, and absent date/location/eligibility qualifiers. Both modes passed 6/6 in the recorded run. These cases informed fixes and are not held out. See [the stress cases](benchmark/holdout/README.md) and [results](evidence/stress/summary.json). Run them explicitly with:

```powershell
python -m benchmark.holdout.run --run-model --report-dir work\stress --modes baseline verified
```

The actual checks completed for this delivery, including failures and unavailable checks, are recorded in [STATUS.md](STATUS.md) and [DELIVERY.json](DELIVERY.json). Do not infer model or browser validation from a unit-test result.

The repository retains the historical [Ollama synthetic summary](evidence/synthetic/summary.json), [recorded unit-test log](evidence/unit-tests.txt), [AMD development evidence](evidence/amd/verification.json), and [package verification record](evidence/package-verification.json). Rerunning the commands above produces fresh evidence for your environment. The original local delivery also had a separate `source-trail-evidence` directory beside the source folder. Repository links use the committed `evidence/` snapshot.

## Continuous integration and wheel build

The [CI workflow](.github/workflows/ci.yml) runs the standard-library unit and loopback integration suite on Ubuntu and Windows with Python 3.11, 3.12 and 3.14. It builds a wheel, installs it into a separate virtual environment, and checks the installed metadata, CLI, inspector HTML, and health endpoint outside the source checkout. CI does not call a live model or run the model-backed benchmark.

Build a wheel locally:

```powershell
python -m pip install build
python -m build --wheel
```

In the Python environment where you want to use Source Trail, install the wheel and check the entry point:

```powershell
python -m pip install dist/source_trail-0.1.0-py3-none-any.whl
python -m sourcetrail --help
```

Build tooling is needed only for packaging. The installed coordinator has no third-party Python runtime dependencies. Model-backed queries use the separate local inference runtime.

## Coordinator container

`Dockerfile` packages the Python coordinator and inspector. Supply the inference runtime and model weights separately. Official Match 4 validation requires the organizer's separate runtime contract.

```powershell
docker build -t source-trail:local .
docker run --rm --network none source-trail:local --help
```

For model-backed queries inside a container, supply a writable location for output and make the model runtime reachable from that container. The vLLM connector requires a loopback endpoint in the container's network context. The CLI startup check above exercises the coordinator image. Official Match 4 container validation remains outstanding.

## Current limits

Source Trail reads HTML and plain-text pages. JavaScript-rendered pages, authenticated sessions, PDFs, and other media require separate tooling. HTML extraction approximates readable text and does not evaluate browser layout or every CSS visibility rule. The bounded page budget can miss necessary evidence. Inspect the returned quotes for source conflicts and model mistakes.

Official Match 4 evaluation still requires the detailed brief, its input/output and runtime contract, validation in the required environment, and the released evaluator. General AMD GPU development validation is complete, and the LabLab project entry is published. Official evaluator results and entry-container compatibility remain unverified.

MIT licensed. Copyright 2026 agammann.

## Recorded development results

The historical local Qwen3.5 Ollama recheck scored verified 14/16 and baseline 12/16. Its verified failures included an unexpected table-answer abstention and comparison wording rejected by strict aliases. The three recorded public queries answered with exact retrieved quotes from [Python TaskGroup documentation](evidence/live-python-taskgroup.json), the [organizer's GPU quota](evidence/live-amd-quota.json), and [FastAPI settings documentation](evidence/live-fastapi-settings.json). The FastAPI citation-deduplication repair and fresh query are recorded in [diagnostics](evidence/diagnostics/live-fastapi-diagnostic-summary.json); its import quotes require surrounding code to establish decorator usage.

The AMD Qwen3-4B-Instruct-2507 run scored **verified 11/16 and baseline 12/16** on the unchanged main fixtures. Both modes scored **6/6** on the stress-development fixtures. The main failures include equivalent full-sentence answers rejected by frozen aliases, two unexpected abstentions despite complete evidence, and a redundant citation in verified mode. All failures are retained in the [AMD main summary](evidence/amd/results/synthetic/summary.json) and [stress summary](evidence/amd/results/stress/summary.json). No aliases or prompts were changed for this run. The different model/runtime prevents a direct comparison with the historical Ollama run, and these development fixtures establish no held-out or official score. See [STATUS.md](STATUS.md) and [DELIVERY.json](DELIVERY.json) for the evidence and remaining requirements.
