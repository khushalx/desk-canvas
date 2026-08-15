"""Interactive wizard flow for DeskCanvas."""

from __future__ import annotations

import random
from typing import List, Optional
import questionary
from rich.prompt import Confirm, IntPrompt, Prompt

from deskcanvas.cli.display import console, print_banner, print_error, print_info, print_success, print_warning
from deskcanvas.history.manager import record_current_desktop_snapshot
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.layout_engine.dynamic_picker import pick_best_layout, recommend_top_layouts
from deskcanvas.layout_engine.registry import get_layout, list_layouts
from deskcanvas.macos.finder import apply_desktop_positions, get_desktop_items
from deskcanvas.macos.screen import get_desktop_screen_bounds
from deskcanvas.models.types import DesktopItem, FilterMode, LayoutResult, VibeMode
from deskcanvas.preview.summary import display_layout_preview
from deskcanvas.templates.manager import save_layout_preset


def run_interactive_wizard() -> None:
    """Main interactive terminal wizard for designing Desktop layout."""
    console.clear()
    print_banner()

    # Step 1: Scan Desktop
    with console.status("[bold cyan]Scanning macOS Desktop...[/bold cyan]"):
        items = get_desktop_items()
        bounds = get_desktop_screen_bounds()

    folders = [i for i in items if i.is_folder]
    files = [i for i in items if not i.is_folder]

    console.print(
        f"[bold]Detected [cyan]{len(items)} items[/cyan] on your Desktop: "
        f"([green]{len(folders)} folders[/green], [yellow]{len(files)} files[/yellow]).[/bold]\n"
    )

    if not items:
        print_warning("No items found on your Desktop (~/Desktop is empty).")
        return

    # Step 2: Ask filter option
    filter_choice = questionary.select(
        "What would you like to arrange on your Desktop?",
        choices=[
            f"Only folders, ignore loose files ({len(folders)} folders) [Recommended]",
            f"All desktop items ({len(items)} total items)",
            "Select folders manually (choose specific projects)",
            "Custom count (use top N folders)",
        ],
    ).ask()

    if not filter_choice:
        print_info("Arrangement cancelled.")
        return

    target_items: List[DesktopItem] = []

    if "Only folders" in filter_choice:
        if not folders:
            print_warning("No folders found on Desktop. Using all items instead.")
            target_items = items
        else:
            target_items = folders
    elif "All desktop items" in filter_choice:
        target_items = items
    elif "Select folders manually" in filter_choice:
        folder_names = [f.name for f in (folders or items)]
        selected_names = questionary.checkbox(
            "Select the folders you want to include:",
            choices=folder_names,
        ).ask()
        if not selected_names:
            print_warning("No folders selected. Aborting.")
            return
        target_items = [i for i in items if i.name in selected_names]
    elif "Custom count" in filter_choice:
        max_c = len(folders or items)
        count_choice = questionary.text(
            f"How many folders to arrange? (1 - {max_c})",
            default=str(min(12, max_c)),
            validate=lambda val: val.isdigit() and 1 <= int(val) <= max_c,
        ).ask()
        if not count_choice:
            return
        num = int(count_choice)
        target_items = (folders or items)[:num]

    console.print(f"\n[dim]Using {len(target_items)} items for layout composition.[/dim]\n")

    # Step 3: Optional Focus / Highlight folder selection
    highlight_folder: Optional[str] = None
    if len(target_items) >= 2:
        want_highlight = questionary.confirm(
            "Would you like to select an important 'Hero / Focus' folder to anchor in the center/apex?",
            default=True,
        ).ask()

        if want_highlight:
            choices = ["None / Auto-balance"] + [i.name for i in target_items]
            hl_choice = questionary.select(
                "Choose your primary focus folder:",
                choices=choices,
            ).ask()
            if hl_choice and hl_choice != "None / Auto-balance":
                highlight_folder = hl_choice
                for itm in target_items:
                    if itm.name == highlight_folder:
                        itm.is_highlighted = True

    # Step 4: Choose Vibe
    vibe_choice_str = questionary.select(
        "Choose an aesthetic vibe for the layout:",
        choices=[
            VibeMode.PREMIUM.value + " (Polished, clean, high-end design)",
            VibeMode.SPACE.value + " (Cosmic orbit, galaxy curves, starburst)",
            VibeMode.MINIMAL.value + " (Zen spacing, negative space balance)",
            VibeMode.CREATIVE.value + " (Organic spirals, hearts, waves)",
            VibeMode.GEOMETRIC.value + " (Crisp diamond, radial, symmetry)",
            VibeMode.ELEGANT.value + " (Structured symmetry, pyramid harmony)",
        ],
    ).ask()

    if not vibe_choice_str:
        return

    # Map selected vibe string
    selected_vibe = VibeMode.PREMIUM
    for v in VibeMode:
        if v.value in vibe_choice_str:
            selected_vibe = v
            break

    # Step 5: Choose Layout Style Loop
    chosen_layout_id = "auto"

    while True:
        style_choices = [
            "✨ Auto-beautify (Recommended — smart math matching item count)",
            "⭐ Star / Starburst",
            "🪐 Orbit / Solar System",
            "🌀 Spiral / Golden Ratio",
            "💎 Diamond / Rhombus",
            "❤️ Heart / Cardioid",
            "🌊 Wave / Harmonic Stream",
            "🏛️ Pyramid / Triangle",
            "✨ Constellation / Celestial Cluster",
            "⚖️ Symmetrical Clusters",
            "🎯 Center Showcase",
            "📐 Balanced Corners / Framing",
            "☀️ Radial / Geometric Spokes",
            "🌿 Minimal / Zen Composition",
            "🎲 Surprise me",
        ]

        style_pick = questionary.select(
            "Choose a layout style:",
            choices=style_choices,
        ).ask()

        if not style_pick:
            return

        if "Auto-beautify" in style_pick:
            layout_engine = pick_best_layout(len(target_items), selected_vibe)
        elif "Surprise me" in style_pick:
            all_l = list_layouts()
            layout_engine = random.choice(all_l)
        elif "Star" in style_pick:
            layout_engine = get_layout("star")
        elif "Orbit" in style_pick:
            layout_engine = get_layout("orbit")
        elif "Spiral" in style_pick:
            layout_engine = get_layout("spiral")
        elif "Diamond" in style_pick:
            layout_engine = get_layout("diamond")
        elif "Heart" in style_pick:
            layout_engine = get_layout("heart")
        elif "Wave" in style_pick:
            layout_engine = get_layout("wave")
        elif "Pyramid" in style_pick:
            layout_engine = get_layout("pyramid")
        elif "Constellation" in style_pick:
            layout_engine = get_layout("constellation")
        elif "Symmetrical" in style_pick:
            layout_engine = get_layout("symmetry")
        elif "Showcase" in style_pick:
            layout_engine = get_layout("showcase")
        elif "Corners" in style_pick:
            layout_engine = get_layout("corners")
        elif "Radial" in style_pick:
            layout_engine = get_layout("radial")
        elif "Minimal" in style_pick:
            layout_engine = get_layout("minimal")
        else:
            layout_engine = pick_best_layout(len(target_items), selected_vibe)

        if not layout_engine:
            layout_engine = pick_best_layout(len(target_items), selected_vibe)

        # Generate layout result
        hl_list = [highlight_folder] if highlight_folder else []
        layout_result = layout_engine.generate(
            items=target_items,
            bounds=bounds,
            vibe=selected_vibe,
            highlight_names=hl_list,
        )

        # Step 6: Show rich visual preview
        console.clear()
        print_banner()
        display_layout_preview(layout_result, console)

        # Step 7: Confirmation actions
        action = questionary.select(
            "What would you like to do?",
            choices=[
                "[Y] Apply layout to macOS Desktop",
                "[P] Pick another layout style",
                "[V] Change vibe mode",
                "[S] Save this layout as a reusable preset",
                "[C] Cancel without changing Desktop",
            ],
        ).ask()

        if not action or "[C]" in action:
            print_info("Arrangement cancelled. Your Desktop remains unchanged.")
            return

        if "[P]" in action:
            continue

        if "[V]" in action:
            v_choice = questionary.select(
                "Select new vibe mode:",
                choices=[v.value for v in VibeMode],
            ).ask()
            if v_choice:
                for v in VibeMode:
                    if v.value == v_choice:
                        selected_vibe = v
                        break
            continue

        if "[S]" in action:
            preset_name = questionary.text(
                "Enter a name for this layout preset:",
                default=f"{layout_engine.metadata.id}_custom",
            ).ask()
            if preset_name:
                save_layout_preset(
                    name=preset_name,
                    layout_id=layout_engine.metadata.id,
                    vibe=selected_vibe.value,
                    highlights=hl_list,
                    description=f"{layout_engine.metadata.name} layout with {selected_vibe.value} vibe",
                )
                print_success(f"Preset '{preset_name}' saved! You can apply it later with 'deskcanvas apply-layout {preset_name}'.")

            if not questionary.confirm("Apply layout to Desktop now?", default=True).ask():
                return

        if "[Y]" in action or "[S]" in action:
            # Apply to macOS Desktop!
            with console.status("[bold green]Saving undo snapshot & arranging macOS Desktop icons...[/bold green]"):
                # 1. Record snapshot of current desktop positions before modifying
                record_current_desktop_snapshot(
                    items=items,
                    layout_name=layout_engine.metadata.id,
                    note=f"Before applying {layout_engine.metadata.name} ({layout_result.total_items} items)",
                )

                # 2. Build target positions dict
                target_positions = {}
                for placed in layout_result.placed_items:
                    target_positions[placed.item.name] = placed.position.as_int_tuple()

                # 3. Apply via Finder AppleScript
                success = apply_desktop_positions(target_positions)

            if success:
                console.print(
                    f"\n[bold green]🎉 SUCCESS![/bold green] Your Desktop has been arranged into [bold cyan]{layout_engine.metadata.name}[/bold cyan]!\n"
                    f"[dim]To restore original layout at any time, run:[/dim] [bold yellow]deskcanvas undo[/bold yellow]\n"
                )
            else:
                print_error("Failed to position some icons on macOS Desktop. Check Finder automation permissions.")
            return
