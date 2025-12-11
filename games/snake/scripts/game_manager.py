from enum import Enum
from dejawo_engine.ecs import ScriptComponent, InputSystem, Text
from dejawo_engine.time import Time


class GameState(Enum):
    """Game state enumeration."""
    IDLE = "idle"
    PLAYING = "playing"
    GAME_OVER = "game_over"


class GameManager(ScriptComponent):
    """
    Main game state machine controller for Snake.

    Manages three game states:
    - IDLE: Main menu (shows idle message, waits for Space)
    - PLAYING: Active gameplay
    - GAME_OVER: Game over screen (shows game over message, waits for Space to restart)
    """

    # Singleton instance for easy access from other scripts
    instance = None

    def __init__(self):
        super().__init__()
        self.current_state = GameState.IDLE
        self.input_system = None
        self.score_text = None
        self.idle_message = None
        self.gameover_message = None
        self.score = 0

        # Set singleton instance
        GameManager.instance = self

    def on_start(self):
        """Initialize the game controller."""
        # Get input system from world
        if self.entity.world:
            for system in self.entity.world.systems:
                if isinstance(system, InputSystem):
                    self.input_system = system
                    break

        # Get text components from children
        for child in self.entity.children:
            if child.name == "ScoreText":
                self.score_text = child.get_component(Text)
            elif child.name == "IdleMessage":
                self.idle_message = child.get_component(Text)
            elif child.name == "GameOverMessage":
                self.gameover_message = child.get_component(Text)

        # Start in IDLE state
        self.set_state(GameState.IDLE)

        print(f"Game Manager initialized in {self.current_state} state")

    def on_update(self, dt: float):
        """Update the game controller based on current state."""
        if not self.input_system:
            return

        if self.current_state == GameState.IDLE:
            # Wait for Space to start the game
            if self.input_system.is_key_just_pressed("space"):
                self.start_game()

        elif self.current_state == GameState.GAME_OVER:
            # Wait for Space to restart the game
            if self.input_system.is_key_just_pressed("space"):
                self.restart_game()

    def set_state(self, new_state: GameState):
        """
        Change the game state and update UI accordingly.

        Args:
            new_state: The new game state to transition to
        """
        if self.current_state == new_state:
            return

        print(f"Game state: {self.current_state.value} -> {new_state.value}")

        self.current_state = new_state

        # Update text visibility based on state
        if self.idle_message:
            self.idle_message.visible = (new_state == GameState.IDLE)

        if self.gameover_message:
            self.gameover_message.visible = (new_state == GameState.GAME_OVER)

    def start_game(self):
        """Start the game from IDLE state."""
        self.score = 0
        self._update_score_display()
        self.set_state(GameState.PLAYING)

        # Initialize snake
        from .snake_controller import SnakeController
        snakes = self.entity.world.get_entities_by_tag("snake")
        if snakes:
            snake = snakes[0]
            snake_controller = snake.get_component(SnakeController)
            if snake_controller:
                snake_controller.initialize_snake()

        # Spawn food
        from .food_controller import FoodController
        foods = self.entity.world.get_entities_by_tag("food")
        if foods:
            food = foods[0]
            food_controller = food.get_component(FoodController)
            if food_controller:
                food_controller.spawn_food()

    def add_score(self, points: int = 1):
        """Add points to the score."""
        self.score += points
        self._update_score_display()

    def _update_score_display(self):
        """Update the score text display."""
        if self.score_text:
            self.score_text.content = str(self.score)

    def trigger_game_over(self):
        """Trigger the game over state."""
        if self.current_state == GameState.PLAYING:
            # Update game over message with score
            if self.gameover_message:
                self.gameover_message.content = f"GAME OVER - Press SPACE to restart"

            self.set_state(GameState.GAME_OVER)

    def restart_game(self):
        """Restart the game from the beginning."""
        self.start_game()

    def is_playing(self) -> bool:
        """Check if the game is currently in the PLAYING state."""
        return self.current_state == GameState.PLAYING

    def is_idle(self) -> bool:
        """Check if the game is currently in the IDLE state."""
        return self.current_state == GameState.IDLE

    def is_game_over(self) -> bool:
        """Check if the game is currently in the GAME_OVER state."""
        return self.current_state == GameState.GAME_OVER
