from fastapi.testclient import TestClient

from app.main import app, clean_text, format_content

client = TestClient(app)


def test_clean_text_normalizes_spacing_and_paragraphs():
    assert clean_text("  First   line  \r\n second line\r\n\r\n Third   paragraph ") == (
        "First line second line\n\nThird paragraph"
    )


def test_format_content_is_source_preserving():
    result = format_content("Heading\n\nBody   text.")
    assert result.title == "Heading"
    assert result.summary == "Heading Body text."
    assert result.generated == "Heading\n\nBody text."
    assert result.method == "deterministic_formatting"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_homepage_serves_interface():
    response = client.get("/")
    assert response.status_code == 200
    assert "AutoContentTool" in response.text
    assert "No AI API" in response.text


def test_generate_endpoint():
    response = client.post("/generate", json={"text": "A   useful draft."})
    assert response.status_code == 200
    data = response.json()
    assert data["generated"] == "A useful draft."
    assert data["method"] == "deterministic_formatting"


def test_generate_rejects_blank_text():
    response = client.post("/generate", json={"text": "   \n "})
    assert response.status_code == 422


def test_generate_rejects_text_over_limit():
    response = client.post("/generate", json={"text": "x" * 5001})
    assert response.status_code == 422
