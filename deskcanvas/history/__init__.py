"""History package exports."""

from deskcanvas.history.manager import (
    get_latest_snapshot,
    get_snapshot_by_id,
    list_snapshots,
    record_current_desktop_snapshot,
    save_snapshot,
)
from deskcanvas.history.undo import restore_snapshot_by_id, undo_last_layout

__all__ = [
    "get_latest_snapshot",
    "get_snapshot_by_id",
    "list_snapshots",
    "record_current_desktop_snapshot",
    "restore_snapshot_by_id",
    "save_snapshot",
    "undo_last_layout",
]
