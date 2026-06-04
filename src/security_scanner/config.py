"""Configuration loading for security-scanner.

Centralizes API key loading and model selection so we can swap secret sources
(env file, Docker secret, AWS Secrets Manager) without touching the analyzer.
"""

import os

from dotenv import load_dotenv

# Load .env file once at import. Safe — load_dotenv() is a no-op if no file exists.
load_dotenv()

DEFAULT_MODEL = "gemini-2.5-flash"


class ConfigError(RuntimeError):
    """Raised when required configuration is missing or invalid."""


def get_api_key() -> str:
    """Return the Google API key from the environment.

    Raises:
        ConfigError: if GOOGLE_API_KEY is not set.
    """
    key = os.getenv("GOOGLE_API_KEY")
    if not key:
        raise ConfigError(
            "GOOGLE_API_KEY is not set. Add it to your .env file or export it."
        )
    return key


def get_model_name() -> str:
    """Return the Gemini model name (overridable via SCANNER_MODEL env var)."""
    return os.getenv("SCANNER_MODEL", DEFAULT_MODEL)
