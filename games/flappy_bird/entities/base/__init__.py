from pathlib import Path
from dejawo_engine.ecs import (
    BoxCollider,
    Entity,
    Rigidbody,
    Sprite,
    SpriteRenderMode,
    Transform,
    Velocity
)
from dejawo_engine.utils import Vec3
from dejawo_engine.screen import Screen
from ...scripts.bg_scroll import BgScroll

base_texture = Path(__file__).resolve().parents[2] / "assets/base.png"

# Configuration
TILE_WIDTH = 336
TILE_HEIGHT = 112
NUM_TILES = 4
BASE_Y_POSITION = Screen.height - TILE_HEIGHT

# Create parent entity (container for all base tiles)
base = Entity("Base")
base.add_component(
    Transform,
    position=Vec3(0, BASE_Y_POSITION, 0)  # Parent position (at bottom of screen)
)

# Create 3 child tiles for seamless scrolling
for i in range(NUM_TILES):
    tile = Entity(f"Base-Tile-{i}")
    tile.add_tag("base-tile")

    # Local position relative to parent
    # Each tile positioned side-by-side with 1px overlap for seamless rendering
    tile.add_component(
        Transform,
        position=Vec3(i * (TILE_WIDTH - 1), 0, 0)
    )

    tile.add_component(
        Sprite,
        texture_path=str(base_texture),
        width=TILE_WIDTH,
        height=TILE_HEIGHT,
        render_mode=SpriteRenderMode.FILLED_RECT,
        z_order=10  # Render in front of most things
    )

    # Add collider for collision detection
    tile.add_component(BoxCollider, width=TILE_WIDTH, height=TILE_HEIGHT)

    # Add rigidbody (kinematic - not affected by physics but can collide)
    tile.add_component(Velocity, velocity=Vec3(0, 0, 0))
    rigidbody = tile.add_component(Rigidbody, mass=1000.0)
    rigidbody.is_kinematic = True  # Static object, won't move from collisions

    # Add scrolling script
    tile.add_component(BgScroll, element_tag="base-tile", speed=120)

    # Add tile as child of base parent
    base.add_child(tile)
