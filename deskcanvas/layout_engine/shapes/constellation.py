"""Constellation and Celestial Cluster layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class ConstellationLayout(BaseLayout):
    """
    Arranges folders in an organic stellar constellation with major anchor stars
    connected to secondary star groups and celestial stardust.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="constellation",
            name="Constellation / Celestial Cluster",
            category="Shape",
            description="Organic celestial asterism with major anchor stars and trailing starry clusters.",
            vibes=[VibeMode.SPACE, VibeMode.CREATIVE, VibeMode.PREMIUM],
            min_items=4,
            max_items=50,
            recommended_min=6,
            recommended_max=32,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count <= 2:
            return [(Point(0.0, 0.0), "alpha_star"), (Point(0.8, -0.6), "beta_star")][:count]

        points: List[Tuple[Point, str]] = []

        # Multi-node constellation cluster
        # Form 3 primary star anchors (Alpha, Beta, Gamma)
        major_stars = [
            (Point(0.0, -0.2), "alpha_major"),
            (Point(-0.75, 0.45), "beta_major"),
            (Point(0.75, 0.45), "gamma_major"),
        ]

        if count <= 3:
            return major_stars[:count]

        points.extend(major_stars)
        remaining = count - 3

        # Distribute stardust clusters around the 3 major anchors
        sub_clusters = [
            (Point(0.0, -0.2), 0.45, "alpha"),
            (Point(-0.75, 0.45), 0.40, "beta"),
            (Point(0.75, 0.45), 0.40, "gamma"),
        ]

        for i in range(remaining):
            cluster_center, radius, cluster_name = sub_clusters[i % 3]
            cluster_step = i // 3
            angle = (2.0 * math.pi * cluster_step) / max(1, remaining // 3 + 1) + (0.5 * (i % 3))
            dist = radius * (0.6 + 0.5 * ((i % 4) / 4.0))

            x = cluster_center.x + dist * math.cos(angle)
            y = cluster_center.y + dist * math.sin(angle)
            points.append((Point(x, y), f"stardust_{cluster_name}_{i+1}"))

        return points
