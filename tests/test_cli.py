"""Tests for security_scanner.cli.

Uses Typer's CliRunner to invoke the app in-process and inspect exit codes
and stdout/stderr without spawning a subprocess.
"""

from pathlib import Path

import pytest
from typer.testing import CliRunner

from security_scanner.cli import app

runner = CliRunner()


def test_scan_happy_path(
    tmp_path: Path,
    fake_api_key: str,
    mock_gemini_response: str,
    mocker,
) -> None:
    """Happy path: scan a real temp file, get colorized output, exit 0."""
    src = tmp_path / "sample.py"
    src.write_text("def foo(): pass")

    mocker.patch(
        "security_scanner.cli.analyze_code",
        return_value=mock_gemini_response,
    )

    result = runner.invoke(app, [str(src)])

    assert result.exit_code == 0
    assert "Scanning:" in result.stdout
    assert "Weak Hashing Algorithm" in result.stdout


def test_scan_missing_file_exits_with_error(fake_api_key: str) -> None:
    """Typer's exists=True validator should reject missing files before our code runs."""
    result = runner.invoke(app, ["/nonexistent/path.py"])
    assert result.exit_code == 2  # Typer's usage error code for failed arg validation


def test_scan_propagates_config_error(
    tmp_path: Path,
    no_api_key: None,
    mocker,
) -> None:
    """Missing API key surfaces as exit code 2."""
    src = tmp_path / "sample.py"
    src.write_text("def foo(): pass")

    from security_scanner.config import ConfigError

    mocker.patch(
        "security_scanner.cli.analyze_code",
        side_effect=ConfigError("GOOGLE_API_KEY missing"),
    )

    result = runner.invoke(app, [str(src)])
    assert result.exit_code == 2
    assert "Config error" in result.output  # Verify it was OUR handler, not Typer's


def test_scan_propagates_analysis_error(
    tmp_path: Path,
    fake_api_key: str,
    mocker,
) -> None:
    """API failure surfaces as exit code 1."""
    src = tmp_path / "sample.py"
    src.write_text("def foo(): pass")

    from security_scanner.analyzer import AnalysisError

    mocker.patch(
        "security_scanner.cli.analyze_code",
        side_effect=AnalysisError("API blew up"),
    )

    result = runner.invoke(app, [str(src)])
    assert result.exit_code == 1
    assert "Analysis failed" in result.output
