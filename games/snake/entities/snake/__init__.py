from pathlib import Path
from dejawo_engine.ecs import Entity, AudioSource
from dejawo_engine.screen import Screen
from ...scripts.snake_controller import SnakeController

# Grid configuration
GRID_SIZE = 20  # Each cell is 20x20 pixels
SNAKE_COLOR = (0, 255, 0, 255)  # Green

# Calculate starting position (center of screen)
start_x = (Screen.width // 2 // GRID_SIZE) * GRID_SIZE
start_y = (Screen.height // 2 // GRID_SIZE) * GRID_SIZE

# Audio paths
pick_food_audio_path = Path(__file__).resolve().parents[2] / "assets" / "pick_food.wav"
die_audio_path = Path(__file__).resolve().parents[2] / "assets" / "die.wav"

# Snake entity (parent)
snake = Entity("Snake")
snake.add_tag("snake")

# Add audio source for game sounds
snake.add_component(
    AudioSource,
    clips={
        "pick_food": str(pick_food_audio_path), 
        "die": str(die_audio_path)
        },
    volume=1.0
)

# Add snake controller
snake.add_component(SnakeController)

# Initial snake segments will be created by SnakeController
# Starting with 3 segments moving right
