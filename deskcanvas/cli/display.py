"""Terminal display styling, banners, and Rich console helpers."""

from __future__ import annotations

from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()


def print_banner() -> None:
    """Prints the stylish DeskCanvas ASCII art banner."""
    banner_text = Text()
    banner_text.append("  ___  ____ ____ _  _ ____ ____ _  _ _  _ ____ ____\n", style="bold cyan")
    banner_text.append("  |  \\ |___ [__  |_/  |    |__| |\\ | |  | |__| [__ \n", style="bold bright_blue")
    banner_text.append("  |__/ |___ ___] | \\_ |___ |  | | \\|  \\/  |  | ___]\n", style="bold magenta")
    banner_text.append("        macOS Aesthetic Desktop Layout Designer    \n", style="italic yellow")

    panel = Panel(
        Align.center(banner_text),
        border_style="bright_blue",
        subtitle="[dim]Design Your macOS Canvas[/dim]",
        padding=(0, 2),
    )
    console.print(panel)


def print_success(msg: str) -> None:
    console.print(f"[bold green]✔[/bold green] {msg}")


def print_info(msg: str) -> None:
    console.print(f"[bold cyan]ℹ[/bold cyan] {msg}")


def print_warning(msg: str) -> None:
    console.print(f"[bold yellow]⚠[/bold yellow] {msg}")


def print_error(msg: str) -> None:
    console.print(f"[bold red]✖[/bold red] {msg}")
