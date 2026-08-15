"""Main Typer CLI application for DeskCanvas."""

from __future__ import annotations

from typing import List, Optional
import typer
from rich.table import Table

from deskcanvas.cli.display import (
    console,
    print_banner,
    print_error,
    print_info,
    print_success,
    print_warning,
)
from deskcanvas.cli.interactive import run_interactive_wizard
from deskcanvas.history.manager import list_snapshots, record_current_desktop_snapshot
from deskcanvas.history.undo import restore_snapshot_by_id, undo_last_layout
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.layout_engine.dynamic_picker import pick_best_layout
from deskcanvas.layout_engine.registry import get_layout, get_layouts_by_category, list_layouts
from deskcanvas.macos.finder import apply_desktop_positions, get_desktop_items
from deskcanvas.macos.permissions import check_finder_automation_permission
from deskcanvas.macos.screen import get_desktop_screen_bounds
from deskcanvas.models.types import DesktopItem, VibeMode
from deskcanvas.preview.summary import display_layout_preview
from deskcanvas.templates.manager import (
    delete_layout_preset,
    get_layout_preset,
    list_layout_presets,
    save_layout_preset,
)

app = typer.Typer(
    name="deskcanvas",
    help="✨ DeskCanvas — Aesthetic macOS Desktop Folder & Icon Layout Designer",
    no_args_is_help=False,
)


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """
    DeskCanvas — Arrange your macOS Desktop into intentional visual shapes & layouts.
    If run with no arguments, launches the interactive layout designer wizard.
    """
    if ctx.invoked_subcommand is None:
        run_interactive_wizard()


@app.command(name="interactive", help="Launch the interactive layout wizard.")
def interactive_cmd():
    """Launches the interactive layout wizard."""
    run_interactive_wizard()


@app.command(name="list-layouts", help="List all available shape and aesthetic layout designs.")
def list_layouts_cmd():
    """Lists all available layout engines, categorized with recommended item ranges."""
    print_banner()
    categories = get_layouts_by_category()

    for category, layout_list in categories.items():
        table = Table(
            title=f"🎨 {category} Layouts",
            border_style="bright_blue" if category == "Shape" else "magenta",
            header_style="bold cyan",
        )
        table.add_column("ID / Command", style="bold green", width=16)
        table.add_column("Layout Name", style="bold white", width=26)
        table.add_column("Best For (Count)", justify="center", width=18, style="yellow")
        table.add_column("Description", style="dim white")

        for layout in layout_list:
            meta = layout.metadata
            rec_range = f"{meta.recommended_min} - {meta.recommended_max} items"
            table.add_row(meta.id, meta.name, rec_range, meta.description)

        console.print(table)
        console.print()


@app.command(name="preview", help="Preview a layout blueprint in the terminal without changing Desktop.")
def preview_cmd(
    layout_name: str = typer.Argument("auto", help="Layout style (e.g. star, orbit, spiral, diamond, showcase, auto)"),
    vibe: str = typer.Option("premium", "--vibe", "-v", help="Vibe mode (premium, space, minimal, creative, geometric, elegant)"),
    folders_only: bool = typer.Option(True, "--folders-only/--all", help="Only arrange folders or include files"),
    highlight: Optional[str] = typer.Option(None, "--highlight", "-h", help="Important hero folder name to center/anchor"),
    count: Optional[int] = typer.Option(None, "--count", "-c", help="Limit number of items to arrange"),
):
    """Generates an authentic 2D ASCII preview and metrics for a layout style."""
    print_banner()
    items = get_desktop_items()
    if folders_only:
        items = [i for i in items if i.is_folder] or items

    if count and count > 0:
        items = items[:count]

    if not items:
        print_warning("No Desktop items found to preview.")
        return

    # Parse vibe
    vibe_mode = VibeMode.PREMIUM
    for v in VibeMode:
        if vibe.lower() in v.name.lower() or vibe.lower() in v.value.lower():
            vibe_mode = v
            break

    if layout_name.lower() == "auto":
        layout_engine = pick_best_layout(len(items), vibe_mode)
    else:
        layout_engine = get_layout(layout_name)
        if not layout_engine:
            print_error(f"Unknown layout '{layout_name}'. Run 'deskcanvas list-layouts' to see options.")
            return

    bounds = get_desktop_screen_bounds()
    hl_list = [highlight] if highlight else []
    result = layout_engine.generate(items=items, bounds=bounds, vibe=vibe_mode, highlight_names=hl_list)

    display_layout_preview(result, console)
    console.print(
        f"\n[bold dim]To apply this layout to your Desktop, run:[/bold dim]\n"
        f"  [bold green]deskcanvas arrange {layout_engine.metadata.id} --vibe {vibe_mode.name.lower()}"
        + (f" --highlight '{highlight}'" if highlight else "")
        + f"[/bold green]\n"
    )


@app.command(name="arrange", help="Arrange macOS Desktop icons in the specified layout.")
def arrange_cmd(
    layout_name: str = typer.Argument("auto", help="Layout style (e.g. star, orbit, spiral, diamond, showcase, auto)"),
    vibe: str = typer.Option("premium", "--vibe", "-v", help="Vibe mode (premium, space, minimal, creative, geometric, elegant)"),
    folders_only: bool = typer.Option(True, "--folders-only/--all", help="Only arrange folders or include files"),
    highlight: Optional[str] = typer.Option(None, "--highlight", "-h", help="Important hero folder name to center/anchor"),
    count: Optional[int] = typer.Option(None, "--count", "-c", help="Limit number of items to arrange"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Preview only without modifying desktop"),
):
    """Positions desktop icons into the chosen aesthetic layout."""
    items = get_desktop_items()
    all_desktop_items = list(items)

    if folders_only:
        items = [i for i in items if i.is_folder] or items

    if count and count > 0:
        items = items[:count]

    if not items:
        print_warning("No Desktop items found to arrange.")
        return

    # Parse vibe
    vibe_mode = VibeMode.PREMIUM
    for v in VibeMode:
        if vibe.lower() in v.name.lower() or vibe.lower() in v.value.lower():
            vibe_mode = v
            break

    if layout_name.lower() == "auto":
        layout_engine = pick_best_layout(len(items), vibe_mode)
    else:
        layout_engine = get_layout(layout_name)
        if not layout_engine:
            print_error(f"Unknown layout '{layout_name}'. Run 'deskcanvas list-layouts' to see options.")
            return

    bounds = get_desktop_screen_bounds()
    hl_list = [highlight] if highlight else []
    result = layout_engine.generate(items=items, bounds=bounds, vibe=vibe_mode, highlight_names=hl_list)

    if dry_run:
        display_layout_preview(result, console)
        print_info("Dry run complete — no desktop changes were made.")
        return

    # 1. Snapshot previous state
    record_current_desktop_snapshot(
        items=all_desktop_items,
        layout_name=layout_engine.metadata.id,
        note=f"Before arrange {layout_engine.metadata.name}",
    )

    # 2. Position target mapping
    target_positions = {}
    for placed in result.placed_items:
        target_positions[placed.item.name] = placed.position.as_int_tuple()

    # 3. Apply via Finder
    success = apply_desktop_positions(target_positions)

    if success:
        print_success(
            f"Arranged {result.total_items} items in [bold cyan]{layout_engine.metadata.name}[/bold cyan] ({vibe_mode.value})!"
        )
        console.print("[dim]Run [bold yellow]deskcanvas undo[/bold yellow] if you wish to restore previous positions.[/dim]")
    else:
        print_error("Failed to move icons in Finder. Check Automation permissions in System Settings.")


@app.command(name="undo", help="Revert Desktop icons to previous layout snapshot.")
def undo_cmd():
    """Reverts Desktop icon positions to the immediately preceding snapshot."""
    with console.status("[bold cyan]Reverting Desktop to previous snapshot...[/bold cyan]"):
        success, message = undo_last_layout()

    if success:
        print_success(message)
    else:
        print_error(message)


@app.command(name="restore", help="Restore Desktop layout from a specific snapshot ID.")
def restore_cmd(
    snapshot_id: str = typer.Argument(..., help="Snapshot ID (run 'deskcanvas history' to view IDs)"),
):
    """Restores desktop layout from an explicit snapshot ID."""
    with console.status(f"[bold cyan]Restoring snapshot {snapshot_id}...[/bold cyan]"):
        success, message = restore_snapshot_by_id(snapshot_id)

    if success:
        print_success(message)
    else:
        print_error(message)


@app.command(name="history", help="List layout snapshot history.")
def history_cmd(limit: int = typer.Option(15, "--limit", "-n", help="Number of snapshots to display")):
    """Lists saved snapshot history."""
    snapshots = list_snapshots(limit=limit)
    if not snapshots:
        print_info("No layout snapshots recorded yet.")
        return

    table = Table(title="📜 Desktop Layout History", border_style="cyan", header_style="bold bright_blue")
    table.add_column("Snapshot ID", style="bold green")
    table.add_column("Timestamp", style="white")
    table.add_column("Layout", style="yellow")
    table.add_column("Items Count", justify="right", style="cyan")
    table.add_column("Note", style="dim")

    for snap in snapshots:
        table.add_row(snap.id, snap.timestamp, snap.layout_name, str(snap.item_count), snap.note)

    console.print(table)
    console.print("\n[dim]To restore any snapshot, run: [bold yellow]deskcanvas restore <SNAPSHOT_ID>[/bold yellow][/dim]")


@app.command(name="save-layout", help="Save a layout configuration preset.")
def save_layout_cmd(
    name: str = typer.Argument(..., help="Name for the preset"),
    layout_name: str = typer.Option("star", "--layout", "-l", help="Layout style ID"),
    vibe: str = typer.Option("premium", "--vibe", "-v", help="Vibe mode"),
    highlight: Optional[str] = typer.Option(None, "--highlight", "-h", help="Focus hero folder"),
):
    """Saves a named layout preset for easy reuse."""
    hl_list = [highlight] if highlight else []
    preset = save_layout_preset(
        name=name,
        layout_id=layout_name,
        vibe=vibe,
        highlights=hl_list,
        description=f"Preset {name} ({layout_name}, {vibe})",
    )
    print_success(f"Layout preset '[bold cyan]{name}[/bold cyan]' saved successfully!")


@app.command(name="apply-layout", help="Apply a saved layout preset.")
def apply_layout_cmd(name: str = typer.Argument(..., help="Name of saved preset")):
    """Applies a previously saved layout preset."""
    preset = get_layout_preset(name)
    if not preset:
        print_error(f"Preset '{name}' not found. Run 'deskcanvas list-presets' to view saved presets.")
        return

    layout_id = preset.get("layout_id", "auto")
    vibe = preset.get("vibe", "premium")
    highlights = preset.get("highlights", [])
    hl = highlights[0] if highlights else None

    print_info(f"Applying saved preset '{name}' (Layout: {layout_id}, Vibe: {vibe})...")
    arrange_cmd(layout_name=layout_id, vibe=vibe, folders_only=True, highlight=hl, count=None, dry_run=False)


@app.command(name="list-presets", help="List all saved layout presets.")
def list_presets_cmd():
    """Lists all user-saved layout presets."""
    presets = list_layout_presets()
    if not presets:
        print_info("No saved presets found. Save one with 'deskcanvas save-layout <NAME>'.")
        return

    table = Table(title="💾 Saved Layout Presets", border_style="green", header_style="bold green")
    table.add_column("Preset Name", style="bold cyan")
    table.add_column("Layout Style", style="yellow")
    table.add_column("Vibe", style="magenta")
    table.add_column("Hero Highlight", style="gold1")
    table.add_column("Created At", style="dim")

    for p in presets:
        hls = ", ".join(p.get("highlights", [])) or "None"
        table.add_row(p.get("name"), p.get("layout_id"), p.get("vibe"), hls, p.get("created_at", ""))

    console.print(table)


@app.command(name="doctor", help="Inspect macOS environment, Finder permissions, and screen bounds.")
def doctor_cmd():
    """Diagnoses environment, AppleScript automation permissions, and desktop stats."""
    print_banner()
    console.print("[bold]Diagnosing DeskCanvas macOS environment...[/bold]\n")

    # 1. Check permissions
    granted, perm_msg = check_finder_automation_permission()
    if granted:
        print_success(f"macOS Finder Automation: {perm_msg}")
    else:
        print_error(f"macOS Finder Automation: {perm_msg}")

    # 2. Check Screen bounds
    bounds = get_desktop_screen_bounds()
    safe = bounds.safe_area()
    print_success(f"Primary Display Bounds: {bounds.width} x {bounds.height} px (Safe Area: {safe.width} x {safe.height} px)")

    # 3. Check Desktop scan
    items = get_desktop_items()
    folders = [i for i in items if i.is_folder]
    files = [i for i in items if not i.is_folder]
    print_success(f"Desktop Items: {len(items)} total ({len(folders)} folders, {len(files)} files)")

    # 4. Registered layouts
    layouts = list_layouts()
    print_success(f"Layout Engines Registered: {len(layouts)} unique layouts ready")
