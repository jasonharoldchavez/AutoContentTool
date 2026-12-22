# AutoContentTool

A small, privacy-conscious tool that turns rough text into a clean, structured draft.

## What it does today

- Accepts up to 5,000 characters of user-provided text.
- Normalizes whitespace and paragraph breaks.
- Extracts a suggested heading from the first line and a short preview from the beginning of the text.
- Returns the cleaned draft without inventing facts or adding claims.
- Provides a mobile-friendly browser interface and a JSON API.

**Important:** this version does not connect to an AI model. Its formatting is deterministic and extractive. It does not paraphrase, fact-check, or generate original material. The interface and API describe that limitation clearly.

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000.

## API

### `GET /health`

Returns a basic health response.

### `POST /generate`

Request:

```json
{
  "text": "A rough paragraph that needs cleaning."
}
```

Response:

```json
{
  "original": "A rough paragraph that needs cleaning.",
  "title": "A rough paragraph that needs cleaning.",
  "summary": "A rough paragraph that needs cleaning.",
  "generated": "A rough paragraph that needs cleaning.",
  "method": "deterministic_formatting"
}
```

The title and summary are excerpts from the submitted text, not AI-generated content. Blank input and text longer than 5,000 characters are rejected with HTTP 422.

## Tests

```bash
pip install -r requirements-dev.txt
pytest -q
```

## Deployment

The root `render.yaml` defines one Python web service. The browser interface is served by the same FastAPI process, so it uses a same-origin API and does not need a separately configured frontend URL.

No database, account system, tracking, or paid AI API is required.

## Current release status

This is an early MVP candidate, not a validated commercial product. Before charging customers, complete real-device testing, accessibility review, dependency/security review, ownership and license review, and customer validation. The repository currently has a license file nested under `app/app/LICENSE`; it has deliberately not been copied to the repository root pending a project-wide provenance review.
