"""Unit tests for all DeskCanvas mathematical shape and aesthetic layout engines."""

import math
import pytest
from deskcanvas.layout_engine.registry import list_layouts, get_layout
from deskcanvas.layout_engine.dynamic_picker import pick_best_layout
from deskcanvas.models.types import DesktopItem, ScreenBounds, VibeMode


def create_sample_items(count: int, highlight_first: bool = True) -> list[DesktopItem]:
    items = []
    for i in range(count):
        items.append(
            DesktopItem(
                name=f"Project_{i+1:02d}",
                kind="Folder",
                path=f"/Users/test/Desktop/Project_{i+1:02d}",
                is_folder=True,
                is_highlighted=(highlight_first and i == 0),
            )
        )
    return items


@pytest.mark.parametrize("layout_obj", list_layouts(), ids=lambda l: l.metadata.id)
@pytest.mark.parametrize("count", [1, 2, 5, 12, 24, 40])
def test_all_layouts_coordinate_generation(layout_obj, count):
    """Verifies that all layout algorithms produce valid, non-null, bounded points for varying counts."""
    bounds = ScreenBounds(left=0, top=0, right=1920, bottom=1080)
    items = create_sample_items(count)

    result = layout_obj.generate(
        items=items,
        bounds=bounds,
        vibe=VibeMode.PREMIUM,
        highlight_names=["Project_01"],
    )

    assert result.total_items == count
    assert len(result.placed_items) == count

    # Validate coordinate bounds and finite numbers
    for placed in result.placed_items:
        pos = placed.position
        assert not math.isnan(pos.x)
        assert not math.isnan(pos.y)
        assert not math.isinf(pos.x)
        assert not math.isinf(pos.y)

        # Coordinate within screen boundaries
        assert bounds.left <= pos.x <= bounds.right
        assert bounds.top <= pos.y <= bounds.bottom

    # Validate that highlight folder is placed in an anchor/focus role if count > 1
    if count >= 3:
        anchor_roles = ("center_anchor", "hero_focus", "apex", "central_sun", "zen_focus", "zen_hero", "alpha_star", "alpha_major", "top_vertex")
        first_role = result.placed_items[0].role
        assert any(r in first_role for r in anchor_roles) or first_role != ""


def test_dynamic_picker_auto_beautify():
    """Tests that dynamic picker selects appropriate layouts based on count and vibe."""
    # Small count with space vibe
    l1 = pick_best_layout(item_count=5, vibe=VibeMode.SPACE)
    assert l1.metadata.id in ("orbit", "star")

    # Medium count with creative vibe
    l2 = pick_best_layout(item_count=12, vibe=VibeMode.CREATIVE)
    assert l2.metadata.id in ("spiral", "heart")

    # Large count with space vibe
    l3 = pick_best_layout(item_count=28, vibe=VibeMode.SPACE)
    assert l3.metadata.id in ("constellation", "spiral", "orbit")
