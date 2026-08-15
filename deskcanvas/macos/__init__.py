"""macOS integration package exports."""

from deskcanvas.macos.finder import apply_desktop_positions, get_desktop_items
from deskcanvas.macos.permissions import check_finder_automation_permission
from deskcanvas.macos.screen import get_desktop_screen_bounds

__all__ = [
    "apply_desktop_positions",
    "check_finder_automation_permission",
    "get_desktop_items",
    "get_desktop_screen_bounds",
]
