# Dynamo Log Report Task

This repository contains a **Terminal-Bench 2 (Harbor)** task designed to test autonomous AI agents on data processing and log parsing capabilities.

## 🎯 Task Objective
The agent is tasked with parsing a standard Apache-style access log (`/app/access.log`) and generating a structured JSON summary report (`/app/report.json`). 

The summary report must exactly include:
1. `total_requests`: The total number of HTTP requests.
2. `unique_ips`: The count of distinct client IP addresses.
3. `top_path`: The most frequently requested URL path.

## 🛠️ Architecture & Configuration
This task is authored strictly adhering to the **Terminal-Bench 2** standards:
- **Environment**: Pinned `python:3.13-slim-bookworm` base image ensuring strict reproducibility. 
- **Verifier**: Python-based test suite using `pytest` and `pytest-json-ctrf`. It rigorously validates the actual values produced, ensuring the verifier cannot be gamed.
- **Artifacts**: The agent is expected to produce exactly one artifact (`/app/report.json`).

## 🚀 Running the Task Locally

You can run and evaluate this task locally using the Harbor CLI:

### 1. Test with the Reference Solution (Oracle)
Verify that a correct implementation passes successfully and yields a reward of `1.0`:
```bash
harbor run -p . -a oracle
```

### 2. Test with a Non-Working Agent (Nop)
Verify that the task verifier correctly penalizes a failed or missing solution with a reward of `0.0`:
```bash
harbor run -p . --agent nop
```

## 📋 Four-way Consistency Guaranteed
This task has been meticulously checked to guarantee 4-way consistency between:
1. The **instructions** provided to the agent.
2. The **`artifacts`** defined in `task.toml`.
3. The assertions inside the **verifier** (`tests/test_outputs.py`).
4. The reference **solution** (`solution/solve.py`).