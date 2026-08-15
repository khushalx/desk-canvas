"""macOS screen resolution and display safe area bounds detector."""

from __future__ import annotations

import subprocess
from deskcanvas.models.types import ScreenBounds


def get_desktop_screen_bounds() -> ScreenBounds:
    """
    Detects the primary desktop screen bounds via AppleScript Finder query.
    Falls back to safe default dimensions (1710x1107 or 1920x1080) if unavailable.
    """
    script = 'tell application "Finder" to get bounds of window of desktop'
    try:
        result = subprocess.run(
            ["osascript", "-e", script],
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
        )
        output = result.stdout.strip()
        parts = [int(p.strip()) for p in output.split(",") if p.strip()]
        if len(parts) >= 4:
            left, top, right, bottom = parts[0], parts[1], parts[2], parts[3]
            return ScreenBounds(left=left, top=top, right=right, bottom=bottom)
    except Exception:
        pass

    # Fallback to standard Retina MacBook / 1080p display
    return ScreenBounds(left=0, top=0, right=1710, bottom=1107)
