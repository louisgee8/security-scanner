"""Typer-based CLI entry point.

Orchestrates: reads the file, hands code to analyzer, colorizes via formatter,
prints to stdout. All user-facing I/O lives here.
"""

from pathlib import Path

import typer

from security_scanner.analyzer import AnalysisError, analyze_code
from security_scanner.config import ConfigError
from security_scanner.formatter import colorize_severities

app = typer.Typer(
    help="AI-powered security vulnerability scanner.",
    no_args_is_help=True,
)


@app.command()
def scan(
    filepath: Path = typer.Argument(
        ...,
        exists=True,
        file_okay=True,
        dir_okay=False,
        readable=True,
        help="Source file to scan for vulnerabilities.",
    ),
) -> None:
    """Scan a single source file for security vulnerabilities."""
    code = filepath.read_text()

    header = "=" * 60
    typer.echo(f"\n{header}\nScanning: {filepath}\n{header}\n")

    try:
        analysis = analyze_code(code)
    except ConfigError as exc:
        typer.secho(f"Config error: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=2) from exc
    except AnalysisError as exc:
        typer.secho(f"Analysis failed: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc

    typer.echo(colorize_severities(analysis))


if __name__ == "__main__":
    app()
