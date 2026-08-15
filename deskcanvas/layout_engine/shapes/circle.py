"""Circle and concentric rings layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class CircleLayout(BaseLayout):
    """
    Arranges folders in a clean circular ring or nested concentric circles
    with an optional central hero folder.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="circle",
            name="Circle / Concentric Rings",
            category="Shape",
            description="Pure circular harmony or concentric rings for balanced, zen folder distribution.",
            vibes=[VibeMode.MINIMAL, VibeMode.PREMIUM, VibeMode.GEOMETRIC],
            min_items=3,
            max_items=60,
            recommended_min=4,
            recommended_max=30,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "center_anchor")]
        if count == 2:
            return [(Point(0.0, -0.6), "top_node"), (Point(0.0, 0.6), "bottom_node")]

        points: List[Tuple[Point, str]] = []

        # For small counts (3-8), single ring with or without center
        if count <= 7:
            # Check if count is 7: 1 center + 6 hex ring
            if count == 7:
                points.append((Point(0.0, 0.0), "center_anchor"))
                for i in range(6):
                    angle = -math.pi / 2.0 + (2.0 * math.pi * i) / 6
                    points.append((Point(math.cos(angle), math.sin(angle)), f"ring_node_{i+1}"))
                return points

            for i in range(count):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / count
                role = "primary_apex" if i == 0 else f"ring_node_{i+1}"
                points.append((Point(math.cos(angle), math.sin(angle)), role))
            return points

        # Medium to large counts: concentric rings (Inner ring + Outer ring)
        points.append((Point(0.0, 0.0), "center_anchor"))
        remaining = count - 1

        if remaining <= 16:
            # 2 concentric rings
            inner_count = max(4, int(round(remaining * 0.38)))
            outer_count = remaining - inner_count

            r_inner = 0.55
            r_outer = 1.05

            for i in range(inner_count):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / inner_count
                points.append((Point(r_inner * math.cos(angle), r_inner * math.sin(angle)), f"inner_ring_{i+1}"))

            for i in range(outer_count):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / outer_count + (math.pi / outer_count)
                points.append((Point(r_outer * math.cos(angle), r_outer * math.sin(angle)), f"outer_ring_{i+1}"))
            return points

        # 3 concentric rings for large sets
        r1_count = max(4, int(round(remaining * 0.22)))
        r2_count = max(6, int(round(remaining * 0.38)))
        r3_count = remaining - (r1_count + r2_count)

        r1, r2, r3 = 0.42, 0.78, 1.15
        for i in range(r1_count):
            angle = -math.pi / 2.0 + (2.0 * math.pi * i) / r1_count
            points.append((Point(r1 * math.cos(angle), r1 * math.sin(angle)), f"ring1_{i+1}"))
        for i in range(r2_count):
            angle = -math.pi / 2.0 + (2.0 * math.pi * i) / r2_count + (math.pi / r2_count)
            points.append((Point(r2 * math.cos(angle), r2 * math.sin(angle)), f"ring2_{i+1}"))
        for i in range(r3_count):
            angle = -math.pi / 2.0 + (2.0 * math.pi * i) / r3_count
            points.append((Point(r3 * math.cos(angle), r3 * math.sin(angle)), f"ring3_{i+1}"))

        return points
