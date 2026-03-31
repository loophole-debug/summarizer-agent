# Text Summarizer Agent 📝
### Google Gen AI APAC 2026 — Track 1 Project Submission

An AI agent built with **Google ADK** and **Gemini 2.5 Flash**, deployed on **Google Cloud Run**.  
It accepts any block of text and returns a clean bullet-point summary with a main takeaway.

---

## Live Deployment

🚀 **Cloud Run URL**: https://text-summarizer-1036734194962.us-central1.run.app

---

## What it does

Send any text → get back a clean summary in seconds.

**Example input:**
```
Artificial intelligence is transforming industries worldwide.
From healthcare to finance, AI tools are helping professionals
work faster and smarter. However, concerns around job displacement
and data privacy continue to grow as adoption increases.
```

**Example output:**
```
- AI is being adopted across major industries including healthcare and finance
- It enables professionals to work more efficiently
- Growing concerns exist around job displacement
- Data privacy is a key issue as AI adoption increases

Main takeaway: AI offers major productivity benefits but raises important social and ethical concerns.
```

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Agent Framework | Google ADK 1.14.0 |
| AI Model | Gemini 2.5 Flash |
| Deployment | Google Cloud Run |
| Region | us-central1 |
| Language | Python 3.11 |
| Workflow | SequentialAgent (2 sub-agents) |

---

## Agent Architecture

```
User Input
    │
    ▼
root_agent (greeter)
    │  saves text to state via add_prompt_to_state tool
    ▼
summarizer_workflow (SequentialAgent)
    │
    ├── analyzer_agent    → extracts 3-5 key points from text
    │
    └── formatter_agent   → formats key points into bullet summary
                            with "Main takeaway:" sentence
```

---

## Project Structure

```
summarizer_agent/
├── __init__.py        ← Makes this a Python package (required by ADK)
├── agent.py           ← Full agent definition with SequentialAgent workflow
├── requirements.txt   ← Python dependencies
└── .env               ← Environment variables (not pushed to GitHub)
```

---

## How to Run Locally

### 1. Clone this repo
```bash
git clone https://github.com/loophole-debug/summarizer-agent.git
cd summarizer-agent
```

### 2. Create virtual environment
```bash
uv venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
uv pip install -r requirements.txt
```

### 4. Set environment variables
Create a `.env` file:
```
PROJECT_ID=your-gcp-project-id
MODEL="gemini-2.5-flash"
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_GENAI_USE_VERTEXAI=true
```

### 5. Run locally
```bash
adk web
```
Open http://localhost:8000 and select `summarizer_agent`.

---

## Test the Live API

```bash
curl -X POST https://text-summarizer-1036734194962.us-central1.run.app/run \
  -H "Content-Type: application/json" \
  -d '{
    "app_name": "summarizer_agent",
    "user_id": "user1",
    "session_id": "session1",
    "new_message": {
      "role": "user",
      "parts": [{"text": "hello"}]
    }
  }'
```

---

## Deployment

Deployed using ADK CLI:
```bash
uvx --from google-adk==1.14.0 \
adk deploy cloud_run \
  --project=$PROJECT_ID \
  --region=us-central1 \
  --service_name=text-summarizer \
  --with_ui \
  .
```

---

## Submission Info

- **Competition**: Google Gen AI APAC 2026
- **Track**: Track 1 — Build and Deploy AI Agents
- **GitHub**: https://github.com/loophole-debug/summarizer-agent
- **Live URL**: https://text-summarizer-1036734194962.us-central1.run.app