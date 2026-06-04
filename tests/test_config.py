"""Tests for security_scanner.config."""

import pytest

from security_scanner.config import ConfigError, get_api_key, get_model_name


def test_get_api_key_returns_value_when_set(fake_api_key: str) -> None:
    assert get_api_key() == fake_api_key


def test_get_api_key_raises_when_missing(no_api_key: None) -> None:
    with pytest.raises(ConfigError, match="GOOGLE_API_KEY"):
        get_api_key()


def test_get_model_name_defaults_to_gemini(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("SCANNER_MODEL", raising=False)
    assert get_model_name() == "gemini-2.5-flash"


def test_get_model_name_honors_override(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SCANNER_MODEL", "gemini-pro")
    assert get_model_name() == "gemini-pro"
