"""Shared pytest fixtures for the security-scanner test suite.

Fixtures defined here are auto-discovered by pytest in every test file in this
directory. No imports needed in test files.
"""

import pytest

VULNERABLE_SAMPLE = """
import hashlib

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()
"""

MOCK_GEMINI_RESPONSE = """
---
SEVERITY: MEDIUM
TYPE: Weak Hashing Algorithm
DESCRIPTION: MD5 is cryptographically broken.
IMPACT: Passwords can be cracked via rainbow tables.
FIX: use bcrypt or argon2
---
""".strip()


@pytest.fixture
def vulnerable_code() -> str:
    """A small snippet of intentionally vulnerable code for testing."""
    return VULNERABLE_SAMPLE


@pytest.fixture
def mock_gemini_response() -> str:
    """A canned Gemini response in the format the analyzer expects."""
    return MOCK_GEMINI_RESPONSE


@pytest.fixture
def fake_api_key(monkeypatch: pytest.MonkeyPatch) -> str:
    """Set a fake GOOGLE_API_KEY for tests that need config to succeed."""
    key = "test-key-not-real"
    monkeypatch.setenv("GOOGLE_API_KEY", key)
    return key


@pytest.fixture
def no_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    """Ensure GOOGLE_API_KEY is unset so ConfigError paths can be tested."""
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
