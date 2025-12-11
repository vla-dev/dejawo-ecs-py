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
    Main game state machine controller for Pong.

    Manages three game states:
    - IDLE: Main menu (shows idle message, waits for Space)
    - PLAYING: Active gameplay
    - GAME_OVER: Game over screen (shows game over message, waits for Space to restart)
    """

    # Singleton instance for easy access from other scripts
    instance = None

    # Score to win
    WINNING_SCORE = 5

    def __init__(self):
        super().__init__()
        self.current_state = GameState.IDLE
        self.input_system = None
        self.score_text = None
        self.idle_message = None
        self.gameover_message = None
        self.left_score = 0
        self.right_score = 0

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
        Time.time_scale = 0.0
        self.set_state(GameState.IDLE)

        print(f"Game Manager initialized in {self.current_state} state")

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

        self.current_state = new_state

        # Update text visibility based on state
        if self.idle_message:
            self.idle_message.visible = (new_state == GameState.IDLE)

        if self.gameover_message:
            self.gameover_message.visible = (new_state == GameState.GAME_OVER)

        # Control time scale based on game state
        if new_state == GameState.PLAYING:
            Time.time_scale = 1.0  # Normal speed during gameplay
            # Launch the ball
            self._launch_ball()
        else:
            Time.time_scale = 0.0  # Pause physics/animations in IDLE and GAME_OVER

    def _launch_ball(self):
        """Launch the ball when entering PLAYING state."""
        balls = self.entity.world.get_entities_by_tag("ball")
        if balls:
            ball = balls[0]
            from .ball_controller import BallController
            ball_controller = ball.get_component(BallController)
            if ball_controller:
                ball_controller.launch_ball()

    def add_score_left(self):
        """Add a point to the left player."""
        self.left_score += 1
        self._update_score_display()

        # Check if game is over or just pause for next round
        if self.left_score >= self.WINNING_SCORE or self.right_score >= self.WINNING_SCORE:
            self.trigger_game_over()
        else:
            # Pause and wait for Space to start next round
            self.set_state(GameState.IDLE)

    def add_score_right(self):
        """Add a point to the right player."""
        self.right_score += 1
        self._update_score_display()

        # Check if game is over or just pause for next round
        if self.left_score >= self.WINNING_SCORE or self.right_score >= self.WINNING_SCORE:
            self.trigger_game_over()
        else:
            # Pause and wait for Space to start next round
            self.set_state(GameState.IDLE)

    def _update_score_display(self):
        """Update the score text display."""
        if self.score_text:
            self.score_text.content = f"{self.left_score} - {self.right_score}"

    def trigger_game_over(self):
        """Trigger the game over state."""
        if self.current_state == GameState.PLAYING:
            # Update game over message with winner
            if self.gameover_message:
                if self.left_score >= self.WINNING_SCORE:
                    self.gameover_message.content = "LEFT PLAYER WINS! - Press SPACE"
                else:
                    self.gameover_message.content = "RIGHT PLAYER WINS! - Press SPACE"

            self.set_state(GameState.GAME_OVER)

    def restart_game(self):
        """Restart the game from the beginning."""
        # Reset scores
        self.left_score = 0
        self.right_score = 0
        self._update_score_display()

        # Reset all paddles
        left_paddles = self.entity.world.get_entities_by_tag("left_paddle")
        right_paddles = self.entity.world.get_entities_by_tag("right_paddle")

        for paddle in left_paddles + right_paddles:
            from .paddle_controller import PaddleController
            paddle_controller = paddle.get_component(PaddleController)
            if paddle_controller:
                paddle_controller.reset()

        # Reset ball
        balls = self.entity.world.get_entities_by_tag("ball")
        if balls:
            ball = balls[0]
            from .ball_controller import BallController
            ball_controller = ball.get_component(BallController)
            if ball_controller:
                ball_controller.reset()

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
