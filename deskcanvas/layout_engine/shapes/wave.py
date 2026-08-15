"""Wave and Sine stream layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class WaveLayout(BaseLayout):
    """
    Arranges folders in flowing sinusoidal waves or dual harmonic streams.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="wave",
            name="Wave / Harmonic Stream",
            category="Shape",
            description="Flowing sinusoidal waves creating a dynamic, rhythmic horizontal or dual-band composition.",
            vibes=[VibeMode.CREATIVE, VibeMode.MINIMAL, VibeMode.PREMIUM],
            min_items=4,
            max_items=45,
            recommended_min=5,
            recommended_max=25,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "wave_crest")]

        points: List[Tuple[Point, str]] = []

        if count <= 10:
            # Single elegant flowing sine wave
            for i in range(count):
                # x spans from -1.2 to 1.2
                t = -1.0 + (2.0 * i) / (count - 1)
                x = t * 1.3
                y = 0.5 * math.sin(t * math.pi * 1.5)
                role = "crest" if abs(y) > 0.3 else f"wave_node_{i+1}"
                points.append((Point(x, y), role))
            return points

        # Dual harmonic waves (Upper crest stream + Lower trough stream)
        upper_count = (count + 1) // 2
        lower_count = count - upper_count

        # Upper wave
        for i in range(upper_count):
            t = -1.0 + (2.0 * i) / max(1, upper_count - 1)
            x = t * 1.3
            y = -0.4 + 0.35 * math.sin(t * math.pi * 1.8)
            points.append((Point(x, y), f"upper_wave_{i+1}"))

        # Lower wave (offset phase)
        for i in range(lower_count):
            t = -1.0 + (2.0 * i) / max(1, lower_count - 1)
            x = t * 1.3
            y = 0.4 + 0.35 * math.sin(t * math.pi * 1.8 + math.pi)
            points.append((Point(x, y), f"lower_wave_{i+1}"))

        return points
