# ClaimSense

AI-Powered Motor Insurance Claim Investigation System

---

## Features

- FastAPI Backend
- Claims Repository
- Risk Classification Engine
- Investigation Workflow Agent
- Policy Knowledge Base
- Retrieval Augmented Generation (RAG)
- Investigator Chatbot
- Human Approval Gate
- Prompt Engineering Experiments
- Validation Layer
- Dashboard UI

---

## Installation

### Clone Project

```bash
git clone https://github.com/bharathgurujala/claimsense.git
cd claimsense
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Copy:

```text
.env.example
```

to:

```text
.env
```

Add:

```env
OPENAI_API_KEY=
GEMINI_API_KEY=
MODEL_PROVIDER=simulation
```

---

## Start Application

```bash
python -m uvicorn app.api:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

## API Endpoints

### Health

```text
GET /api/health
```

### Claims

```text
GET /api/claims
```

```text
GET /api/claims/{claim_id}
```

```text
POST /api/claims
```

### Analysis

```text
POST /api/claims/{claim_id}/analyse
```

### Investigation

```text
POST /api/claims/{claim_id}/investigate
```

### Chat

```text
POST /api/chat
```

### Decision

```text
POST /api/claims/{claim_id}/decision
```

---

## Human-In-The-Loop Requirements

ClaimSense never:

- Automatically approves a claim
- Automatically rejects a claim
- Applies status changes without confirmation
- Invents policy coverage

Human approval is always required.

---

## Screenshots

Screenshots are not yet included in this repository; the captures below are planned. For a guided tour in the meantime, see [DEMO_WALKTHROUGH.md](DEMO_WALKTHROUGH.md). Planned captures:

- Dashboard
- Investigation
- Chatbot
- Approval workflow

When captured, place them inside:

```text
screenshots/
```


---
## Project Structure

```text
claimsense/
├── app/              # FastAPI app, agent, classifier, RAG, chatbot, validator
├── data/             # claims.json sample claims repository
├── policy_docs/      # Policy knowledge base used by RAG
├── tests/            # Pytest suite
├── ui/               # Dashboard frontend
└── DEMO_WALKTHROUGH.md
```

## Simulation Mode

`MODEL_PROVIDER=simulation` is the default, so the app and tests run locally without any API key. Set a real provider and key in your local `.env` only when you want live model calls — never commit `.env`.

## Running Tests

The pytest suite in `tests/` covers claim classification, missing-document detection, response validation and the investigation agent. It runs in simulation mode, so no API key is needed:

```bash
pip install -r requirements.txt
python -m pytest tests -q
```
