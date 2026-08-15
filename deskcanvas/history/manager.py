"""Snapshot and history state management."""

from __future__ import annotations

from datetime import datetime
import json
import os
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import uuid
from deskcanvas.models.types import DesktopItem, Snapshot


def get_history_file_path() -> Path:
    """Returns path to history storage ~/.deskcanvas/history.json."""
    config_dir = Path.home() / ".deskcanvas"
    config_dir.mkdir(parents=True, exist_ok=True)
    return config_dir / "history.json"


def record_current_desktop_snapshot(
    items: List[DesktopItem],
    layout_name: str = "custom",
    note: str = "",
) -> Snapshot:
    """Captures current positions of desktop items and writes a new snapshot."""
    snap_id = f"snap_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:4]}"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    positions: Dict[str, Tuple[int, int]] = {}
    for item in items:
        if item.has_position:
            positions[item.name] = (item.x, item.y)

    snapshot = Snapshot(
        id=snap_id,
        timestamp=timestamp,
        layout_name=layout_name,
        item_count=len(positions),
        positions=positions,
        note=note,
    )

    save_snapshot(snapshot)
    return snapshot


def save_snapshot(snapshot: Snapshot, max_history: int = 50) -> None:
    """Appends a snapshot to the history store."""
    path = get_history_file_path()
    history: List[Dict] = []
    if path.exists():
        try:
            with open(path, "r", encoding="utf-8") as f:
                history = json.load(f)
        except Exception:
            history = []

    history.append(snapshot.to_dict())

    # Keep only the last `max_history` entries
    if len(history) > max_history:
        history = history[-max_history:]

    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


def list_snapshots(limit: int = 20) -> List[Snapshot]:
    """Returns a list of saved snapshots, most recent first."""
    path = get_history_file_path()
    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            snapshots = [Snapshot.from_dict(d) for d in data]
            return list(reversed(snapshots))[:limit]
    except Exception:
        return []


def get_latest_snapshot() -> Optional[Snapshot]:
    """Retrieves the most recent snapshot."""
    snaps = list_snapshots(limit=1)
    return snaps[0] if snaps else None


def get_snapshot_by_id(snapshot_id: str) -> Optional[Snapshot]:
    """Finds a snapshot by full or partial ID."""
    norm = snapshot_id.strip().lower()
    for snap in list_snapshots(limit=100):
        if snap.id.lower() == norm or snap.id.lower().startswith(norm):
            return snap
    return None
