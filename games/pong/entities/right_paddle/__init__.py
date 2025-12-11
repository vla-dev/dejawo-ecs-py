from dejawo_engine.ecs import (
    Entity,
    Sprite,
    SpriteRenderMode,
    Transform,
    Velocity,
    BoxCollider,
    Rigidbody
)
from dejawo_engine.utils import Vec3
from dejawo_engine.screen import Screen
from ...scripts.paddle_controller import PaddleController

# Right paddle (controlled by Arrow Up and Arrow Down keys)
right_paddle = Entity("RightPaddle")
right_paddle.add_tag("right_paddle")

right_paddle.add_component(
    Transform,
    position=Vec3(Screen.width - 45, Screen.height // 2 - 50, 0)  # Right side, centered vertically
)

right_paddle.add_component(
    Sprite,
    width=15,
    height=100,
    color=(177, 76, 187, 255),  # Pink paddle
    render_mode=SpriteRenderMode.FILLED_RECT,
    z_order=1
)

right_paddle.add_component(
    Velocity,
    velocity=Vec3(0, 0, 0)
)

# Add rigidbody with no gravity and locked X velocity
# Disable automatic collision resolution since we handle it manually in BallController
rigidbody = right_paddle.add_component(Rigidbody, gravity_scale=0.0)
rigidbody.lock_velocity_x = True  # Only move vertically
rigidbody.use_collision = False

right_paddle.add_component(
    BoxCollider,
    width=15,
    height=100
)

# Add paddle controller with Arrow keys controls
right_paddle.add_component(
    PaddleController,
    up_key="up",
    down_key="down",
    speed=300.0
)
