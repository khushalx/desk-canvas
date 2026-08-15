"""macOS permissions and diagnostic checks for Finder automation."""

from __future__ import annotations

import subprocess
from typing import Tuple


def check_finder_automation_permission() -> Tuple[bool, str]:
    """
    Checks whether the current terminal/process has permission to automate Finder.
    Returns (is_granted, diagnostic_message).
    """
    test_script = 'tell application "Finder" to get name'
    try:
        res = subprocess.run(
            ["osascript", "-e", test_script],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if res.returncode == 0:
            return True, "Finder automation permission is active and verified."
        else:
            err = res.stderr.strip()
            if "-1743" in err or "Not authorized" in err:
                return (
                    False,
                    "macOS blocked Apple Events automation. Please go to:\n"
                    "  System Settings -> Privacy & Security -> Automation\n"
                    "and enable Finder access for your Terminal / IDE.",
                )
            return False, f"Finder AppleScript error: {err}"
    except Exception as e:
        return False, f"Failed to test AppleScript execution: {e}"
