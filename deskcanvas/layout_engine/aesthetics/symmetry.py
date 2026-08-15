"""Symmetrical clusters layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class SymmetryLayout(BaseLayout):
    """
    Arranges folders with bilateral (left-right) or 4-quadrant reflection symmetry.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="symmetry",
            name="Symmetrical Clusters",
            category="Aesthetic",
            description="Perfect bilateral or quad-quadrant reflection symmetry for structured elegance.",
            vibes=[VibeMode.ELEGANT, VibeMode.PREMIUM, VibeMode.GEOMETRIC],
            min_items=4,
            max_items=48,
            recommended_min=4,
            recommended_max=28,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "center_anchor")]
        if count == 2:
            return [(Point(-0.7, 0.0), "left_wing"), (Point(0.7, 0.0), "right_wing")]

        points: List[Tuple[Point, str]] = []

        # If odd number of items, place 1 in the absolute center
        is_odd = (count % 2 != 0)
        if is_odd:
            points.append((Point(0.0, 0.0), "center_pivot"))
            remaining = count - 1
        else:
            remaining = count

        if remaining % 4 == 0 and remaining >= 8:
            # 4-quadrant symmetry
            per_quad = remaining // 4
            for i in range(per_quad):
                # Calculate angle in quadrant 1 [15 deg, 75 deg]
                t = (i + 1) / (per_quad + 1)
                angle = 0.2 + t * (math.pi / 2.0 - 0.4)
                r = 0.6 + 0.45 * (i % 2)

                x = r * math.cos(angle)
                y = r * math.sin(angle)

                # 4 reflections: (+x,+y), (-x,+y), (-x,-y), (+x,-y)
                points.append((Point(x, -y), f"quad_top_right_{i+1}"))
                points.append((Point(-x, -y), f"quad_top_left_{i+1}"))
                points.append((Point(-x, y), f"quad_bottom_left_{i+1}"))
                points.append((Point(x, y), f"quad_bottom_right_{i+1}"))
        else:
            # Bilateral (left-right) symmetry
            half = remaining // 2
            for i in range(half):
                t = -1.0 + (2.0 * i) / max(1, half - 1)
                # Curved wing arc
                y = t * 0.9
                x = 0.55 + 0.45 * math.cos(t * math.pi / 2.0)

                points.append((Point(-x, y), f"wing_left_{i+1}"))
                points.append((Point(x, y), f"wing_right_{i+1}"))

            if len(points) < count:
                points.append((Point(0.0, -0.75), "apex_top"))

        return points[:count]
