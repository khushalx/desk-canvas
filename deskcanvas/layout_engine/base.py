"""Base layout interface and common layout building blocks."""

from __future__ import annotations

from abc import ABC, abstractmethod
import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.models.types import (
    DesktopItem,
    LayoutMetadata,
    LayoutResult,
    PlacedItem,
    Point,
    ScreenBounds,
    VibeMode,
)
from deskcanvas.utils.geometry import (
    center_and_fit_points,
    resolve_collisions,
    sort_items_by_importance,
)


class BaseLayout(ABC):
    """Abstract base class for all DeskCanvas layout generators."""

    @property
    @abstractmethod
    def metadata(self) -> LayoutMetadata:
        """Returns metadata describing this layout."""
        pass

    @abstractmethod
    def generate_points(self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None) -> List[Tuple[Point, str]]:
        """
        Generates raw mathematical points and their assigned roles
        (e.g., 'center_anchor', 'apex', 'ring_1', etc.).
        Returns list of (Point, role).
        """
        pass

    def generate(
        self,
        items: List[DesktopItem],
        bounds: ScreenBounds,
        vibe: VibeMode = VibeMode.PREMIUM,
        highlight_names: Optional[List[str]] = None,
        config: Optional[Dict[str, Any]] = None,
    ) -> LayoutResult:
        """
        Calculates the complete layout, positions, centering, collision
        resolution, and item assignment.
        """
        if not items:
            return LayoutResult(
                layout_id=self.metadata.id,
                layout_name=self.metadata.name,
                vibe=vibe,
                placed_items=[],
                screen_bounds=bounds,
                center_point=bounds.center,
                description="No items to arrange.",
            )

        count = len(items)
        sorted_items = sort_items_by_importance(items, highlight_names=highlight_names)
        raw_tuples = self.generate_points(count=count, vibe=vibe, config=config)

        raw_points = [t[0] for t in raw_tuples]
        roles = [t[1] for t in raw_tuples]

        # Use safe area excluding Dock and Menu Bar
        safe_box = bounds.safe_area()

        # Center and fit points into safe screen bounds
        fitted_points = center_and_fit_points(raw_points, bounds=safe_box, padding=60.0)

        # Apply spring relaxation collision avoidance
        relaxed_points = resolve_collisions(fitted_points, min_dist=95.0, bounds=safe_box)

        placed_items: List[PlacedItem] = []
        for item, pt, role in zip(sorted_items, relaxed_points, roles):
            placed_items.append(PlacedItem(item=item, position=pt, role=role))

        return LayoutResult(
            layout_id=self.metadata.id,
            layout_name=self.metadata.name,
            vibe=vibe,
            placed_items=placed_items,
            screen_bounds=bounds,
            center_point=safe_box.center,
            description=self.metadata.description,
            metadata={"item_count": count, "category": self.metadata.category},
        )
