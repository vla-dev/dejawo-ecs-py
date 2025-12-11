import random
from dejawo_engine.ecs import ScriptComponent, Transform, Sprite
from dejawo_engine.screen import Screen
from dejawo_engine.utils import Vec3

# Grid configuration
GRID_SIZE = 20  # Each cell is 20x20 pixels


class FoodController(ScriptComponent):
    """
    Controls food spawning and detection.

    The food spawns at random grid positions that don't overlap with the snake.
    """

    def __init__(self):
        super().__init__()
        self.transform = None
        self.sprite = None

    def on_start(self):
        """Initialize the food controller."""
        self.transform = self.entity.get_component(Transform)
        self.sprite = self.entity.get_component(Sprite)

    def _get_grid_dimensions(self):
        """Get current grid dimensions based on screen size."""
        return Screen.width // GRID_SIZE, Screen.height // GRID_SIZE

    def spawn_food(self):
        """Spawn food at a random position that doesn't overlap with snake."""
        if not self.transform:
            return

        # Get current grid dimensions (must be calculated after Screen.set_dimensions)
        grid_width, grid_height = self._get_grid_dimensions()

        # Get snake positions to avoid (filter to only valid grid positions)
        snake_positions = self._get_snake_positions()

        # Filter snake positions to only include valid grid positions
        valid_snake_positions = set()
        for pos in snake_positions:
            x, y = pos
            if 0 <= x < grid_width and 0 <= y < grid_height:
                valid_snake_positions.add(pos)

        # Find valid positions
        valid_positions = []
        for x in range(grid_width):
            for y in range(grid_height):
                pos = (x, y)
                if pos not in valid_snake_positions:
                    valid_positions.append(pos)

        if not valid_positions:
            # No valid positions (snake fills entire screen - shouldn't happen in practice)
            print("WARNING: No valid positions for food!")
            return

        # Choose random position
        grid_x, grid_y = random.choice(valid_positions)

        # Double-check bounds before setting position
        grid_x = max(0, min(grid_x, grid_width - 1))
        grid_y = max(0, min(grid_y, grid_height - 1))

        # Convert grid position to pixel position
        self.transform.position.x = grid_x * GRID_SIZE
        self.transform.position.y = grid_y * GRID_SIZE

        # Make food visible
        if self.sprite:
            self.sprite.visible = True

        print(f"Food spawned at grid ({grid_x}, {grid_y}), pixel ({self.transform.position.x}, {self.transform.position.y})")

    def _get_snake_positions(self) -> set:
        """Get all grid positions occupied by snake segments."""
        snake_positions = set()

        snakes = self.entity.world.get_entities_by_tag("snake")
        if not snakes:
            return snake_positions

        snake = snakes[0]

        # Get positions directly from snake controller's segments list
        # (more reliable than reading from child entities which may not be updated yet)
        from .snake_controller import SnakeController
        snake_controller = snake.get_component(SnakeController)
        if snake_controller and snake_controller.segments:
            snake_positions = set(snake_controller.segments)

        return snake_positions

    def get_grid_position(self) -> tuple:
        """Get the current grid position of the food."""
        if not self.transform:
            return (0, 0)

        grid_x = int(self.transform.position.x // GRID_SIZE)
        grid_y = int(self.transform.position.y // GRID_SIZE)
        return (grid_x, grid_y)
