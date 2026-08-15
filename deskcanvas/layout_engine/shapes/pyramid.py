"""Pyramid and Triangular layout generator."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class PyramidLayout(BaseLayout):
    """
    Arranges folders in an architectural stepped pyramid or equilateral triangle.
    Places highest priority items at the apex tier.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="pyramid",
            name="Pyramid / Triangle",
            category="Shape",
            description="Tiered architectural pyramid with apex hero position and stepped base rows.",
            vibes=[VibeMode.PREMIUM, VibeMode.GEOMETRIC, VibeMode.ELEGANT],
            min_items=3,
            max_items=45,
            recommended_min=3,
            recommended_max=28,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, -0.6), "apex")]

        # Determine number of tiers needed to fit count items
        # Tier sizes: 1, 2, 3, 4, 5... sum = T*(T+1)/2
        tiers = 1
        while (tiers * (tiers + 1)) // 2 < count:
            tiers += 1

        points: List[Tuple[Point, str]] = []
        item_idx = 0

        # Vertical spacing
        y_step = 1.6 / max(1, tiers - 1) if tiers > 1 else 0.0
        start_y = -0.8

        for row in range(tiers):
            row_capacity = row + 1
            # Number of items actually placed on this row
            num_on_row = min(row_capacity, count - item_idx)
            if num_on_row <= 0:
                break

            current_y = start_y + row * y_step
            # Row width expands with row index
            row_width = 1.8 * (row / max(1, tiers - 1)) if tiers > 1 else 0.0

            if num_on_row == 1:
                xs = [0.0]
            else:
                x_step = row_width / (num_on_row - 1) if num_on_row > 1 else 0.0
                xs = [-row_width / 2.0 + k * x_step for k in range(num_on_row)]

            for col, x in enumerate(xs):
                role = "apex" if row == 0 else f"tier_{row+1}_node_{col+1}"
                points.append((Point(x, current_y), role))
                item_idx += 1

        return points
