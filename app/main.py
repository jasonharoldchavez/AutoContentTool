"""AutoContentTool API and same-origin web interface."""

from __future__ import annotations

import re
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, field_validator

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"
MAX_TEXT_LENGTH = 5_000

app = FastAPI(
    title="AutoContentTool",
    description=(
        "A deterministic text-cleaning and structuring tool. "
        "This MVP does not call an AI model or invent content."
    ),
    version="0.2.0",
)

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


class GenerateRequest(BaseModel):
    text: str = Field(min_length=1, max_length=MAX_TEXT_LENGTH)

    @field_validator("text")
    @classmethod
    def reject_blank_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Text must contain at least one non-whitespace character.")
        return value


class GenerateResponse(BaseModel):
    original: str
    title: str
    summary: str
    generated: str
    method: str = "deterministic_formatting"


def clean_text(text: str) -> str:
    """Normalize line endings, whitespace, and paragraph spacing."""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    paragraphs = []
    for paragraph in re.split(r"\n\s*\n", normalized):
        cleaned_lines = [
            re.sub(r"[ \t]+", " ", line).strip()
            for line in paragraph.split("\n")
        ]
        cleaned = " ".join(line for line in cleaned_lines if line)
        if cleaned:
            paragraphs.append(cleaned)
    return "\n\n".join(paragraphs)


def format_content(text: str) -> GenerateResponse:
    """Return source-preserving structure; do not fabricate or paraphrase."""
    cleaned = clean_text(text)
    first_line = cleaned.split("\n", 1)[0]
    title = first_line[:80].rstrip()
    summary = cleaned.replace("\n\n", " ")
    if len(summary) > 240:
        summary = summary[:237].rstrip() + "..."
    return GenerateResponse(
        original=text,
        title=title,
        summary=summary,
        generated=cleaned,
    )


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "mode": "deterministic_formatting"}


@app.post("/generate", response_model=GenerateResponse)
def generate_content(payload: GenerateRequest) -> GenerateResponse:
    return format_content(payload.text)


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(FRONTEND_DIR / "index.html")
