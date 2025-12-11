from pathlib import Path
from dejawo_engine.ecs import (
    Animation,
    AudioSource,
    ConvexPolygonCollider,
    Entity,
    Rigidbody,
    Sprite,
    SpriteAtlas,
    SpriteRenderMode,
    Transform,
    Velocity
)
from dejawo_engine.utils import Vec3
from ...scripts.bird_controller import BirdController

bird_texture = Path(__file__).resolve().parents[2] / "assets/bird.png"
wing_sound = Path(__file__).resolve().parents[2] / "assets/audio/wing.wav"
hit_sound = Path(__file__).resolve().parents[2] / "assets/audio/hit.wav"
die_sound = Path(__file__).resolve().parents[2] / "assets/audio/die.wav"
point_sound = Path(__file__).resolve().parents[2] / "assets/audio/point.wav"

bird = Entity("Bird")
bird.add_tag("player")

bird.add_component(
    Transform,
    position=Vec3(200, 300, 0) 
)
bird.add_component(
    Sprite,
    width=70, 
    height=45,
    color=(255, 255, 255, 255), 
    render_mode=SpriteRenderMode.FILLED_RECT, 
    z_order=2
)

sprite_atlas = bird.add_component(SpriteAtlas, texture_path=str(bird_texture))
sprite_atlas.add_frame(0, 0, 255, 180)   
sprite_atlas.add_frame(255, 0, 255, 180)  
sprite_atlas.add_frame(510, 0, 255, 180)  

bird.add_component(
    Animation,
    frame_duration=0.15, 
    loop=True,
    frame_sequence=[0, 1, 2], 
    playing=True
)

bird.add_component(
    Velocity,
    velocity=Vec3(0, 0, 0) 
)

rigidbody = bird.add_component(Rigidbody, gravity_scale=90.0)
rigidbody.lock_velocity_x = True  # Lock X velocity - bird has no horizontal velocity

# Add polygon collider for accurate collision detection
# Create an octagon shape that approximates the bird's body (70x45 sprite)
# Vertices in counter-clockwise order, forming a rounded bird-like shape
bird_vertices = [
    Vec3(15, 0, 0),      # Top front
    Vec3(55, 0, 0),      # Top back
    Vec3(70, 12, 0),     # Right top
    Vec3(70, 33, 0),     # Right bottom
    Vec3(55, 45, 0),     # Bottom back
    Vec3(15, 45, 0),     # Bottom front
    Vec3(0, 33, 0),      # Left bottom
    Vec3(0, 12, 0)       # Left top
]
bird.add_component(ConvexPolygonCollider, vertices=bird_vertices)

# Add audio source with sounds
audio_source = bird.add_component(AudioSource, volume=0.5)
audio_source.add_clip("jump", str(wing_sound))
audio_source.add_clip("hit", str(hit_sound))
audio_source.add_clip("die", str(die_sound))
audio_source.add_clip("point", str(point_sound))

script = bird.add_component(BirdController)