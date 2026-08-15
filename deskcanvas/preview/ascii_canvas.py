"""2D ASCII and Unicode Terminal Desktop Canvas preview renderer."""

from __future__ import annotations

import math
from typing import List, Tuple
from deskcanvas.models.types import LayoutResult, PlacedItem


def render_ascii_canvas(
    layout_result: LayoutResult,
    width: int = 68,
    height: int = 20,
) -> str:
    """
    Renders a 2D mini-desktop ASCII/Unicode map showing icon locations,
    spatial shape geometry, and item index markers.
    """
    if not layout_result.placed_items:
        return "  (Empty Desktop — No items to render)"

    # Internal canvas buffer (2D grid of characters)
    grid = [[" " for _ in range(width)] for _ in range(height)]

    # Draw border representing macOS screen
    for x in range(width):
        grid[0][x] = "─"
        grid[height - 1][x] = "─"
    for y in range(height):
        grid[y][0] = "│"
        grid[y][width - 1] = "│"

    grid[0][0] = "┌"
    grid[0][width - 1] = "┐"
    grid[height - 1][0] = "└"
    grid[height - 1][width - 1] = "┘"

    # Title in top border
    title = f" macOS Desktop ({layout_result.layout_name}) "
    start_tx = max(2, (width - len(title)) // 2)
    for i, ch in enumerate(title):
        if start_tx + i < width - 1:
            grid[0][start_tx + i] = ch

    # Bottom Dock indicator
    dock_label = " [Dock] "
    start_dx = (width - len(dock_label)) // 2
    for i, ch in enumerate(dock_label):
        if start_dx + i < width - 1:
            grid[height - 1][start_dx + i] = ch

    bounds = layout_result.screen_bounds
    placed_items = layout_result.placed_items

    # Compute bounding box of actual placed items to scale into grid
    xs = [p.position.x for p in placed_items]
    ys = [p.position.y for p in placed_items]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    span_x = max(1.0, max_x - min_x)
    span_y = max(1.0, max_y - min_y)

    # Plot each item into the grid
    # Inner usable grid area
    grid_w = width - 6
    grid_h = height - 4

    occupied = set()

    for idx, placed in enumerate(placed_items, start=1):
        # Normalize to [0, 1] then map to grid
        if span_x > 0:
            norm_x = (placed.position.x - min_x) / span_x
        else:
            norm_x = 0.5

        if span_y > 0:
            norm_y = (placed.position.y - min_y) / span_y
        else:
            norm_y = 0.5

        gx = 3 + int(round(norm_x * grid_w))
        gy = 2 + int(round(norm_y * grid_h))

        # Clamp inside border
        gx = max(2, min(width - 4, gx))
        gy = max(1, min(height - 2, gy))

        # Avoid exact collision in terminal text grid
        while (gx, gy) in occupied and gx < width - 4:
            gx += 1

        occupied.add((gx, gy))

        # Marker symbol: ★ for anchor / highlighted hero, ● or index for regular
        is_anchor = placed.role in ("center_anchor", "hero_focus", "apex", "central_sun") or placed.item.is_highlighted
        marker = f"★{idx}" if is_anchor else f"●{idx}"

        for ch_idx, ch in enumerate(marker):
            if gx + ch_idx < width - 1:
                grid[gy][gx + ch_idx] = ch

    lines = ["".join(row) for row in grid]
    return "\n".join(lines)


def format_items_legend(placed_items: List[PlacedItem], cols: int = 2) -> List[Tuple[str, str, str]]:
    """
    Formats the item list into structured legend entries (marker, name, role).
    """
    legend_entries = []
    for idx, placed in enumerate(placed_items, start=1):
        is_anchor = placed.role in ("center_anchor", "hero_focus", "apex", "central_sun") or placed.item.is_highlighted
        symbol = f"★ {idx}" if is_anchor else f"● {idx}"
        folder_flag = "📁" if placed.item.is_folder else "📄"
        display_name = f"{folder_flag} {placed.item.name}"
        legend_entries.append((symbol, display_name, placed.role))
    return legend_entries
