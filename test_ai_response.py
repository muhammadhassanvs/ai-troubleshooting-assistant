
from types import SimpleNamespace

import modules.ai_response as ai_response


def test_generate_ai_response_success(monkeypatch):
    """Check whether the AI response is returned correctly."""

    retrieved_issues = [
        {
            "id": "KB-001",
            "title": "Payment API returning HTTP 500 error",
            "category": "Payment API",
            "symptoms": ["Payment API returns HTTP 500"],
            "possible_causes": ["Internal server error"],
            "diagnostic_checks": ["Review application logs"],
            "known_resolutions": ["Investigate the server error"],
            "escalation_team": "Backend Engineering Team",
            "similarity_score": 0.45
        }
    ]

    expected_response = "Check the application logs and investigate the server error."

    def mock_generate_content(model, contents):
        assert model == "gemini-3.5-flash-lite"
        assert "KB-001" in contents
        assert "Payment API returning HTTP 500 error" in contents

        return SimpleNamespace(text=expected_response)

    monkeypatch.setattr(
        ai_response.client.models,
        "generate_content",
        mock_generate_content
    )

    result = ai_response.generate_ai_response(
        "My payment API is returning HTTP 500",
        retrieved_issues
    )

    assert result == expected_response


def test_generate_ai_response_without_knowledge():
    """Check whether the function handles missing KB results."""

    result = ai_response.generate_ai_response(
        "My laptop screen is broken",
        []
    )

    assert "couldn't find" in result.lower()
    assert "knowledge base" in result.lower()


def test_generate_ai_response_empty_gemini_response(monkeypatch):
    """Check whether an empty Gemini response is handled."""

    retrieved_issues = [
        {
            "id": "KB-001",
            "title": "Payment API returning HTTP 500 error"
        }
    ]

    def mock_generate_content(model, contents):
        return SimpleNamespace(text=None)

    monkeypatch.setattr(
        ai_response.client.models,
        "generate_content",
        mock_generate_content
    )

    result = ai_response.generate_ai_response(
        "My payment API is returning HTTP 500",
        retrieved_issues
    )

    assert "couldn't generate" in result.lower()



def test_generate_ai_response_api_error(monkeypatch):
    """Check whether Gemini API errors are propagated."""

    retrieved_issues = [
        {
            "id": "KB-001",
            "title": "Payment API returning HTTP 500 error"
        }
    ]

    def mock_generate_content(model, contents):
        raise RuntimeError("Simulated Gemini API failure")

    monkeypatch.setattr(
        ai_response.client.models,
        "generate_content",
        mock_generate_content
    )

    import pytest

    with pytest.raises(RuntimeError, match="Simulated Gemini API failure"):
        ai_response.generate_ai_response(
            "My payment API is returning HTTP 500",
            retrieved_issues
        )
