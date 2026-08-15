"""Spiral and Golden Ratio layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class SpiralLayout(BaseLayout):
    """
    Arranges folders in an expanding logarithmic or Archimedean galaxy spiral.
    Offers an organic, aesthetic flow from an inner focal core outwards.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="spiral",
            name="Spiral / Golden Ratio",
            category="Shape",
            description="Golden ratio logarithmic spiral expanding from a focal core into an organic galaxy curve.",
            vibes=[VibeMode.CREATIVE, VibeMode.SPACE, VibeMode.PREMIUM],
            min_items=4,
            max_items=60,
            recommended_min=6,
            recommended_max=35,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "center_anchor")]

        points: List[Tuple[Point, str]] = []

        # Use Fermat / Golden ratio Vogel spiral or Archimedean logarithmic spiral
        # Golden angle = 137.507764 degrees = ~2.399963 radians
        golden_angle = 2.399963229728653

        if vibe == VibeMode.SPACE or count > 20:
            # Multi-turn logarithmic Archimedean spiral
            total_turns = 2.2 if count <= 15 else 3.2
            for i in range(count):
                fraction = (i + 1) / count
                theta = total_turns * 2.0 * math.pi * fraction
                # Radius increases with power of fraction
                r = math.sqrt(fraction) * 1.2
                x = r * math.cos(theta)
                y = r * math.sin(theta)
                role = "spiral_origin" if i == 0 else f"spiral_arm_{i+1}"
                points.append((Point(x, y), role))
        else:
            # Golden ratio phyllotaxis spiral (sunflower / galaxy aesthetic)
            for i in range(count):
                theta = i * golden_angle
                r = math.sqrt(i + 0.5) / math.sqrt(count) * 1.25
                x = r * math.cos(theta)
                y = r * math.sin(theta)
                role = "golden_core" if i == 0 else f"spiral_node_{i+1}"
                points.append((Point(x, y), role))

        return points
