"""Planetary Orbit / Solar System layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class OrbitLayout(BaseLayout):
    """
    Arranges folders as a central celestial sun with elliptical or circular
    planetary orbits and satellite moons.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="orbit",
            name="Orbit / Solar System",
            category="Shape",
            description="Central celestial sun/hub with orbiting planets and elliptical satellite paths.",
            vibes=[VibeMode.SPACE, VibeMode.PREMIUM, VibeMode.CREATIVE],
            min_items=3,
            max_items=50,
            recommended_min=4,
            recommended_max=28,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "central_sun")]

        points: List[Tuple[Point, str]] = []

        # Central Star / Sun
        points.append((Point(0.0, 0.0), "central_sun"))
        remaining = count - 1

        # Elliptical aspect ratio to simulate inclined orbital plane (e.g. scale_x=1.3, scale_y=0.8)
        eccentricity_x = 1.25
        eccentricity_y = 0.85

        if remaining <= 7:
            # Single orbit
            r = 0.9
            for i in range(remaining):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / remaining
                x = r * eccentricity_x * math.cos(angle)
                y = r * eccentricity_y * math.sin(angle)
                points.append((Point(x, y), f"planet_{i+1}"))
            return points

        # Multiple orbital lanes (e.g. 2 or 3 orbits)
        orbit1_count = max(3, int(round(remaining * 0.35)))
        orbit2_count = remaining - orbit1_count

        if remaining <= 16:
            r1, r2 = 0.55, 1.05
            for i in range(orbit1_count):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / orbit1_count
                x = r1 * eccentricity_x * math.cos(angle)
                y = r1 * eccentricity_y * math.sin(angle)
                points.append((Point(x, y), f"inner_orbit_{i+1}"))

            for i in range(orbit2_count):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / orbit2_count + (math.pi / orbit2_count)
                x = r2 * eccentricity_x * math.cos(angle)
                y = r2 * eccentricity_y * math.sin(angle)
                points.append((Point(x, y), f"outer_orbit_{i+1}"))
            return points

        # 3 orbits
        o1 = max(3, int(round(remaining * 0.22)))
        o2 = max(5, int(round(remaining * 0.38)))
        o3 = remaining - (o1 + o2)

        radii = [(0.45, o1, "inner"), (0.80, o2, "middle"), (1.18, o3, "outer")]
        for r, num_items, prefix in radii:
            for i in range(num_items):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / num_items + (0.3 if prefix == "middle" else 0.0)
                x = r * eccentricity_x * math.cos(angle)
                y = r * eccentricity_y * math.sin(angle)
                points.append((Point(x, y), f"{prefix}_orbit_{i+1}"))

        return points
