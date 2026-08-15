"""Unit tests for ASCII terminal preview and legend formatting."""

import pytest
from deskcanvas.layout_engine.registry import get_layout
from deskcanvas.models.types import DesktopItem, ScreenBounds, VibeMode
from deskcanvas.preview.ascii_canvas import format_items_legend, render_ascii_canvas


def test_ascii_canvas_rendering():
    star = get_layout("star")
    assert star is not None

    items = [
        DesktopItem(name="Astroboat", kind="Folder", path="/test/Astroboat", is_folder=True, is_highlighted=True),
        DesktopItem(name="LaunchLab", kind="Folder", path="/test/LaunchLab", is_folder=True),
        DesktopItem(name="Personal", kind="Folder", path="/test/Personal", is_folder=True),
        DesktopItem(name="Docs", kind="Folder", path="/test/Docs", is_folder=True),
        DesktopItem(name="Projects", kind="Folder", path="/test/Projects", is_folder=True),
    ]

    bounds = ScreenBounds(left=0, top=0, right=1920, bottom=1080)
    result = star.generate(items=items, bounds=bounds, vibe=VibeMode.SPACE, highlight_names=["Astroboat"])

    ascii_out = render_ascii_canvas(result, width=60, height=16)
    assert "macOS Desktop" in ascii_out
    assert "Dock" in ascii_out
    assert "★1" in ascii_out or "★" in ascii_out

    legend = format_items_legend(result.placed_items)
    assert len(legend) == 5
    assert "Astroboat" in legend[0][1]
