"""Saved layout presets and template manager."""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
from typing import Any, Dict, List, Optional


def get_templates_file_path() -> Path:
    """Returns path to saved presets ~/.deskcanvas/saved_layouts.json."""
    config_dir = Path.home() / ".deskcanvas"
    config_dir.mkdir(parents=True, exist_ok=True)
    return config_dir / "saved_layouts.json"


def save_layout_preset(
    name: str,
    layout_id: str,
    vibe: str,
    highlights: Optional[List[str]] = None,
    filter_mode: str = "folders_only",
    description: str = "",
) -> Dict[str, Any]:
    """Saves a reusable layout preset configuration."""
    path = get_templates_file_path()
    presets: Dict[str, Any] = {}
    if path.exists():
        try:
            with open(path, "r", encoding="utf-8") as f:
                presets = json.load(f)
        except Exception:
            presets = {}

    preset_data = {
        "name": name,
        "layout_id": layout_id,
        "vibe": vibe,
        "highlights": highlights or [],
        "filter_mode": filter_mode,
        "description": description,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    presets[name.lower()] = preset_data

    with open(path, "w", encoding="utf-8") as f:
        json.dump(presets, f, indent=2)

    return preset_data


def get_layout_preset(name: str) -> Optional[Dict[str, Any]]:
    """Retrieves a saved layout preset by name."""
    path = get_templates_file_path()
    if not path.exists():
        return None

    try:
        with open(path, "r", encoding="utf-8") as f:
            presets = json.load(f)
            return presets.get(name.lower())
    except Exception:
        return None


def list_layout_presets() -> List[Dict[str, Any]]:
    """Returns all saved presets."""
    path = get_templates_file_path()
    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            presets = json.load(f)
            return list(presets.values())
    except Exception:
        return []


def delete_layout_preset(name: str) -> bool:
    """Deletes a saved preset by name."""
    path = get_templates_file_path()
    if not path.exists():
        return False

    try:
        with open(path, "r", encoding="utf-8") as f:
            presets = json.load(f)
        if name.lower() in presets:
            del presets[name.lower()]
            with open(path, "w", encoding="utf-8") as f:
                json.dump(presets, f, indent=2)
            return True
        return False
    except Exception:
        return False
