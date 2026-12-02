# gemini-chatbot

Terminal chatbot using Google Gemini (`google-genai`), Python 3.15 + uv 0.13, running in Docker.

## Run with Docker

```bash
cp .env.example .env   # add your GEMINI_API_KEY (https://aistudio.google.com/apikey)
docker compose run --rm chatbot
```

## Run locally

```bash
uv sync
export GEMINI_API_KEY=...
uv run chatbot
```

## Run tests

```bash
uv run pytest
```
