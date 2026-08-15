"""Star layout generator."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.models.types import LayoutMetadata, Point, VibeMode


class StarLayout(BaseLayout):
    """
    Arranges desktop folders in an aesthetic star or starburst pattern.
    Places primary focus at the center anchor and top apex, with outer points
    and inner balanced notches.
    """

    @property
    def metadata(self) -> LayoutMetadata:
        return LayoutMetadata(
            id="star",
            name="Star / Starburst",
            category="Shape",
            description="Dynamic multi-pointed star with center anchor and balanced starburst radiating nodes.",
            vibes=[VibeMode.SPACE, VibeMode.PREMIUM, VibeMode.CREATIVE],
            min_items=3,
            max_items=50,
            recommended_min=5,
            recommended_max=25,
        )

    def generate_points(
        self, count: int, vibe: VibeMode, config: Optional[Dict[str, Any]] = None
    ) -> List[Tuple[Point, str]]:
        if count == 1:
            return [(Point(0.0, 0.0), "center_anchor")]
        if count == 2:
            return [(Point(0.0, 0.0), "center_anchor"), (Point(0.0, -1.0), "apex")]

        points_with_roles: List[Tuple[Point, str]] = []

        # 1. Place central anchor folder
        points_with_roles.append((Point(0.0, 0.0), "center_anchor"))
        remaining = count - 1

        # Determine number of star tips (e.g. 5 for classic pentagram star, or 6, 7, 8)
        if remaining <= 6:
            num_tips = remaining
            r_outer = 1.0
            r_inner = 0.45
            for i in range(remaining):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i) / remaining
                role = "apex" if i == 0 else f"star_tip_{i+1}"
                points_with_roles.append((Point(r_outer * math.cos(angle), r_outer * math.sin(angle)), role))
            return points_with_roles

        num_tips = 5 if remaining < 14 else (6 if remaining < 20 else 8)
        r_outer = 1.0
        r_inner = 0.48

        # Generate standard alternating outer and inner star vertices
        star_vertices = []
        for i in range(num_tips * 2):
            angle = -math.pi / 2.0 + (math.pi * i) / num_tips
            r = r_outer if i % 2 == 0 else r_inner
            role = "apex" if i == 0 else ("star_tip" if i % 2 == 0 else "inner_notch")
            star_vertices.append((Point(r * math.cos(angle), r * math.sin(angle)), role))

        # If remaining items matches or is less than 2*num_tips
        if remaining <= len(star_vertices):
            # Take top apex first, then alternating tips
            # Sort vertices so outer tips are prioritized
            outer_tips = [v for v in star_vertices if "star_tip" in v[1] or "apex" in v[1]]
            inner_notches = [v for v in star_vertices if "inner_notch" in v[1]]
            selected = []
            while len(selected) < remaining:
                if outer_tips:
                    selected.append(outer_tips.pop(0))
                elif inner_notches:
                    selected.append(inner_notches.pop(0))
                else:
                    break
            points_with_roles.extend(selected[:remaining])
            return points_with_roles

        # If more items (e.g., starburst / multi-ring star)
        points_with_roles.extend(star_vertices)
        leftover = remaining - len(star_vertices)

        # Distribute leftover along radiating rays or outer starburst halo
        r_halo = 1.35
        for i in range(leftover):
            angle = -math.pi / 2.0 + (2.0 * math.pi * i) / leftover + (math.pi / (num_tips * 2))
            points_with_roles.append(
                (Point(r_halo * math.cos(angle), r_halo * math.sin(angle)), f"starburst_halo_{i+1}")
            )

        return points_with_roles
