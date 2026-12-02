---
title: IRA AI Backend
emoji: 🤖
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
---

# IRA AI — Hugging Face Space (Gradio)

Browser demo that calls your **IRA FastAPI** backend (`POST /api/chat`).  
Ollama and `ira-ai` run on a **VPS or Docker host**, not on this free Gradio Space.

## Space variables

| Variable | Required | Example |
|----------|----------|---------|
| `IRA_API_URL` | Yes (for live chat) | `https://your-api.example.com` |
| `IRA_API_KEY` | If backend uses `REQUIRE_API_KEY=true` | your secret |

**Settings → Space hardware:** CPU basic (free, 16 GB).

## Source

IRA monorepo: `ira_ai/huggingface/ira-ai-backend/` (push via `ira-ai-backend-remote` clone).