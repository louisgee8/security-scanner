"""Output formatting: applies severity colors via colorama.

Pure transformation. Takes the analyzer's raw output string, returns the same
string with ANSI color codes injected around severity labels.
"""

from colorama import Fore, Style, init

# autoreset=True ensures each colored block resets to default after printing
init(autoreset=True)

SEVERITY_COLORS = {
    "CRITICAL": f"{Fore.RED}{Style.BRIGHT}",
    "HIGH": f"{Fore.YELLOW}{Style.BRIGHT}",
    "MEDIUM": f"{Fore.BLUE}",
    "LOW": f"{Fore.GREEN}",
}


def colorize_severities(text: str) -> str:
    """Inject ANSI color codes around SEVERITY labels.

    Example:
        Input:  "SEVERITY: CRITICAL"
        Output: "SEVERITY: \\x1b[31m\\x1b[1mCRITICAL\\x1b[0m"
    """
    for severity, color in SEVERITY_COLORS.items():
        text = text.replace(
            f"SEVERITY: {severity}",
            f"SEVERITY: {color}{severity}{Style.RESET_ALL}",
        )
    return text
