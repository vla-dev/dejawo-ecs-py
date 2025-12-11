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

# Left paddle (controlled by W and S keys)
left_paddle = Entity("LeftPaddle")
left_paddle.add_tag("left_paddle")

left_paddle.add_component(
    Transform,
    position=Vec3(30, Screen.height // 2 - 50, 0)  # Left side, centered vertically
)

left_paddle.add_component(
    Sprite,
    width=15,
    height=100,
    color=(76, 175, 80, 255),  # Green paddle
    render_mode=SpriteRenderMode.FILLED_RECT,
    z_order=1
)

left_paddle.add_component(
    Velocity,
    velocity=Vec3(0, 0, 0)
)

# Add rigidbody with no gravity and locked X velocity
# Disable automatic collision resolution since we handle it manually in BallController
rigidbody = left_paddle.add_component(Rigidbody, gravity_scale=0.0)
rigidbody.lock_velocity_x = True  # Only move vertically
rigidbody.use_collision = False

left_paddle.add_component(
    BoxCollider,
    width=15,
    height=100
)

# Add paddle controller with W/S controls
left_paddle.add_component(
    PaddleController,
    up_key="w",
    down_key="s",
    speed=300.0
)
