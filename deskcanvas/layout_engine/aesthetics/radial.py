"""Radial spoke and starburst layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class RadialLayout(BaseLayout):
    """
    Arranges folders radiating along geometric spokes/rays from a central core.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="radial",
            name="Radial / Geometric Spokes",
            category="Aesthetic",
            description="Geometric spoke rays emanating symmetrically from a central anchor core.",
            vibes=[VibeMode.GEOMETRIC, VibeMode.PREMIUM, VibeMode.ELEGANT],
            min_items=4,
            max_items=48,
            recommended_min=5,
            recommended_max=30,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "radial_center")]

        points: List[Tuple[Point, str]] = []
        points.append((Point(0.0, 0.0), "radial_center"))
        remaining = count - 1

        # Choose number of spokes (e.g. 4, 6, or 8 rays)
        if remaining <= 8:
            spokes = remaining
            for i in range(remaining):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / spokes
                points.append((Point(0.9 * math.cos(angle), 0.9 * math.sin(angle)), f"spoke_ray_{i+1}"))
            return points

        spokes = 6 if remaining < 18 else 8
        items_per_spoke = remaining // spokes
        extra = remaining % spokes

        item_idx = 0
        for s in range(spokes):
            angle = -math.pi / 2.0 + (2.0 * math.pi * s) / spokes
            num_on_spoke = items_per_spoke + (1 if s < extra else 0)
            for k in range(num_on_spoke):
                r = 0.45 + (k + 1) * (0.65 / max(1, items_per_spoke))
                x = r * math.cos(angle)
                y = r * math.sin(angle)
                points.append((Point(x, y), f"spoke_{s+1}_tier_{k+1}"))
                item_idx += 1

        return points
