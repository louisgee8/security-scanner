# security-scanner

AI-powered security vulnerability scanner using Google Gemini.

Scans source files for common security issues (SQL injection, hardcoded credentials, weak cryptography, command injection, etc.) and reports findings with severity, impact, and suggested fixes.

## Status

Phase 1 in progress: refactor to modular package + test suite. See `resources/IMPROVEMENT_PLAN.md`.

## Install (development)

```bash
python -m venv venv
source venv/bin/activate
pip install -e ".[dev]"
```

## Usage

```bash
security-scanner vulnerable.py
```

## Configuration

Set `GOOGLE_API_KEY` in a `.env` file at the project root.
