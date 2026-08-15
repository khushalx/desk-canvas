"""Unit tests for geometry, scaling, and collision avoidance utilities."""

import pytest
from deskcanvas.models.types import DesktopItem, Point, ScreenBounds
from deskcanvas.utils.geometry import (
    center_and_fit_points,
    compute_bounding_box,
    resolve_collisions,
    sort_items_by_importance,
)


def test_bounding_box_computation():
    pts = [Point(10, 20), Point(-5, 40), Point(100, -10)]
    min_x, min_y, max_x, max_y = compute_bounding_box(pts)
    assert min_x == -5
    assert min_y == -10
    assert max_x == 100
    assert max_y == 40


def test_center_and_fit_points():
    bounds = ScreenBounds(left=0, top=0, right=1000, bottom=800)
    raw = [Point(-1, -1), Point(1, 1), Point(0, 0)]
    fitted = center_and_fit_points(raw, bounds, padding=50)

    assert len(fitted) == 3
    # Center should roughly correspond to center of bounds (500, 400)
    center_pt = fitted[2]
    assert abs(center_pt.x - 500) < 5.0
    assert abs(center_pt.y - 400) < 5.0


def test_collision_resolution():
    # Two points placed almost on top of each other
    pts = [Point(500.0, 500.0), Point(500.1, 500.1)]
    resolved = resolve_collisions(pts, min_dist=80.0)

    dist = resolved[0].distance_to(resolved[1])
    assert dist >= 79.0


def test_sort_items_by_importance():
    items = [
        DesktopItem(name="Regular1", kind="Folder", path="/test/r1", is_folder=True),
        DesktopItem(name="StarredHero", kind="Folder", path="/test/sh", is_folder=True),
        DesktopItem(name="File1", kind="File", path="/test/f1", is_folder=False),
    ]

    sorted_items = sort_items_by_importance(items, highlight_names=["StarredHero"])
    assert sorted_items[0].name == "StarredHero"
    assert sorted_items[1].name == "Regular1"
    assert sorted_items[2].name == "File1"
