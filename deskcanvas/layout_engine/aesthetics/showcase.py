"""Center-focused Showcase layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class ShowcaseLayout(BaseLayout):
    """
    Arranges key hero projects/folders in a prominent central showcase cluster,
    framed by supporting folders in a circular or hexagonal satellite layout.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="showcase",
            name="Center Showcase",
            category="Aesthetic",
            description="Hero focus layout prioritizing important folders in the center with supporting satellite clusters.",
            vibes=[VibeMode.PREMIUM, VibeMode.CREATIVE, VibeMode.MINIMAL],
            min_items=3,
            max_items=40,
            recommended_min=4,
            recommended_max=24,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "hero_focus")]

        points: List[Tuple[Point, str]] = []

        # If count <= 7: 1 central hero + (count-1) satellites
        if count <= 7:
            points.append((Point(0.0, 0.0), "hero_focus"))
            num_sat = count - 1
            for i in range(num_sat):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / num_sat
                points.append((Point(0.85 * math.cos(angle), 0.85 * math.sin(angle)), f"satellite_{i+1}"))
            return points

        # If medium/large count:
        # Central hero core (e.g. 1 center hero or 3-triangle core)
        if count <= 14:
            points.append((Point(0.0, 0.0), "hero_focus"))
            remaining = count - 1

            # Outer ring of satellites
            for i in range(remaining):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / remaining
                # Vary radius slightly to create breathing room
                r = 0.95 + 0.12 * (i % 2)
                points.append((Point(r * math.cos(angle), r * math.sin(angle)), f"satellite_{i+1}"))
            return points

        # 3 central heroes in an equilateral triangle + 2 rings of satellites
        hero_core_radius = 0.35
        for i in range(3):
            angle = -math.pi / 2.0 + (2.0 * math.pi * i) / 3
            points.append(
                (Point(hero_core_radius * math.cos(angle), hero_core_radius * math.sin(angle)), f"hero_focus_{i+1}")
            )

        remaining = count - 3
        inner_sat = max(4, int(round(remaining * 0.4)))
        outer_sat = remaining - inner_sat

        for i in range(inner_sat):
            angle = -math.pi / 2.0 + (2.0 * math.pi * i) / inner_sat
            points.append((Point(0.75 * math.cos(angle), 0.75 * math.sin(angle)), f"inner_satellite_{i+1}"))

        for i in range(outer_sat):
            angle = -math.pi / 2.0 + (2.0 * math.pi * i) / outer_sat + (math.pi / outer_sat)
            points.append((Point(1.15 * math.cos(angle), 1.15 * math.sin(angle)), f"outer_satellite_{i+1}"))

        return points
