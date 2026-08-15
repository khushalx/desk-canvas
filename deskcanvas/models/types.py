"""Core data models for DeskCanvas."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple
import math


class VibeMode(str, Enum):
    """Aesthetic vibe modes for layout rendering."""
    SPACE = "Space / Galaxy"
    MINIMAL = "Minimal Clean"
    PREMIUM = "Premium Tech"
    CREATIVE = "Creative Studio"
    GEOMETRIC = "Clean Geometric"
    ELEGANT = "Elegant Symmetry"


class FilterMode(str, Enum):
    """Filter options for selecting Desktop items."""
    ALL = "all"
    FOLDERS_ONLY = "folders_only"
    SELECTED = "selected"
    CUSTOM_COUNT = "custom_count"


@dataclass
class Point:
    """2D Cartesian point representing screen or canvas coordinates."""
    x: float
    y: float

    def distance_to(self, other: Point) -> float:
        return math.hypot(self.x - other.x, self.y - other.y)

    def as_int_tuple(self) -> Tuple[int, int]:
        return int(round(self.x)), int(round(self.y))

    def offset(self, dx: float, dy: float) -> Point:
        return Point(self.x + dx, self.y + dy)


@dataclass
class ScreenBounds:
    """Screen bounding box with safe margin computation."""
    left: int = 0
    top: int = 0
    right: int = 1710
    bottom: int = 1107

    @property
    def width(self) -> int:
        return max(1, self.right - self.left)

    @property
    def height(self) -> int:
        return max(1, self.bottom - self.top)

    @property
    def center(self) -> Point:
        return Point(self.left + self.width / 2.0, self.top + self.height / 2.0)

    def safe_area(
        self,
        margin_top: int = 50,
        margin_bottom: int = 110,
        margin_left: int = 80,
        margin_right: int = 80,
    ) -> ScreenBounds:
        """Returns a safe sub-box excluding macOS Menu Bar and Dock."""
        return ScreenBounds(
            left=self.left + margin_left,
            top=self.top + margin_top,
            right=max(self.left + margin_left + 100, self.right - margin_right),
            bottom=max(self.top + margin_top + 100, self.bottom - margin_bottom),
        )


@dataclass
class DesktopItem:
    """Represents a folder or file located on the macOS Desktop."""
    name: str
    kind: str
    path: str
    x: int = -1
    y: int = -1
    is_folder: bool = True
    is_highlighted: bool = False
    size: int = 0

    @property
    def has_position(self) -> bool:
        return self.x >= 0 and self.y >= 0


@dataclass
class PlacedItem:
    """An item assigned to a specific target coordinate in a layout."""
    item: DesktopItem
    position: Point
    role: str = "pattern_node"  # e.g., "center_anchor", "apex", "inner_orbit", "outer_ring", "satellite"


@dataclass
class LayoutMetadata:
    """Metadata describing a layout algorithm."""
    id: str
    name: str
    category: str
    description: str
    vibes: List[VibeMode]
    min_items: int = 1
    max_items: int = 100
    recommended_min: int = 4
    recommended_max: int = 30


@dataclass
class LayoutResult:
    """Complete computed result of a layout arrangement."""
    layout_id: str
    layout_name: str
    vibe: VibeMode
    placed_items: List[PlacedItem]
    screen_bounds: ScreenBounds
    center_point: Point
    description: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def total_items(self) -> int:
        return len(self.placed_items)

    @property
    def anchor_item(self) -> Optional[DesktopItem]:
        for placed in self.placed_items:
            if placed.role in ("center_anchor", "hero_focus", "apex"):
                return placed.item
        return self.placed_items[0].item if self.placed_items else None


@dataclass
class Snapshot:
    """A historical snapshot of desktop item positions for safe undo/restore."""
    id: str
    timestamp: str
    layout_name: str
    item_count: int
    positions: Dict[str, Tuple[int, int]]  # item_name -> (x, y)
    note: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "timestamp": self.timestamp,
            "layout_name": self.layout_name,
            "item_count": self.item_count,
            "positions": self.positions,
            "note": self.note,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> Snapshot:
        return cls(
            id=data["id"],
            timestamp=data["timestamp"],
            layout_name=data["layout_name"],
            item_count=data["item_count"],
            positions={k: tuple(v) for k, v in data.get("positions", {}).items()},
            note=data.get("note", ""),
        )
