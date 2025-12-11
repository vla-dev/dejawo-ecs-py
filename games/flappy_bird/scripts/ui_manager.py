from pathlib import Path
from dejawo_engine.ecs import ScriptComponent
from dejawo_engine.screen import Screen
from .game_manager import GameManager


class UIManager(ScriptComponent):
    """Manages UI rendering including score display."""

    def __init__(self):
        super().__init__()
        self.font_path = None
        self.font_size = 48
        self.renderer = None

    def on_start(self):
        """Initialize the UI manager."""
        # Get font path
        self.font_path = str(Path(__file__).resolve().parents[1] / "assets" / "font" / "flappy-font.ttf")

        # Get renderer from world
        for system in self.entity.world.systems:
            if hasattr(system, 'renderer'):
                self.renderer = system.renderer
                break

    def on_update(self, dt):
        """Render the score on screen."""
        if not self.renderer or not hasattr(self.renderer, 'pipeline'):
            return

        game_manager = GameManager.instance
        if not game_manager:
            return

        # Get pipeline
        pipeline = self.renderer.pipeline

        # Render score at top center
        score_text = str(game_manager.score)

        # Position score at top center of screen
        # We'll render it and let the pipeline handle caching
        x = Screen.width // 2 - (len(score_text) * self.font_size // 4)  # Rough centering
        y = 50

        # Draw the score using pipeline's draw_text method
        pipeline.draw_text(score_text, x, y, self.font_path, self.font_size, color=(255, 255, 255))
