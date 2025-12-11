from pathlib import Path
from dejawo_engine.ecs import (
    AudioSource,
    Entity,
    Sprite,
    SpriteRenderMode,
    Transform,
    Velocity,
    CircleCollider,
    Rigidbody
)
from dejawo_engine.utils import Vec3
from dejawo_engine.screen import Screen
from ...scripts.ball_controller import BallController

# Audio paths
paddle_hit_audio_path = Path(__file__).resolve().parents[2] / "assets" / "paddle_hit.wav"
die_audio_path = Path(__file__).resolve().parents[2] / "assets" / "die.wav"

# Ball entity
ball = Entity("Ball")
ball.add_tag("ball")

ball.add_component(
    Transform,
    position=Vec3(Screen.width // 2 - 10, Screen.height // 2 - 10, 0)  # Center of screen
)

ball.add_component(
    Sprite,
    width=20,
    height=20,
    color=(255, 255, 255, 255),  # White ball
    render_mode=SpriteRenderMode.FILLED_CIRCLE,
    z_order=2
)

# Add audio source for game sounds
ball.add_component(
    AudioSource,
    clips={
        "hit": str(paddle_hit_audio_path),
        "die": str(die_audio_path)
        },
    volume=0.3
)

ball.add_component(
    Velocity,
    velocity=Vec3(0, 0, 0)  # Will be set by BallController
)

# Add rigidbody with no gravity - ball can move freely in X and Y
# Disable automatic collision resolution since we handle it manually in BallController
ball_rigidbody = ball.add_component(Rigidbody, gravity_scale=0.0)
ball_rigidbody.use_collision = False

ball.add_component(
    CircleCollider,
    radius=10,
    offset=Vec3(10, 10, 0)  # Offset to center of sprite (since sprites are drawn from top-left)
)

ball.add_component(BallController)
