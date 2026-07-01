"""Vulnerability analysis: builds the prompt and calls Gemini.

Pure-ish: takes source code as a string, returns the model's analysis as a string.
No file I/O, no printing. The CLI layer handles that.
"""

from google import genai

from security_scanner.config import get_api_key, get_model_name

SECURITY_PROMPT = """
Analyze this code for security vulnerabilities. Be concise.

For each issue use this exact format:

---
SEVERITY: [CRITICAL/HIGH/MEDIUM/LOW]
TYPE: [Vulnerability Name]
DESCRIPTION: [One sentence explaining the issue]
IMPACT: [One sentence on potential damage]
FIX: [Code snippet only]
---

Code:
{code}
"""


class AnalysisError(RuntimeError):
    """Raised when the Gemini call fails or returns unusable output."""


def _build_client() -> genai.Client:
    """Build and return a Gemini API client.

    Done lazily (at call time, not import time) so tests and tools that import
    the package without an API key set don't crash on import.
    """
    return genai.Client(api_key=get_api_key())


def analyze_code(code: str) -> str:
    """Send source code to Gemini and return the raw analysis text.

    Args:
        code: source code to scan.

    Returns:
        The model's response text, formatted per SECURITY_PROMPT.

    Raises:
        AnalysisError: if the model call fails or returns no text.
    """
    if not code.strip():
        raise AnalysisError("Cannot analyze empty source code.")

    client = _build_client()
    try:
        response = client.models.generate_content(
            model=get_model_name(),
            contents=SECURITY_PROMPT.format(code=code),
        )
    except Exception as exc:
        raise AnalysisError(f"Gemini API call failed: {exc}") from exc

    if not response.text:
        raise AnalysisError("Gemini returned an empty response.")

    return response.text
