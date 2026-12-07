# Trace a LangChain App with LangSmith

## Project Overview
This project demonstrates how to build a LangChain application using a locally hosted Qwen 2.5 model through Ollama and monitor application execution using LangSmith.

## Objective
To understand how LangSmith tracing captures prompts, AI responses, execution latency, and token usage.

## Technologies Used
- Python
- LangChain
- Ollama
- Qwen 2.5
- LangSmith
- VS Code

## Project Structure
```text
traced-app/
│
├── traced_app.py
├── README.md
├── .gitignore
└── screenshots/
    ├── langsmith_all_runs.png
    └── langsmith_run_details.png
```

## Implementation

### 1. Model Setup
Integrated the Qwen 2.5 model using Ollama and LangChain.

### 2. Prompt Execution
Executed three different prompts:
- What is Artificial Intelligence?
- What is LangChain and why is it useful?
- How does AI automation help businesses?

### 3. LangSmith Tracing
Enabled LangSmith tracing using environment variables to monitor application runs.

### 4. Performance Monitoring
Reviewed prompts, responses, latency, and token usage through the LangSmith dashboard.

## Learning Outcomes
- Understanding LangChain integration.
- Running local AI models using Ollama.
- Executing multiple prompts through Python.
- Monitoring AI application execution using LangSmith.
- Understanding token usage and execution latency.

## Final Deliverables
- Python application (`traced_app.py`)
- Three successful prompt executions.
- LangSmith dashboard screenshots.
- One expanded trace screenshot.

## Author
AI Developer | Week 2 - Day 3 Assignment
