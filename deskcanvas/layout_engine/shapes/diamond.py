"""Diamond and Rhombus layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class DiamondLayout(BaseLayout):
    """
    Arranges folders in an elegant diamond / rhombus or layered concentric diamonds.
    Has top, bottom, left, and right cardinal vertices and balanced diagonals.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="diamond",
            name="Diamond / Rhombus",
            category="Shape",
            description="Crisp geometric diamond with cardinal vertices and balanced perimeter spacing.",
            vibes=[VibeMode.PREMIUM, VibeMode.GEOMETRIC, VibeMode.ELEGANT],
            min_items=4,
            max_items=48,
            recommended_min=4,
            recommended_max=24,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "center_anchor")]
        if count == 4:
            return [
                (Point(0.0, -1.0), "top_vertex"),
                (Point(1.0, 0.0), "right_vertex"),
                (Point(0.0, 1.0), "bottom_vertex"),
                (Point(-1.0, 0.0), "left_vertex"),
            ]

        points: List[Tuple[Point, str]] = []

        # Center point
        points.append((Point(0.0, 0.0), "center_anchor"))
        remaining = count - 1

        def perimeter_diamond_points(n: int, scale_x: float, scale_y: float, prefix: str) -> List[Tuple[Point, str]]:
            """Evenly distributes n points along the 4 edges of a diamond."""
            pts = []
            corners = [
                (0.0, -scale_y, "top"),
                (scale_x, 0.0, "right"),
                (0.0, scale_y, "bottom"),
                (-scale_x, 0.0, "left"),
            ]
            if n <= 4:
                for i in range(n):
                    cx, cy, label = corners[i]
                    pts.append((Point(cx, cy), f"{prefix}_{label}"))
                return pts

            # Distribute across the 4 edges
            per_edge = n // 4
            extra = n % 4

            edge_counts = [per_edge + (1 if i < extra else 0) for i in range(4)]
            # 4 segments: Top->Right, Right->Bottom, Bottom->Left, Left->Top
            vertices = [(0.0, -scale_y), (scale_x, 0.0), (0.0, scale_y), (-scale_x, 0.0), (0.0, -scale_y)]

            idx = 0
            for seg in range(4):
                p_start = vertices[seg]
                p_end = vertices[seg + 1]
                num_on_seg = edge_counts[seg]
                for k in range(num_on_seg):
                    t = k / float(num_on_seg)
                    x = p_start[0] + (p_end[0] - p_start[0]) * t
                    y = p_start[1] + (p_end[1] - p_start[1]) * t
                    pts.append((Point(x, y), f"{prefix}_edge_{idx+1}"))
                    idx += 1
            return pts

        if remaining <= 12:
            # Single outer diamond ring
            points.extend(perimeter_diamond_points(remaining, scale_x=1.2, scale_y=0.9, prefix="diamond"))
        else:
            # Nested concentric diamonds (inner diamond + outer diamond)
            inner_count = max(4, remaining // 3)
            outer_count = remaining - inner_count

            points.extend(perimeter_diamond_points(inner_count, scale_x=0.65, scale_y=0.5, prefix="inner_diamond"))
            points.extend(perimeter_diamond_points(outer_count, scale_x=1.3, scale_y=1.0, prefix="outer_diamond"))

        return points
