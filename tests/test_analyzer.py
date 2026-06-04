"""Tests for security_scanner.analyzer.

The Gemini SDK is mocked at the module level so no real API calls happen.
"""

from unittest.mock import MagicMock

import pytest

from security_scanner.analyzer import SECURITY_PROMPT, AnalysisError, analyze_code


def test_security_prompt_contains_required_format_keywords() -> None:
    """Prompt must instruct the model on the expected output schema."""
    for keyword in ("SEVERITY", "TYPE", "DESCRIPTION", "IMPACT", "FIX"):
        assert keyword in SECURITY_PROMPT


def test_security_prompt_has_code_placeholder() -> None:
    """Prompt must template {code} so analyze_code can inject source."""
    assert "{code}" in SECURITY_PROMPT


def test_analyze_code_rejects_empty_input(fake_api_key: str) -> None:
    with pytest.raises(AnalysisError, match="empty"):
        analyze_code("")


def test_analyze_code_rejects_whitespace_only(fake_api_key: str) -> None:
    with pytest.raises(AnalysisError, match="empty"):
        analyze_code("   \n\t  ")


def test_analyze_code_returns_response_text(
    fake_api_key: str,
    mock_gemini_response: str,
    mocker,
) -> None:
    """Happy path: analyzer returns the mocked Gemini response verbatim."""
    fake_response = MagicMock(text=mock_gemini_response)
    fake_model = MagicMock()
    fake_model.generate_content.return_value = fake_response
    mocker.patch(
        "security_scanner.analyzer.genai.GenerativeModel",
        return_value=fake_model,
    )
    mocker.patch("security_scanner.analyzer.genai.configure")

    result = analyze_code("def foo(): pass")

    assert result == mock_gemini_response
    fake_model.generate_content.assert_called_once()


def test_analyze_code_wraps_sdk_errors(fake_api_key: str, mocker) -> None:
    """SDK exceptions should be re-raised as AnalysisError."""
    fake_model = MagicMock()
    fake_model.generate_content.side_effect = RuntimeError("network down")
    mocker.patch(
        "security_scanner.analyzer.genai.GenerativeModel",
        return_value=fake_model,
    )
    mocker.patch("security_scanner.analyzer.genai.configure")

    with pytest.raises(AnalysisError, match="network down"):
        analyze_code("def foo(): pass")


def test_analyze_code_raises_on_empty_response(fake_api_key: str, mocker) -> None:
    """If Gemini returns no text, we should fail loudly, not silently."""
    fake_response = MagicMock(text="")
    fake_model = MagicMock()
    fake_model.generate_content.return_value = fake_response
    mocker.patch(
        "security_scanner.analyzer.genai.GenerativeModel",
        return_value=fake_model,
    )
    mocker.patch("security_scanner.analyzer.genai.configure")

    with pytest.raises(AnalysisError, match="empty response"):
        analyze_code("def foo(): pass")
