"""Unit tests for snapshot history and saved templates."""

import os
from pathlib import Path
import tempfile
import pytest
from deskcanvas.models.types import Snapshot
from deskcanvas.history.manager import (
    get_latest_snapshot,
    get_snapshot_by_id,
    list_snapshots,
    save_snapshot,
)
from deskcanvas.templates.manager import (
    delete_layout_preset,
    get_layout_preset,
    list_layout_presets,
    save_layout_preset,
)


@pytest.fixture(autouse=True)
def temporary_deskcanvas_home(monkeypatch, tmp_path):
    """Overrides HOME directory for isolated history and templates tests."""
    monkeypatch.setattr(Path, "home", lambda: tmp_path)


def test_history_snapshot_lifecycle():
    snap1 = Snapshot(
        id="snap_001",
        timestamp="2026-08-15 10:00:00",
        layout_name="star",
        item_count=5,
        positions={"A": (100, 200), "B": (300, 400)},
        note="Initial test snapshot",
    )

    save_snapshot(snap1)
    snaps = list_snapshots()
    assert len(snaps) == 1
    assert snaps[0].id == "snap_001"
    assert snaps[0].positions["A"] == (100, 200)

    found = get_snapshot_by_id("snap_001")
    assert found is not None
    assert found.layout_name == "star"

    latest = get_latest_snapshot()
    assert latest is not None
    assert latest.id == "snap_001"


def test_saved_layout_preset_lifecycle():
    saved = save_layout_preset(
        name="space_star_hero",
        layout_id="star",
        vibe="Space / Galaxy",
        highlights=["Astroboat"],
        description="My favourite cosmic star layout",
    )
    assert saved["name"] == "space_star_hero"

    fetched = get_layout_preset("space_star_hero")
    assert fetched is not None
    assert fetched["layout_id"] == "star"
    assert fetched["highlights"] == ["Astroboat"]

    all_presets = list_layout_presets()
    assert len(all_presets) == 1

    deleted = delete_layout_preset("space_star_hero")
    assert deleted is True
    assert get_layout_preset("space_star_hero") is None
