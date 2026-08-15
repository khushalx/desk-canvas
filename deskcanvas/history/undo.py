"""Undo and Restore execution logic."""

from __future__ import annotations

from typing import Optional, Tuple
from deskcanvas.history.manager import get_latest_snapshot, get_snapshot_by_id, list_snapshots
from deskcanvas.macos.finder import apply_desktop_positions


def undo_last_layout() -> Tuple[bool, str]:
    """
    Restores the Desktop icon positions to the snapshot recorded before the last layout.
    """
    snapshots = list_snapshots(limit=5)
    if not snapshots:
        return False, "No previous layout snapshots found in history."

    target_snap = snapshots[0]
    if not target_snap.positions:
        return False, f"Snapshot '{target_snap.id}' does not contain valid icon positions."

    success = apply_desktop_positions(target_snap.positions)
    if success:
        return (
            True,
            f"Successfully reverted desktop to snapshot '{target_snap.id}' "
            f"({target_snap.item_count} items restored, originally created at {target_snap.timestamp}).",
        )
    else:
        return False, f"Failed to restore desktop positions via Finder AppleScript."


def restore_snapshot_by_id(snapshot_id: str) -> Tuple[bool, str]:
    """
    Restores a specific historical snapshot by its ID.
    """
    snap = get_snapshot_by_id(snapshot_id)
    if not snap:
        return False, f"Snapshot with ID matching '{snapshot_id}' was not found."

    if not snap.positions:
        return False, f"Snapshot '{snap.id}' does not have stored coordinates."

    success = apply_desktop_positions(snap.positions)
    if success:
        return (
            True,
            f"Successfully restored snapshot '{snap.id}' "
            f"({snap.item_count} items from {snap.timestamp} - Layout: {snap.layout_name}).",
        )
    else:
        return False, f"Failed to apply positions for snapshot '{snap.id}' via Finder."
