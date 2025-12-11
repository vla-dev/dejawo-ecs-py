from pathlib import Path
from dejawo_engine.ecs import Entity, Text, Transform
from dejawo_engine.utils import Vec3
from dejawo_engine.screen import Screen
from ...scripts.game_manager import GameManager

# Path to PressStart2P font
font_path = Path(__file__).resolve().parents[2] / "assets" / "PressStart2P-Regular.ttf"

# Game Manager entity
game_manager = Entity("GameManager")
game_manager.add_tag("game_manager")

# Add the GameManager script
game_manager.add_component(GameManager)

# Create child entity for the score text
score_text = Entity("ScoreText")
score_text.add_component(
    Transform,
    position=Vec3(20, 20, 0)  # Top left
)
score_text.add_component(
    Text,
    content="0",
    font_path=str(font_path),
    font_size=28,
    color=(255, 255, 255),
    visible=True
)
game_manager.add_child(score_text)

# Create child entity for the idle message
idle_message = Entity("IdleMessage")
idle_message.add_component(
    Transform,
    position=Vec3(Screen.width // 2 - 210, Screen.height // 2, 0)
)
idle_message.add_component(
    Text,
    content="Press SPACE to start",
    font_path=str(font_path),
    font_size=12,
    color=(255, 255, 255),
    visible=True
)
game_manager.add_child(idle_message)

# Create child entity for the game over message
gameover_message = Entity("GameOverMessage")
gameover_message.add_component(
    Transform,
    position=Vec3(Screen.width // 2 - 280, Screen.height // 2, 0)
)
gameover_message.add_component(
    Text,
    content="GAME OVER - Press SPACE",
    font_path=str(font_path),
    font_size=12,
    color=(255, 255, 255),
    visible=False
)
game_manager.add_child(gameover_message)
