# PrimeNexGen VoiceOps

A real-time voice AI agent for the Twilio Voice AI Hackathon. Callers reach a live phone number and complete a business workflow in a natural conversation: qualify the request, schedule a consultation, and confirm the result.

## What this repo is

This is the starting repository for **PrimeNexGen VoiceOps**, a Track 1 Voice AI Agent. Twilio handles telephony, speech recognition, text-to-speech, and turn-taking. This project owns the conversation, the workflow, and the tools the agent can run.

## Planned stack

| Layer | Choice |
| --- | --- |
| Telephony | Twilio Conversation Relay |
| Backend | Python + FastAPI |
| Agent | LLM with tool calling |
| Data | PostgreSQL |
| Hosting | Public HTTPS endpoint |

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8080
```

## License

MIT
