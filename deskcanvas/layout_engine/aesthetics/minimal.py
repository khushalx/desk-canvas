"""Minimalist zen and golden ratio layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class MinimalLayout(BaseLayout):
    """
    Arranges folders with minimalist zen principles: generous negative space,
    golden ratio alignments, and understated visual balance.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="minimal",
            name="Minimal / Zen Composition",
            category="Aesthetic",
            description="Understated zen composition using golden ratio alignment and ample negative breathing space.",
            vibes=[VibeMode.MINIMAL, VibeMode.PREMIUM],
            min_items=2,
            max_items=30,
            recommended_min=3,
            recommended_max=16,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "zen_focus")]
        if count == 2:
            return [(Point(-0.45, -0.2), "zen_primary"), (Point(0.45, 0.2), "zen_secondary")]

        points: List[Tuple[Point, str]] = []

        # Subtle golden ratio grid offsets (e.g. 1/phi ~ 0.618)
        phi = 0.6180339887

        # For small counts, clean gentle diagonal or arc
        if count <= 6:
            for i in range(count):
                t = -1.0 + (2.0 * i) / (count - 1)
                x = t * 0.9
                y = 0.35 * (t ** 2) - 0.2
                role = "zen_anchor" if i == 0 else f"zen_node_{i+1}"
                points.append((Point(x, y), role))
            return points

        # Medium counts: Balanced asymmetric cluster (1 primary anchor + golden spiral trail)
        points.append((Point(-0.35 * phi, -0.25 * phi), "zen_hero"))
        remaining = count - 1

        for i in range(remaining):
            angle = i * (2.0 * math.pi * phi)
            r = 0.38 + 0.62 * ((i + 1) / remaining)
            x = r * math.cos(angle)
            y = r * math.sin(angle) * 0.75
            points.append((Point(x, y), f"zen_satellite_{i+1}"))

        return points
