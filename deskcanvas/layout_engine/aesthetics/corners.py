"""Balanced Corners and Desktop Framing layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class CornersLayout(BaseLayout):
    """
    Arranges folders in balanced corner compositions (Top-Left, Top-Right,
    Bottom-Left, Bottom-Right) leaving the center of the desktop beautifully open.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="corners",
            name="Balanced Corners / Framing",
            category="Aesthetic",
            description="Framing composition distributing folders across desktop corners, leaving center wallpaper open.",
            vibes=[VibeMode.MINIMAL, VibeMode.PREMIUM, VibeMode.GEOMETRIC],
            min_items=4,
            max_items=40,
            recommended_min=4,
            recommended_max=24,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count <= 3:
            return [(Point(-1.0, -1.0), "top_left"), (Point(1.0, -1.0), "top_right"), (Point(1.0, 1.0), "bottom_right")][:count]

        # Distribute items among 4 corners: Top-Left (-1,-1), Top-Right (1,-1), Bottom-Left (-1,1), Bottom-Right (1,1)
        corners = [
            (-1.1, -0.9, "top_left"),
            (1.1, -0.9, "top_right"),
            (-1.1, 0.9, "bottom_left"),
            (1.1, 0.9, "bottom_right"),
        ]

        per_corner = count // 4
        remainder = count % 4

        points: List[Tuple[Point, str]] = []

        for c_idx, (cx, cy, label) in enumerate(corners):
            n = per_corner + (1 if c_idx < remainder else 0)
            if n == 0:
                continue
            if n == 1:
                points.append((Point(cx, cy), f"{label}_1"))
            else:
                # Small arc or grid in this corner quadrant
                for i in range(n):
                    dx = (0.28 * (i % 3)) * (-1 if cx > 0 else 1)
                    dy = (0.28 * (i // 3)) * (-1 if cy > 0 else 1)
                    points.append((Point(cx + dx, cy + dy), f"{label}_{i+1}"))

        return points[:count]
