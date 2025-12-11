from dejawo_engine.ecs import ScriptComponent, InputSystem, AudioSource, Entity, Sprite, SpriteRenderMode, Transform
from dejawo_engine.screen import Screen
from dejawo_engine.utils import Vec3

# Grid configuration
GRID_SIZE = 20  # Each cell is 20x20 pixels
SNAKE_COLOR = (0, 255, 0, 255)  # Green
MOVE_INTERVAL = 0.15  # Time between moves in seconds


class Direction:
    """Direction constants."""
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


class SnakeController(ScriptComponent):
    """
    Controls snake movement, growth, and collision detection.

    The snake moves in a grid-based manner, with each segment following the previous one.
    """

    def __init__(self):
        super().__init__()
        self.input_system = None
        self.audio_source = None
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.move_timer = 0.0
        self.segments = []  # List of (grid_x, grid_y) positions
        self.grow_pending = 0  # Number of segments to grow

    def on_start(self):
        """Initialize the snake controller."""
        # Get input system from world
        if self.entity.world:
            for system in self.entity.world.systems:
                if isinstance(system, InputSystem):
                    self.input_system = system
                    break

        # Get audio source from entity
        self.audio_source = self.entity.get_component(AudioSource)

    def initialize_snake(self):
        """Initialize snake with starting segments."""
        # Clear existing segment entities - destroy them completely
        for child in list(self.entity.children):
            # Remove from world if it's in a world
            if child.world:
                child.world.remove_entity(child)
            # Remove from parent
            self.entity.remove_child(child)

        # Clear segment position list
        self.segments.clear()

        # Calculate starting position (center of screen)
        start_x = (Screen.width // 2 // GRID_SIZE)
        start_y = (Screen.height // 2 // GRID_SIZE)

        # Create initial 3 segments (head and 2 body parts) moving right
        self.segments = [
            (start_x, start_y),      # Head
            (start_x - 1, start_y),  # Body 1
            (start_x - 2, start_y)   # Body 2
        ]

        # Reset direction
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.move_timer = 0.0
        self.grow_pending = 0

        # Create visual entities for segments
        self._create_segment_entities()

        print(f"Snake initialized with {len(self.segments)} segments at position ({start_x}, {start_y})")

    def on_update(self, dt: float):
        """Update snake movement and handle input."""
        # Get game manager to check state
        from .game_manager import GameManager
        game_manager = GameManager.instance

        if not game_manager or not game_manager.is_playing():
            return

        # Handle input for direction change
        self._handle_input()

        # Update move timer
        self.move_timer += dt

        # Move snake at fixed intervals
        if self.move_timer >= MOVE_INTERVAL:
            self.move_timer = 0.0
            self._move_snake()

    def _handle_input(self):
        """Handle directional input from arrow keys."""
        if not self.input_system:
            return

        # Prevent 180-degree turns (can't go directly opposite direction)
        if self.input_system.is_key_pressed("up") and self.direction != Direction.DOWN:
            self.next_direction = Direction.UP
        elif self.input_system.is_key_pressed("down") and self.direction != Direction.UP:
            self.next_direction = Direction.DOWN
        elif self.input_system.is_key_pressed("left") and self.direction != Direction.RIGHT:
            self.next_direction = Direction.LEFT
        elif self.input_system.is_key_pressed("right") and self.direction != Direction.LEFT:
            self.next_direction = Direction.RIGHT

    def _move_snake(self):
        """Move the snake one grid cell in the current direction."""
        if not self.segments:
            return

        # Update direction
        self.direction = self.next_direction

        # Calculate new head position
        head_x, head_y = self.segments[0]
        new_head_x = head_x + self.direction[0]
        new_head_y = head_y + self.direction[1]

        # Check for wall collision
        grid_width = Screen.width // GRID_SIZE
        grid_height = Screen.height // GRID_SIZE

        if new_head_x < 0 or new_head_x >= grid_width or new_head_y < 0 or new_head_y >= grid_height:
            self._handle_death("Hit wall")
            return

        # Check for self collision
        if (new_head_x, new_head_y) in self.segments:
            self._handle_death("Hit self")
            return
    
        # Check for food collision
        food_eaten = self._check_food_collision(new_head_x, new_head_y)

        if food_eaten:
            self.grow_pending += 1

            # Play sound
            if self.audio_source:
                self.audio_source.play("pick_food")

            # Add score
            from .game_manager import GameManager
            game_manager = GameManager.instance
            if game_manager:
                game_manager.add_score(1)

        # Move snake
        self.segments.insert(0, (new_head_x, new_head_y))

        # Remove tail unless growing
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.segments.pop()

        # Validate all segments are within bounds (debug safety check)
        grid_width = Screen.width // GRID_SIZE
        grid_height = Screen.height // GRID_SIZE
        self.segments = [(x, y) for x, y in self.segments
                         if 0 <= x < grid_width and 0 <= y < grid_height]

        # Spawn new food AFTER moving snake (so snake positions are current)
        if food_eaten:
            foods = self.entity.world.get_entities_by_tag("food")
            if foods:
                from .food_controller import FoodController
                food_controller = foods[0].get_component(FoodController)
                if food_controller:
                    food_controller.spawn_food()

        # Update visual representation
        self._update_segment_entities()

    def _check_food_collision(self, grid_x: int, grid_y: int) -> bool:
        """Check if the snake head collides with food."""
        foods = self.entity.world.get_entities_by_tag("food")
        if not foods:
            return False

        from .food_controller import FoodController
        food_controller = foods[0].get_component(FoodController)
        if not food_controller:
            return False

        food_pos = food_controller.get_grid_position()
        return (grid_x, grid_y) == food_pos

    def _handle_death(self, reason: str):
        """Handle snake death."""
        print(f"Snake died: {reason}")

        if self.audio_source:
            self.audio_source.play("die")

        from .game_manager import GameManager
        game_manager = GameManager.instance
        if game_manager:
            game_manager.trigger_game_over()

    def _create_segment_entities(self):
        """Create visual entities for all segments."""
        # First, destroy all existing children completely
        for child in list(self.entity.children):
            # Remove from world if it's in a world
            if child.world:
                child.world.remove_entity(child)
            # Remove from parent
            self.entity.remove_child(child)

        # Now create new segments
        for i, (grid_x, grid_y) in enumerate(self.segments):
            segment = Entity(f"Segment{i}")

            segment.add_component(
                Transform,
                position=Vec3(grid_x * GRID_SIZE, grid_y * GRID_SIZE, 0)
            )

            segment.add_component(
                Sprite,
                width=GRID_SIZE,
                height=GRID_SIZE,
                color=SNAKE_COLOR,
                render_mode=SpriteRenderMode.FILLED_RECT,
                z_order=2
            )

            self.entity.add_child(segment)

    def _update_segment_entities(self):
        """Update positions of existing segment entities."""
        # If we have more segments than entities, create new ones
        while len(self.entity.children) < len(self.segments):
            i = len(self.entity.children)
            segment = Entity(f"Segment{i}")

            segment.add_component(
                Transform,
                position=Vec3(0, 0, 0)
            )

            segment.add_component(
                Sprite,
                width=GRID_SIZE,
                height=GRID_SIZE,
                color=SNAKE_COLOR,
                render_mode=SpriteRenderMode.FILLED_RECT,
                z_order=2
            )

            self.entity.add_child(segment)

        # Update positions of all segment entities
        for i, (grid_x, grid_y) in enumerate(self.segments):
            if i < len(self.entity.children):
                segment = self.entity.children[i]
                transform = segment.get_component(Transform)
                if transform:
                    transform.position.x = grid_x * GRID_SIZE
                    transform.position.y = grid_y * GRID_SIZE
