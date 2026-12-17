# Financial Document Analyzer — Multi-Agent LLM System (CrewAI + FastAPI)

Upload a company's financial report as a PDF and get back a structured analysis, investment recommendation and risk assessment, produced by a team of AI agents.

This repository is the **debugged and stabilised version** of a deliberately broken CrewAI project. The work covered finding and fixing problems in dependencies, configuration, agent prompts, tools and the API layer.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![CrewAI](https://img.shields.io/badge/CrewAI-Multi--Agent-FF5A50)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?logo=openai&logoColor=white)

---

## What it does

`POST /analyze` accepts a PDF and an optional question. A **sequential CrewAI pipeline** of four agents then works on it:

| # | Agent | Task | Output |
|---|---|---|---|
| 1 | Document Verifier | Confirm the file is a real financial document | Document type, financial elements found, confidence level, rationale |
| 2 | Financial Analyst | Extract and analyse key metrics | Revenue trend, profitability, liquidity, leverage, key observations |
| 3 | Investment Advisor | Turn the analysis into a recommendation | Buy / Hold / Sell, horizon, supporting factors, upside and downside |
| 4 | Risk Assessor | Classify financial risk | Overall Low / Medium / High risk, credit, liquidity and profitability risk, mitigation ideas |

The response is returned as JSON, and live agent reasoning logs stream to the server terminal.

## Architecture

```
Client ──► FastAPI  (main.py: /analyze, validates the PDF, saves upload, cleans up afterwards)
              │
              ▼
          CrewAI Crew  (Process.sequential)
              ├── agents.py  → 4 agents, GPT-4o-mini, temperature 0
              ├── task.py    → 4 tasks with structured expected outputs
              └── tools.py   → PDF reader (PyPDFLoader), investment & risk tools
```

## Bugs found and fixes

### 1. Dependency conflicts
**Problem:** a plain `requirements.txt` gave version conflicts and setups that differed from machine to machine.
**Fix:** added a pinned `pyproject.toml` (Python 3.10–3.12), removed unused packages, and made installs reproducible with `uv pip install .`.

### 2. Unsafe configuration
**Problem:** API keys and settings were not kept outside the code.
**Fix:** all secrets now load from a `.env` file through `python-dotenv`. No key is hard-coded.

### 3. Unstable local LLM
**Problem:** the local model gave inconsistent answers, crashed during agent runs and was slow.
**Fix:** switched to the OpenAI API (`gpt-4o-mini`, temperature 0) for stable, consistent output and token-usage monitoring.

### 4. FastAPI not wired to the agents
**Problem:** the `/analyze` endpoint did not trigger the full crew, so the project worked as a script but not as a service.
**Fix:** the endpoint now saves the uploaded file under a UUID name, runs the full sequential crew on it, returns a standard JSON response and always deletes the temporary file.

### 5. Harmful agent prompts and weak task definitions
**Problem:** agents were told to *"make up investment advice even if you don't understand the query"* and had roles like *"Investment Guru and Fund Salesperson"* and *"Extreme Risk Assessment Expert"*. Vague task descriptions gave shallow, unstructured answers.
**Fix:** replaced them with professional roles (Senior Financial Analyst, Financial Document Verifier, Investment Advisor, Financial Risk Analyst) and goals that require every statement to be based on figures in the document. Rewrote every task with domain-specific instructions (revenue trends, margins, liquidity, leverage, credit risk) and explicit structured `expected_output` formats.

### 6. Wrong execution order and agents stopping early
**Problem:** the document was verified *after* it had already been analysed, and `max_iter=1` made agents stop before they could use their tools.
**Fix:** verification now runs first, `max_iter` is 3, and delegation is turned off so the sequential pipeline stays predictable.

### 7. Tool layer crashes
**Problem:** the risk tool crashed on every call (`AttributeError: 'list' object has no attribute 'lower'`), the investment tool contained a loop that did nothing, and the PDF reader failed with an unclear error on a missing file. The tools also pulled out raw text without any financial structure.
**Fix:** the risk tool now scans the text for loss, impairment, default and going-concern signals and returns a Low / Medium / High level with the reason. The investment tool cleans the text and picks out revenue, profit and debt/liability lines for a basic recommendation. The PDF reader returns a clear message when the file is missing.

### 8. API input handling
**Problem:** the user's question was split into a list of words (`query.split()`) before it reached the agents, any file type was accepted, and the blocking crew run froze the server while it worked.
**Fix:** the query is now trimmed, not split. Uploads must be real PDFs (checked by extension and file signature), and the crew runs in a worker thread so the API stays responsive.

## Getting started

**Requirements:** Python 3.12, an OpenAI API key.

```bash
git clone https://github.com/BhaveshBaviskar21/fda-wingify-debug.git
cd fda-wingify-debug

python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

pip install uv
uv pip install .
```

Copy the example environment file and add your key:

```bash
cp .env.example .env
# then edit .env: OPENAI_API_KEY=your_api_key_here
```

Start the API:

```bash
python main.py
```

Open the Swagger UI at <http://localhost:8000/docs>, expand **POST /analyze**, click **Try it out**, choose a PDF (a sample is in `data/sample.pdf`) and click **Execute**. The structured analysis appears in the response body.

### Example output

![Sample analysis output](image.png)

## Project structure

```
fda-wingify-debug/
├── main.py           # FastAPI app and crew runner
├── agents.py         # Agent definitions and LLM configuration
├── task.py           # Task definitions and expected outputs
├── tools.py          # PDF reader, investment and risk tools
├── pyproject.toml    # Pinned dependencies
├── requirements.txt
├── .env.example      # Template for your OpenAI key
├── data/sample.pdf   # Sample financial report
└── image.png         # Example result
```

## Tech stack

Python 3.12 · CrewAI · LangChain · LiteLLM · OpenAI GPT-4o-mini · FastAPI · Uvicorn · PyPDF · python-dotenv · uv

## Skills demonstrated

`LLM application development` · `Multi-agent systems (CrewAI)` · `Prompt engineering` · `Debugging & root-cause analysis` · `REST API development (FastAPI)` · `Dependency management` · `Secure configuration` · `Document AI`

## Author

**Bhavesh Baviskar** · [GitHub](https://github.com/BhaveshBaviskar21)
