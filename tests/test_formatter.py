"""Tests for security_scanner.formatter."""

import pytest
from colorama import Fore, Style

from security_scanner.formatter import SEVERITY_COLORS, colorize_severities


@pytest.mark.parametrize(
    "severity,expected_color",
    [
        ("CRITICAL", f"{Fore.RED}{Style.BRIGHT}"),
        ("HIGH", f"{Fore.YELLOW}{Style.BRIGHT}"),
        ("MEDIUM", f"{Fore.BLUE}"),
        ("LOW", f"{Fore.GREEN}"),
    ],
)
def test_colorize_injects_ansi_codes_per_severity(
    severity: str, expected_color: str
) -> None:
    """Each severity label gets the expected ANSI color prefix."""
    text = f"SEVERITY: {severity}\nrest of report"
    result = colorize_severities(text)
    assert expected_color in result
    assert Style.RESET_ALL in result


def test_colorize_preserves_unrelated_text() -> None:
    """Anything other than severity labels passes through unchanged."""
    text = "TYPE: SQL Injection\nIMPACT: bad"
    assert colorize_severities(text) == text


def test_colorize_handles_multiple_severities_in_one_report() -> None:
    """A report with both HIGH and LOW gets both colorized."""
    text = "SEVERITY: HIGH\n---\nSEVERITY: LOW"
    result = colorize_severities(text)
    assert SEVERITY_COLORS["HIGH"] in result
    assert SEVERITY_COLORS["LOW"] in result


def test_colorize_empty_string_is_noop() -> None:
    assert colorize_severities("") == ""
