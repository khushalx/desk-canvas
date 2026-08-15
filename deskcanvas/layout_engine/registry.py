"""Central registry for all DeskCanvas layouts."""

from __future__ import annotations

from typing import Dict, List, Optional
from deskcanvas.layout_engine.aesthetics.corners import CornersLayout
from deskcanvas.layout_engine.aesthetics.minimal import MinimalLayout
from deskcanvas.layout_engine.aesthetics.radial import RadialLayout
from deskcanvas.layout_engine.aesthetics.showcase import ShowcaseLayout
from deskcanvas.layout_engine.aesthetics.symmetry import SymmetryLayout
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.layout_engine.shapes.circle import CircleLayout
from deskcanvas.layout_engine.shapes.constellation import ConstellationLayout
from deskcanvas.layout_engine.shapes.diamond import DiamondLayout
from deskcanvas.layout_engine.shapes.heart import HeartLayout
from deskcanvas.layout_engine.shapes.orbit import OrbitLayout
from deskcanvas.layout_engine.shapes.pyramid import PyramidLayout
from deskcanvas.layout_engine.shapes.spiral import SpiralLayout
from deskcanvas.layout_engine.shapes.star import StarLayout
from deskcanvas.layout_engine.shapes.wave import WaveLayout
from deskcanvas.models.types import VibeMode


_LAYOUT_CLASSES = [
    # Shape-based layouts
    StarLayout,
    CircleLayout,
    SpiralLayout,
    OrbitLayout,
    DiamondLayout,
    HeartLayout,
    WaveLayout,
    PyramidLayout,
    ConstellationLayout,
    # Aesthetic & structured compositions
    SymmetryLayout,
    ShowcaseLayout,
    CornersLayout,
    RadialLayout,
    MinimalLayout,
]

_LAYOUT_INSTANCES: Dict[str, BaseLayout] = {
    cls().metadata.id: cls() for cls in _LAYOUT_CLASSES
}


def get_layout(layout_id: str) -> Optional[BaseLayout]:
    """Retrieves a layout by its unique ID (case-insensitive)."""
    norm = layout_id.strip().lower()
    return _LAYOUT_INSTANCES.get(norm)


def list_layouts() -> List[BaseLayout]:
    """Returns a list of all registered layout generators."""
    return list(_LAYOUT_INSTANCES.values())


def get_layouts_by_vibe(vibe: VibeMode) -> List[BaseLayout]:
    """Filters layouts that match a given aesthetic vibe."""
    return [l for l in _LAYOUT_INSTANCES.values() if vibe in l.metadata.vibes]


def get_layouts_by_category() -> Dict[str, List[BaseLayout]]:
    """Groups layouts by category (Shape vs Aesthetic)."""
    groups: Dict[str, List[BaseLayout]] = {}
    for layout in _LAYOUT_INSTANCES.values():
        cat = layout.metadata.category
        groups.setdefault(cat, []).append(layout)
    return groups
