"""Summary panel and visual layout inspection display."""

from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from deskcanvas.models.types import LayoutResult
from deskcanvas.preview.ascii_canvas import format_items_legend, render_ascii_canvas


def display_layout_preview(layout_result: LayoutResult, console: Console) -> None:
    """Renders a rich graphical preview panel in the terminal."""
    # 1. ASCII Map Canvas
    ascii_map = render_ascii_canvas(layout_result, width=70, height=18)

    canvas_panel = Panel(
        ascii_map,
        title="[bold cyan]✨ Visual Layout Blueprint[/bold cyan]",
        subtitle="[dim]2D Mini-Desktop Coordinate Map[/dim]",
        border_style="cyan",
    )
    console.print(canvas_panel)

    # 2. Metadata table
    info_table = Table(show_header=False, box=None, padding=(0, 2))
    info_table.add_column("Key", style="bold magenta", width=18)
    info_table.add_column("Value", style="bright_white")

    anchor_name = layout_result.anchor_item.name if layout_result.anchor_item else "None"

    info_table.add_row("🎨 Style Name:", f"[bold green]{layout_result.layout_name}[/bold green]")
    info_table.add_row("🔮 Vibe Mode:", f"[yellow]{layout_result.vibe.value}[/yellow]")
    info_table.add_row("📦 Items Arranged:", f"[bold cyan]{layout_result.total_items}[/bold cyan] desktop items")
    info_table.add_row("⭐ Hero / Anchor:", f"[bold gold1]{anchor_name}[/bold gold1]")
    info_table.add_row("📐 Target Canvas:", f"{layout_result.screen_bounds.width} x {layout_result.screen_bounds.height} px")

    meta_panel = Panel(info_table, title="[bold]📋 Arrangement Specifications[/bold]", border_style="magenta")
    console.print(meta_panel)

    # 3. Item Legend Table
    legend_entries = format_items_legend(layout_result.placed_items)
    legend_table = Table(
        title="📂 Position & Role Mapping",
        border_style="blue",
        header_style="bold bright_blue",
    )
    legend_table.add_column("Marker", justify="center", width=8, style="bold")
    legend_table.add_column("Item Name", style="white", min_width=25)
    legend_table.add_column("Role / Geometric Placement", style="dim cyan")
    legend_table.add_column("Target (X, Y)", justify="right", style="green")

    for idx, (sym, name, role) in enumerate(legend_entries):
        pos = layout_result.placed_items[idx].position
        ix, iy = pos.as_int_tuple()
        legend_table.add_row(sym, name, role, f"({ix}, {iy})")

    console.print(legend_table)
