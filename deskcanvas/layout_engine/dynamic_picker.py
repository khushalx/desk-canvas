"""Auto-beautify and smart layout suggestion engine."""

from __future__ import annotations

from typing import List, Optional, Tuple
from deskcanvas.layout_engine.base import BaseLayout
from deskcanvas.layout_engine.registry import get_layout, list_layouts
from deskcanvas.models.types import VibeMode


def pick_best_layout(
    item_count: int,
    vibe: VibeMode = VibeMode.PREMIUM,
    preferred_shape: Optional[str] = None,
) -> BaseLayout:
    """
    Intelligently determines the most visually stunning layout based on
    item count and desired vibe.
    """
    if preferred_shape:
        explicit = get_layout(preferred_shape)
        if explicit:
            return explicit

    # Small counts (1-6)
    if item_count <= 6:
        if vibe == VibeMode.SPACE:
            return get_layout("orbit") or get_layout("star") or list_layouts()[0]
        elif vibe in (VibeMode.MINIMAL, VibeMode.ELEGANT):
            return get_layout("minimal") or get_layout("wave") or list_layouts()[0]
        elif vibe == VibeMode.CREATIVE:
            return get_layout("heart") or get_layout("spiral") or list_layouts()[0]
        elif vibe == VibeMode.GEOMETRIC:
            return get_layout("diamond") or get_layout("pyramid") or list_layouts()[0]
        else:
            return get_layout("showcase") or get_layout("star") or list_layouts()[0]

    # Medium counts (7-16)
    elif item_count <= 16:
        if vibe == VibeMode.SPACE:
            return get_layout("star") or get_layout("orbit") or list_layouts()[0]
        elif vibe == VibeMode.GEOMETRIC:
            return get_layout("symmetry") or get_layout("radial") or list_layouts()[0]
        elif vibe == VibeMode.CREATIVE:
            return get_layout("spiral") or get_layout("heart") or list_layouts()[0]
        elif vibe == VibeMode.MINIMAL:
            return get_layout("circle") or get_layout("corners") or list_layouts()[0]
        elif vibe == VibeMode.ELEGANT:
            return get_layout("diamond") or get_layout("symmetry") or list_layouts()[0]
        else:
            return get_layout("showcase") or get_layout("star") or list_layouts()[0]

    # Large counts (17+)
    else:
        if vibe == VibeMode.SPACE:
            return get_layout("constellation") or get_layout("spiral") or get_layout("orbit") or list_layouts()[0]
        elif vibe == VibeMode.GEOMETRIC:
            return get_layout("radial") or get_layout("symmetry") or list_layouts()[0]
        elif vibe == VibeMode.CREATIVE:
            return get_layout("spiral") or get_layout("wave") or list_layouts()[0]
        elif vibe == VibeMode.MINIMAL:
            return get_layout("corners") or get_layout("circle") or list_layouts()[0]
        elif vibe == VibeMode.ELEGANT:
            return get_layout("pyramid") or get_layout("circle") or list_layouts()[0]
        else:
            return get_layout("star") or get_layout("circle") or list_layouts()[0]


def recommend_top_layouts(item_count: int, vibe: VibeMode) -> List[Tuple[BaseLayout, str]]:
    """
    Returns top 3 recommended layouts for the given item count and vibe with explanation.
    """
    all_recs = []
    primary = pick_best_layout(item_count, vibe)
    all_recs.append((primary, "⭐ Recommended — optimal geometric density & vibe"))

    # Pick 2 complementary alternatives
    alternatives = [
        l for l in list_layouts()
        if l.metadata.id != primary.metadata.id
        and l.metadata.min_items <= item_count <= l.metadata.max_items
    ]

    for alt in alternatives[:2]:
        all_recs.append((alt, f"Alternative ({alt.metadata.category}) — {alt.metadata.description[:45]}..."))

    return all_recs
