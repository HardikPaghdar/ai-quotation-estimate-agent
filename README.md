# AI Quotation & Estimate Agent

Convert service requests into transparent, itemized estimates with controlled pricing and human approval.

**Interactive case study · Python / FastAPI · Local NLP model · SQLite · Browser UI**

![Actual local API execution — completed workflow](docs/images/workflow.png)

## Business use case

A property maintenance contractor needs to turn customer requirements into a consistent quotation before dispatching a technician.

This repository is an independent, runnable **portfolio demonstration**, not a production service or a customer deployment. It uses fictional data and never triggers an external action.

## Demo walkthrough

| Stage | Behavior |
| --- | --- |
| Analyze request | Classify service scope |
| Calculate estimate | Apply a fixed rate card |
| Approve & export | Download an itemized PDF |

1. Launch the app and open [http://localhost:8000](http://localhost:8000).
2. Click **Load sample**, then **Run workflow**. Expected result: **Draft**.
3. Choose **Approve estimate**. The result changes to **Approved**.
4. Export the result and inspect the persisted activity history.

![Actual local API execution — confirmed next action](docs/images/confirmed.png)

## How it works

```mermaid
flowchart LR
    A[Browser / REST request] --> B[Validate inputs]
    B --> C[Local intent classifier]
    B --> D[Domain guardrails]
    C --> D
    D --> E[Explainable result]
    E --> F[SQLite run record]
    F --> G[Explicit human action]
    G --> H[Updated record / export]
```

The intent model suggests a category from scope text. The chosen rate card is authoritative: installation $180/h, repair $120/h, maintenance $85/h. Material cost is user-provided. An explicit approval changes the quote status; a downloadable PDF contains the actual line items. Taxes and delivery fees are excluded. No emails are sent.

The model is a small multinomial Naive Bayes classifier trained at runtime on bundled example utterances. It runs offline without keys. Its score is **not calibrated** and should never be interpreted as a validated probability or proof of accuracy. The deterministically enforced business rules control actions.

## Run locally

Requires Python 3.11+.

```bash
git clone https://github.com/HardikPaghdar/ai-quotation-estimate-agent.git
cd ai-quotation-estimate-agent
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8000
```

Open [the demo](http://localhost:8000) or [Swagger API docs](http://localhost:8000/docs). No API keys are needed. The default SQLite file is `demo.sqlite3`; set the optional `DEMO_DB` environment variable to another path. To reset local demo history, stop the server and delete the SQLite file.

```bash
docker build -t quote-demo .
docker run --rm -p 127.0.0.1:8000:8000 quote-demo
```

## REST API

| Method | Path | Purpose |
| --- | --- | --- |
| GET | /health | Readiness |
| GET | /api/config | Sample inputs and workflow |
| POST | /api/runs | Execute a workflow |
| GET | /api/runs | Latest 20 local results |
| POST | /api/runs/{id}/action | Perform a currently permitted action |
| GET | /api/runs/{id}/download | Export PDF |

```bash
curl -X POST http://localhost:8000/api/runs \
  -H 'Content-Type: application/json' \
  -d '{"customer": "Cedar Property Services", "scope": "Install new equipment and fit replacement unit at the commercial site.", "service": "Installation", "hours": 6, "materials": 340}'
```

Import the [Postman collection](docs/postman_collection.json) to exercise the complete flow.

## Verification

```bash
python -m unittest discover -s tests -v
```

The automated suite covers the positive workflow, allowed state transitions, duplicate-action protection, invalid and negative inputs, and domain-specific behavior. The README PNGs are visual reports drawn directly from real FastAPI responses for the bundled synthetic sample, including the confirmed state; they are not browser screenshots or invented UI mockups. Browser screenshot automation is also included below. The local validation environment lacked a working Chromium executable, so browser screenshots are not claimed as locally verified.

### Capture real browser screenshots

```bash
pip install playwright
python -m playwright install chromium
python scripts/capture_browser.py
```

The script starts a fresh local server, runs the sample, confirms an action, downloads the export, checks persistence and mobile width, and saves browser screenshots in `browser-screenshots/`. The CI workflow runs the same browser smoke test and uploads the files as an artifact.

## Repository structure

```text
app.py              HTTP API and SQLite persistence
engine.py           Domain rules and intent examples
common.py           Local classifier and validation
demo.json           Synthetic sample and UI configuration
static/             Responsive workflow UI
tests/              API and domain tests
docs/               Case study, Postman and real screenshots
.github/workflows/  Automated CI
```

## Limitations and next steps

This local demo does not implement authentication, production security, external integrations or a validated ML model. Do not enter real personal or business-sensitive data. See the [case study and production checklist](docs/case-study.md).

Built as part of [Hardik Paghdar's AI engineering portfolio](https://github.com/HardikPaghdar).
