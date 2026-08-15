"""Aesthetic Heart layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class HeartLayout(BaseLayout):
    """
    Arranges folders in an aesthetic parametric heart / cardioid curve.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="heart",
            name="Heart / Cardioid",
            category="Shape",
            description="Aesthetic parametric heart curve with balanced lobes and tapered bottom cusp.",
            vibes=[VibeMode.CREATIVE, VibeMode.PREMIUM],
            min_items=4,
            max_items=40,
            recommended_min=6,
            recommended_max=26,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "heart_core")]

        points: List[Tuple[Point, str]] = []

        # If count > 8, place one hero folder in the heart core
        has_center = count >= 8
        if has_center:
            points.append((Point(0.0, -0.1), "heart_core"))
            curve_count = count - 1
        else:
            curve_count = count

        # Parametric heart curve:
        # x(t) = 16 sin^3(t)
        # y(t) = -(13 cos(t) - 5 cos(2t) - 2 cos(3t) - cos(4t))  (flipped for screen coords)
        for i in range(curve_count):
            # Sample t evenly around [-pi, pi) starting from top cusp
            t = -math.pi + (2.0 * math.pi * i) / curve_count
            x = 16.0 * (math.sin(t) ** 3)
            y = -(13.0 * math.cos(t) - 5.0 * math.cos(2.0 * t) - 2.0 * math.cos(3.0 * t) - math.cos(4.0 * t))

            # Normalize roughly to unit scale
            nx = x / 16.0
            ny = y / 16.0

            role = "heart_cusp" if i == 0 else f"heart_lobe_{i+1}"
            points.append((Point(nx, ny), role))

        return points
