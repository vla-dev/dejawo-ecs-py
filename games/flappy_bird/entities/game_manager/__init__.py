from pathlib import Path
from dejawo_engine.ecs import Entity, Transform, Sprite, AudioSource, Text
from dejawo_engine.utils import Vec3
from dejawo_engine.screen import Screen
from ...scripts.game_manager import GameManager

# Paths to UI sprites
message_sprite_path = Path(__file__).resolve().parents[2] / "assets" / "message.png"
gameover_sprite_path = Path(__file__).resolve().parents[2] / "assets" / "gameover.png"

# Path to audio
swoosh_audio_path = Path(__file__).resolve().parents[2] / "assets" / "audio" / "swoosh.wav"

# Create the game manager entity
game_manager = Entity("GameManager")
game_manager.add_tag("game_manager")
game_manager.add_component(Transform, position=Vec3(0, 0, 0))

# Add the GameManager script
game_manager.add_component(GameManager)

# Add audio source for state transition sounds
game_manager.add_component(
    AudioSource,
    clips={"swoosh": str(swoosh_audio_path)},
    volume=1.0
)

# Create child entity for the message sprite (shown in IDLE state)
message_screen = Entity("MessageSprite")
message_screen.add_component(
    Transform,
    position=Vec3(262, 100, 0)  # Centered on 800x600 screen
)
message_sprite = message_screen.add_component(
    Sprite,
    texture_path=str(message_sprite_path),
    width=276,  # 1.5x original size (184x267)
    height=400,
    z_order=99
)
message_sprite.visible = True  # Will be controlled by GameManager
game_manager.add_child(message_screen)

# Create child entity for the game over sprite (shown in GAME_OVER state)
gameover_screen = Entity("GameOverSprite")
gameover_screen.add_component(
    Transform,
    position=Vec3(304, 250, 0)  # Center horizontally, middle of screen
)
gameover_sprite = gameover_screen.add_component(
    Sprite,
    texture_path=str(gameover_sprite_path),
    width=192,
    height=42,
    z_order=99
)
gameover_sprite.visible = False  # Will be controlled by GameManager
game_manager.add_child(gameover_screen)

# Create child entity for the score text
score_text = Entity("ScoreText")
font_path = Path(__file__).resolve().parents[2] / "assets" / "font" / "flappy-font.ttf"
score_text.add_component(
    Transform,
    position=Vec3(Screen.width // 2 - 24, 50, 0)  # Rough centering, will be updated
)
score_text.add_component(
    Text,
    content="0",
    font_path=str(font_path),
    font_size=48,
    color=(255, 255, 255),
    visible=True
)
game_manager.add_child(score_text)
