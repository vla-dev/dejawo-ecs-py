from pathlib import Path
from dejawo_engine.ecs import (
    Entity,
    Sprite,
    SpriteRenderMode,
    Transform
)
from dejawo_engine.utils import Vec3
from dejawo_engine.screen import Screen
from ...scripts.bg_scroll import BgScroll 

bg_texture = Path(__file__).resolve().parents[2] / "assets/background.png"

# Configuration
TILE_WIDTH = 300
TILE_HEIGHT = Screen.height
NUM_TILES = 4

# Create parent entity (container for all background tiles)
background = Entity("Background")
background.add_tag("background")
background.add_component(
    Transform,
    position=Vec3(0, 0, 0)  # Parent position (world space)
)

# Create 3 child tiles
for i in range(NUM_TILES):
    tile = Entity(f"BG-Tile-{i}")
    tile.add_tag("bg-tile")

    # Local position relative to parent
    # Each tile positioned side-by-side with 1px overlap for seamless rendering
    tile.add_component(
        Transform,
        position=Vec3(i * (TILE_WIDTH - 1), 0, 0)
    )

    tile.add_component(
        Sprite,
        texture_path=str(bg_texture),
        width=TILE_WIDTH,
        height=TILE_HEIGHT,
        render_mode=SpriteRenderMode.FILLED_RECT,
        z_order=-10  # Render behind everything
    )

    # Add parallax scrolling script
    tile.add_component(BgScroll, element_tag="bg-tile")

    # Add tile as child of background parent
    background.add_child(tile)
