from enum import Enum
from dejawo_engine.ecs import ScriptComponent, Sprite, InputSystem, AudioSource, Text
from dejawo_engine.time import Time


class GameState(Enum):
    """Game state enumeration."""
    IDLE = "idle"
    PLAYING = "playing"
    GAME_OVER = "game_over"


class GameManager(ScriptComponent):
    """
    Main game state machine controller.

    Manages three game states:
    - IDLE: Main menu (shows message sprite, waits for Space)
    - PLAYING: Active gameplay
    - GAME_OVER: Game over screen (shows gameover sprite, waits for Space to restart)
    """

    # Singleton instance for easy access from other scripts
    instance = None

    def __init__(self):
        super().__init__()
        self.current_state = GameState.IDLE
        self.input_system = None
        self.message_sprite = None
        self.gameover_sprite = None
        self.score_text = None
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

        # Get sprite components (should be on child entities)
        # We'll look for children named "MessageSprite", "GameOverSprite", and "ScoreText"
        for child in self.entity.children:
            if child.name == "MessageSprite":
                self.message_sprite = child.get_component(Sprite)
            elif child.name == "GameOverSprite":
                self.gameover_sprite = child.get_component(Sprite)
            elif child.name == "ScoreText":
                self.score_text = child.get_component(Text)

        # Start in IDLE state
        Time.time_scale = 0.0
        self.set_state(GameState.IDLE)

        print(f"GameController initialized in {self.current_state} state")

    def on_update(self, dt: float):
        """Update the game controller based on current state."""
        if not self.input_system:
            return

        if self.current_state == GameState.IDLE:
            # Wait for Space to start the game
            if self.input_system.is_key_just_pressed("space"):
                self.set_state(GameState.PLAYING)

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

        # Play swoosh sound when transitioning to IDLE or PLAYING
        if new_state in (GameState.IDLE, GameState.PLAYING):
            audio_source = self.entity.get_component(AudioSource)
            if audio_source:
                audio_source.play("swoosh")

        self.current_state = new_state

        # Update sprite visibility based on state
        if self.message_sprite:
            self.message_sprite.visible = (new_state == GameState.IDLE)

        if self.gameover_sprite:
            self.gameover_sprite.visible = (new_state == GameState.GAME_OVER)

        # Control time scale based on game state
        if new_state == GameState.PLAYING:
            Time.time_scale = 1.0  # Normal speed during gameplay
        else:
            Time.time_scale = 0.0  # Pause physics/animations in IDLE and GAME_OVER

    def trigger_game_over(self):
        """Trigger the game over state (called from collision scripts, etc.)."""
        if self.current_state == GameState.PLAYING:
            self.set_state(GameState.GAME_OVER)

    def add_score(self, points: int = 1):
        """Add points to the score."""
        self.score += points
        print(f"Score: {self.score}")

        # Update score text
        if self.score_text:
            self.score_text.content = str(self.score)

    def restart_game(self):
        """Restart the game from the beginning."""
        # Reset score
        self.score = 0

        # Update score text
        if self.score_text:
            self.score_text.content = "0"

        # Find and reset the bird
        [bird] = self.entity.world.get_entities_by_tag("player")

        if bird:
            from .bird_controller import BirdController
            bird_controller = bird.get_component(BirdController)

            if bird_controller:
                bird_controller.reset()

        # Reset all pipes to their initial positions
        pipe_tiles = self.entity.world.get_entities_by_tag("pipe-tile")
        for pipe in pipe_tiles:
            from .pipes_scroll import PipesScroll
            pipe_scroll = pipe.get_component(PipesScroll)
            if pipe_scroll:
                pipe_scroll.reset()

        # TODO: Reset score, etc.

        # Go back to IDLE state
        self.set_state(GameState.IDLE)

    def is_playing(self) -> bool:
        """Check if the game is currently in the PLAYING state."""
        return self.current_state == GameState.PLAYING

    def is_idle(self) -> bool:
        """Check if the game is currently in the IDLE state."""
        return self.current_state == GameState.IDLE

    def is_game_over(self) -> bool:
        """Check if the game is currently in the GAME_OVER state."""
        return self.current_state == GameState.GAME_OVER
