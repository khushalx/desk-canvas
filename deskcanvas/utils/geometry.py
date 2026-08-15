"""Geometric normalization, scaling, centering, and collision avoidance utilities."""

from __future__ import annotations

import math
from typing import List, Optional, Tuple
from deskcanvas.models.types import DesktopItem, Point, ScreenBounds


def compute_bounding_box(points: List[Point]) -> Tuple[float, float, float, float]:
    """Returns (min_x, min_y, max_x, max_y) for a list of points."""
    if not points:
        return (0.0, 0.0, 0.0, 0.0)
    xs = [p.x for p in points]
    ys = [p.y for p in points]
    return (min(xs), min(ys), max(xs), max(ys))


def center_and_fit_points(
    points: List[Point],
    bounds: ScreenBounds,
    padding: float = 60.0,
    keep_aspect_ratio: bool = True,
    target_scale_factor: float = 0.82,
) -> List[Point]:
    """
    Normalizes and maps arbitrary mathematical shape coordinates to fit
    harmoniously within the target screen bounds.
    """
    if not points:
        return []
    if len(points) == 1:
        return [bounds.center]

    min_x, min_y, max_x, max_y = compute_bounding_box(points)
    raw_width = max(1e-5, max_x - min_x)
    raw_height = max(1e-5, max_y - min_y)

    # Safe target canvas width and height
    avail_width = max(100.0, bounds.width - 2 * padding)
    avail_height = max(100.0, bounds.height - 2 * padding)

    scale_x = (avail_width * target_scale_factor) / raw_width
    scale_y = (avail_height * target_scale_factor) / raw_height

    if keep_aspect_ratio:
        scale = min(scale_x, scale_y)
        scale_x = scale
        scale_y = scale

    raw_center_x = (min_x + max_x) / 2.0
    raw_center_y = (min_y + max_y) / 2.0
    target_center = bounds.center

    fitted_points: List[Point] = []
    for p in points:
        new_x = target_center.x + (p.x - raw_center_x) * scale_x
        new_y = target_center.y + (p.y - raw_center_y) * scale_y

        # Clamp within safe boundaries
        clamped_x = max(bounds.left + padding / 2.0, min(bounds.right - padding / 2.0, new_x))
        clamped_y = max(bounds.top + padding / 2.0, min(bounds.bottom - padding / 2.0, new_y))
        fitted_points.append(Point(clamped_x, clamped_y))

    return fitted_points


def resolve_collisions(
    points: List[Point],
    min_dist: float = 95.0,
    max_iter: int = 30,
    bounds: Optional[ScreenBounds] = None,
) -> List[Point]:
    """
    Gently applies spring relaxation to prevent desktop icons from overlapping
    while preserving the aesthetic shape layout.
    """
    if len(points) <= 1:
        return points

    pts = [Point(p.x, p.y) for p in points]

    for _ in range(max_iter):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                d = pts[i].distance_to(pts[j])
                if d < 1e-4:
                    # Exactly on top of each other, nudge slightly
                    pts[j].x += 20.0
                    pts[j].y += 20.0
                    moved = True
                elif d < min_dist:
                    overlap = (min_dist - d) * 0.5
                    dx = (pts[i].x - pts[j].x) / d
                    dy = (pts[i].y - pts[j].y) / d

                    pts[i].x += dx * overlap
                    pts[i].y += dy * overlap
                    pts[j].x -= dx * overlap
                    pts[j].y -= dy * overlap
                    moved = True

        if not moved:
            break

    # If bounds provided, clamp all points
    if bounds:
        for p in pts:
            p.x = max(bounds.left + 30.0, min(bounds.right - 30.0, p.x))
            p.y = max(bounds.top + 30.0, min(bounds.bottom - 30.0, p.y))

    return pts


def sort_items_by_importance(
    items: List[DesktopItem],
    highlight_names: Optional[List[str]] = None,
) -> List[DesktopItem]:
    """
    Sorts items so that highlighted/important folders are assigned to
    prominent positions (center, apex, primary orbit) first.
    """
    if not items:
        return []

    highlight_set = {h.strip().lower() for h in (highlight_names or []) if h.strip()}

    def rank(item: DesktopItem) -> Tuple[int, str]:
        is_hl = item.name.lower() in highlight_set or item.is_highlighted
        # Folders take priority over files; highlighted items take highest priority
        priority = 0 if is_hl else (1 if item.is_folder else 2)
        return (priority, item.name.lower())

    return sorted(items, key=rank)
