import random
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
from ...scripts.pipes_scroll import PipesScroll

pipe_texture = Path(__file__).resolve().parents[2] / "assets/pipe-green.png"

# Configuration
PIPE_WIDTH = 52
PIPE_HEIGHT = 520
NUM_PIPE_PAIRS = 5
GAP_SIZE = 150  # Vertical gap between upper and lower pipes
MIN_Y_POSITION = 100  # Minimum Y position for the gap center
MAX_Y_POSITION = Screen.height - 200  # Maximum Y position for the gap center
PIPE_SPACING = 150  # Horizontal spacing between pipe pairs
PIPES_X_OFFSET = -200

# Create parent entity (container for all pipes)
pipes = Entity("Pipes")
pipes.add_tag("pipes")

pipes.add_component(
    Transform,
    position=Vec3(0, 0, 0)  # Parent position at origin
)

# Create multiple pipe pairs
for i in range(NUM_PIPE_PAIRS):
    # Random Y position for the gap center
    gap_center_y = random.randint(MIN_Y_POSITION, MAX_Y_POSITION)

    # Calculate positions for upper and lower pipes
    upper_pipe_y = gap_center_y - GAP_SIZE / 2 - PIPE_HEIGHT
    lower_pipe_y = gap_center_y + GAP_SIZE / 2

    # X position with spacing
    pipe_x = Screen.width + PIPES_X_OFFSET + i * (PIPE_WIDTH + PIPE_SPACING)

    # Create upper pipe (upside down)
    upper_pipe = Entity(f"Pipe-Upper-{i}")
    upper_pipe.add_tag("pipe-tile")

    upper_pipe.add_component(
        Transform,
        position=Vec3(pipe_x, upper_pipe_y, 0),
        rotation=Vec3(0, 0, 180)  # Flip upside down
    )

    upper_pipe.add_component(
        Sprite,
        texture_path=str(pipe_texture),
        width=PIPE_WIDTH,
        height=PIPE_HEIGHT,
        render_mode=SpriteRenderMode.FILLED_RECT,
        z_order=5  # Render in front of background but behind base
    )

    # Add collider for collision detection
    upper_pipe.add_component(BoxCollider, width=PIPE_WIDTH, height=PIPE_HEIGHT)

    # Add rigidbody (kinematic - not affected by physics but can collide)
    upper_pipe.add_component(Velocity, velocity=Vec3(0, 0, 0))
    rigidbody_upper = upper_pipe.add_component(Rigidbody, mass=1000.0)
    rigidbody_upper.is_kinematic = True  # Static object, won't move from collisions

    # Add scrolling script
    upper_pipe.add_component(PipesScroll)

    # Add upper pipe as child of pipes parent
    pipes.add_child(upper_pipe)

    # Create lower pipe
    lower_pipe = Entity(f"Pipe-Lower-{i}")
    lower_pipe.add_tag("pipe-tile")

    lower_pipe.add_component(
        Transform,
        position=Vec3(pipe_x, lower_pipe_y, 0)
    )

    lower_pipe.add_component(
        Sprite,
        texture_path=str(pipe_texture),
        width=PIPE_WIDTH,
        height=PIPE_HEIGHT,
        render_mode=SpriteRenderMode.FILLED_RECT,
        z_order=5  # Render in front of background but behind base
    )

    # Add collider for collision detection
    lower_pipe.add_component(BoxCollider, width=PIPE_WIDTH, height=PIPE_HEIGHT)

    # Add rigidbody (kinematic - not affected by physics but can collide)
    lower_pipe.add_component(Velocity, velocity=Vec3(0, 0, 0))
    rigidbody_lower = lower_pipe.add_component(Rigidbody, mass=1000.0)
    rigidbody_lower.is_kinematic = True  # Static object, won't move from collisions

    # Add scrolling script
    lower_pipe.add_component(PipesScroll)

    # Add lower pipe as child of pipes parent
    pipes.add_child(lower_pipe)
