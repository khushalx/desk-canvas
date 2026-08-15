"""macOS Finder automation for scanning and positioning Desktop items."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
from typing import Dict, List, Optional, Tuple
from deskcanvas.models.types import DesktopItem, Point


def escape_applescript_string(s: str) -> str:
    """Escapes special characters in string for safe embedding in AppleScript."""
    return s.replace('\\', '\\\\').replace('"', '\\"')


def get_desktop_items() -> List[DesktopItem]:
    """
    Scans ~/Desktop and queries Finder for item types and coordinate positions.
    Combines filesystem scanning with Finder coordinates for 100% accuracy.
    """
    desktop_path = Path.home() / "Desktop"
    if not desktop_path.exists():
        return []

    # Query Finder for every item on the desktop and its position
    script = """
    tell application "Finder"
        set itemList to every item of desktop
        set outList to ""
        repeat with itm in itemList
            set itmName to name of itm
            set itmPos to position of itm
            set itmKind to kind of itm
            set itmClass to (class of itm) as text
            set posX to item 1 of itmPos
            set posY to item 2 of itmPos
            set outList to outList & itmName & tab & itmClass & tab & itmKind & tab & posX & tab & posY & linefeed
        end repeat
        return outList
    end tell
    """

    finder_positions: Dict[str, Tuple[str, str, int, int]] = {}
    try:
        res = subprocess.run(
            ["osascript", "-e", script],
            capture_output=True,
            text=True,
            timeout=10,
            check=True,
        )
        for line in res.stdout.strip().splitlines():
            parts = line.split("\t")
            if len(parts) >= 5:
                name, cls_name, kind, sx, sy = parts[0], parts[1], parts[2], parts[3], parts[4]
                try:
                    px = int(float(sx))
                    py = int(float(sy))
                except ValueError:
                    px, py = -1, -1
                finder_positions[name] = (cls_name, kind, px, py)
    except Exception:
        # If AppleScript fails, fallback to local directory scan
        pass

    desktop_items: List[DesktopItem] = []
    try:
        for entry in os.scandir(desktop_path):
            # Ignore hidden files like .DS_Store or localized
            if entry.name.startswith("."):
                continue

            name = entry.name
            is_dir = entry.is_dir(follow_symlinks=False)
            path_str = str(entry.path)

            if name in finder_positions:
                cls_name, kind, px, py = finder_positions[name]
                is_folder = (cls_name.lower() == "folder") or is_dir
            else:
                is_folder = is_dir
                kind = "Folder" if is_folder else "File"
                px, py = -1, -1

            desktop_items.append(
                DesktopItem(
                    name=name,
                    kind=kind,
                    path=path_str,
                    x=px,
                    y=py,
                    is_folder=is_folder,
                )
            )
    except Exception:
        pass

    return desktop_items


def apply_desktop_positions(positions: Dict[str, Tuple[int, int]]) -> bool:
    """
    Applies target (x, y) coordinates to macOS Desktop icons in Finder.
    Ensures 'not arranged' view mode is set so icons are free to move
    to custom coordinate locations on the wallpaper surface, and flushes
    the desktop window UI cache.
    """
    if not positions:
        return True

    statements = [
        '-- Ensure Desktop icon arrangement is set to freeform (not auto-sorted/grid snapped)',
        'try',
        '    tell icon view options of window of desktop',
        '        set arrangement to not arranged',
        '    end tell',
        'end try',
    ]

    for name, (x, y) in positions.items():
        escaped_name = escape_applescript_string(name)
        statements.append(
            f'try\n'
            f'    set position of item "{escaped_name}" of desktop to {{{x}, {y}}}\n'
            f'    set desktop position of item "{escaped_name}" of desktop to {{{x}, {y}}}\n'
            f'    update item "{escaped_name}" of desktop\n'
            f'end try'
        )

    # Force Finder desktop refresh
    statements.append(
        'try\n'
        '    update every item of desktop\n'
        'end try'
    )

    full_script = f"""
    tell application "Finder"
        {os.linesep.join(statements)}
    end tell
    """

    try:
        subprocess.run(
            ["osascript", "-e", full_script],
            capture_output=True,
            text=True,
            timeout=15,
            check=True,
        )
        return True
    except Exception as e:
        print(f"Error applying positions to Finder: {e}")
        return False
