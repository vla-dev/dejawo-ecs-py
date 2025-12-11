from dejawo_engine.ecs import ScriptComponent, InputSystem, Velocity, Transform, Sprite
from dejawo_engine.screen import Screen


class PaddleController(ScriptComponent):
    """
    Controls paddle movement based on keyboard input.

    Attributes:
        up_key: Key to move paddle up (e.g., "w" or "up")
        down_key: Key to move paddle down (e.g., "s" or "down")
        speed: Movement speed of the paddle
    """

    def __init__(self, up_key: str = "w", down_key: str = "s", speed: float = 300.0):
        super().__init__()
        self.up_key = up_key
        self.down_key = down_key
        self.speed = speed
        self.input_system = None
        self.velocity = None
        self.transform = None
        self.initial_position = None

    def on_start(self):
        """Initialize the paddle controller."""
        # Get input system from world
        if self.entity.world:
            for system in self.entity.world.systems:
                if isinstance(system, InputSystem):
                    self.input_system = system
                    break

        # Get velocity and transform components
        self.velocity = self.entity.get_component(Velocity)
        self.transform = self.entity.get_component(Transform)

        # Store initial position for reset
        if self.transform:
            self.initial_position = self.transform.position.copy()

    def on_update(self, dt: float):
        """Update paddle movement based on input."""
        if not self.input_system or not self.velocity:
            return

        # Get game manager to check state
        from .game_manager import GameManager
        game_manager = GameManager.instance

        # Only allow movement during PLAYING state
        if not game_manager or not game_manager.is_playing():
            self.velocity.velocity.y = 0
            return

        # Handle input
        if self.input_system.is_key_pressed(self.up_key):
            self.velocity.velocity.y = -self.speed
        elif self.input_system.is_key_pressed(self.down_key):
            self.velocity.velocity.y = self.speed
        else:
            self.velocity.velocity.y = 0

        # Clamp paddle position to screen bounds
        if self.transform:
            sprite = self.entity.get_component(Sprite)
            paddle_height = sprite.height if sprite else 100

            if self.transform.position.y < 0:
                self.transform.position.y = 0
                self.velocity.velocity.y = 0
            elif self.transform.position.y + paddle_height > Screen.height:
                self.transform.position.y = Screen.height - paddle_height
                self.velocity.velocity.y = 0

    def reset(self):
        """Reset paddle to initial position."""
        if self.transform and self.initial_position:
            self.transform.position = self.initial_position.copy()
        if self.velocity:
            self.velocity.velocity.y = 0
