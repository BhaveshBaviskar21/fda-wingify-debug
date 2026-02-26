# 📊 Financial Document Analyzer

A modular Python project that analyzes financial PDF documents and generates structured insights using an agent-based architecture.

This version resolves earlier debugging issues, improves execution stability.

---

# 🧠 Project Overview

The system processes financial documents in a structured pipeline:

1. Load PDF document
2. Extract content using tools
3. Analyze extracted data using agents
4. Generate structured output
5. Save results to the outputs directory

The architecture separates responsibilities clearly:

- `tools.py` → Handles extraction, APIs, and file operations  
- `agents.py` → Handles reasoning and financial analysis  
- `task.py` → Controls execution flow  
- `main.py` → Application entry point  

This separation makes the system easier to debug, extend, and maintain.

------

# 📁 Project Structure

```
financial-document-analyzer-debug/
│
├── main.py
├── task.py
├── agents.py
├── tools.py
│
├── pyproject.toml
├── requirements.txt
├── .env
│
├── data/
│ └── sample.pdf
│
└── outputs/
```
---

# 🐍 Python Version Requirement

This project is built and tested using **Python 3.12**.

For best compatibility and stable execution, make sure you are using

```
Python 3.12.x
```
---

## Clone the Repository

```
git clone https://github.com/BhaveshBaviskar21/fda-wingify-debug.git

cd financial-document-analyzer
```

---

# ⚙️ Setup Instructions

## 1️⃣ Create Virtual Environment

Mac/Linux:

```
python3 -m venv venv
source venv/bin/activate
```


Windows:

```
python -m venv venv
venv\Scripts\activate
```


---

## 2️⃣ Install Dependencies

```
pip install uv
uv pip install .
```


---

## 3️⃣ Configure Environment Variables

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_api_key_here
```

Add any other required keys if your tools depend on additional services.

---

# ▶️ Running the Application

```
python main.py
```


Execution Steps:
- Loads PDF from `/data`
- Extracts document content
- Runs financial analysis
- Generates structured result
- Saves output inside `/outputs`

---

## 📘 Access the API Documentation

Once the server is running, open your browser and go to:

```
http://0.0.0.0:8000/docs
```

This opens the interactive Swagger UI interface where you can test the API directly from your browser.

---

## ▶️ Running a Financial Document Analysis

Follow these steps to analyze a document through the API interface:

1. Locate the `POST /analyze` endpoint.
2. Click on it to expand the section.
3. Click the **"Try it out"** button.
4. Use the **"Choose File"** option to upload your financial document (for example, a PDF report).
5. Click the blue **"Execute"** button to start processing.

After execution:

- The structured analysis result will appear in the **Response Body** section.
- You can monitor live processing logs in the terminal window where the server is running.
- Any validation or processing errors will also be displayed in the response panel.


---

## 💡 Notes

- Make sure the server is running before accessing `/docs`.
- Ensure your `.env` file contains required API keys.
- Large PDF files may take longer to process depending on system performance.

---



# 📥 Input

Place financial PDF files inside:

```
data/
```

---

# 📤 Output

Output include:
- Extracted financial metrics
- Summarized insights
- Structured JSON or formatted report

---

# 📸 Post-Analysis Output

After running the application, the system generates a structured financial analysis.


![Alt text](image.png)

 
---

# 🐞 Bugs Found and Fixes

## 1️⃣ Dependency Installation Issues

### Problem
The old version relied only on `requirements.txt`, which caused version conflicts and inconsistent setups across environments.

### Fix
- Introduced `pyproject.toml`
- Standardized dependency resolution
- Ensured reproducible installations
- Cleaned unused packages

Now dependencies can be installed reliably using:

```
uv pip install .
```

---

## 2️⃣ Unsafe Configuration Handling

### Problem
API keys and configuration values were not properly externalized.

### Fix
- Introduced `.env` file support
- Removed hardcoded secrets
- Improved portability and security

---

## 3️⃣ Unstable Execution Flow

### Problem
- Tools executed before proper initialization
- Data was not consistently passed between modules
- Output generation sometimes failed

### Fix
- Refactored `task.py` to enforce strict execution order
- Standardized data flow between tools and agents
- Added validation before writing output

## Debug

## Agent Role & Backstory Redesign

### Issue Identified

After reviewing the agent configurations, we noticed that the assigned roles and backstories were too generic and not aligned with financial analysis tasks. This affected:

- Context quality in LLM prompts
- Depth of financial reasoning
- Relevance of generated insights

The agents lacked domain-specific identity, which reduced analytical consistency.

### Debug Action Taken

We restructured the agents by:

- Assigning realistic financial roles (e.g., Investment Analyst, Risk Advisor, Financial Auditor)
- Writing domain-specific, experience-based backstories
- Aligning agent responsibilities with actual financial workflows

### Result

- Improved contextual reasoning
- More accurate financial interpretation
- Better structured analysis output
- Stronger task-agent alignment

---

## LLM Model Integration Challenges

### Issue Identified

We initially attempted to use a local LLM model. However, during multiple test cycles we encountered:

- Inconsistent responses
- Model instability
- Performance limitations
- Integration errors during agent execution

### Debug Action Taken

After testing multiple configurations, we transitioned to using the OpenAI LLM API.

We integrated it properly using an API key stored securely in the `.env` file.

### Why This Worked

- Stable and consistent responses
- Better financial reasoning capability
- No runtime instability
- Ability to monitor usage and token consumption via OpenAI dashboard
- Easier debugging and performance tracking

### Result

The OpenAI model provided reliable execution with no major runtime failures and improved overall output quality.

---

## FastAPI Integration Issues

### Issue Identified

The FastAPI layer was not properly connected to the internal Crew agents and task workflow. Specifically:

- API endpoints were not triggering the full agent pipeline
- Task execution flow was partially bypassed
- Results were not consistently returned in API responses

This meant the project could run locally via script but not reliably as an API service.

### Debug Action Taken

We refactored the API integration by:

- Connecting the `/analyze` endpoint directly to the task orchestration layer
- Ensuring agents are initialized within the API request lifecycle
- Standardizing response structure
- Adding proper file handling for uploaded documents

### Result

- The API now fully triggers the Crew workflow
- Responses return structured financial analysis
- Logs can be monitored live in the terminal
- The system works both as a script and as a service

---

## Tool Layer Improvements (Investment & Risk Analysis)

### Issue Identified

The original tool implementation extracted information but lacked structured financial categorization. Important investment indicators were missing, and risk classification was not standardized.

### Debug Action Taken

We enhanced the tools by:

- Adding structured financial fields:
  - Revenue
  - Profit
  - Debt
  - Investment metrics
- Improving parsing logic for financial statements
- Introducing risk classification levels:
  - Low Risk
  - Medium Risk
  - High Risk
- Strengthening investment evaluation logic

### Result

- More structured and meaningful output
- Clearer investment insight
- Standardized risk assessment
- Improved decision-support quality

