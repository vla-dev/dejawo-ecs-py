import sys
from dejawo_engine.renderer import Renderer, SDL2Pipeline
from dejawo_engine.screen import Screen
from dejawo_engine.ecs import (
    World,
    InputSystem,
    AudioSystem,
    PhysicsSystem,
    RenderSystem,
    ScriptSystem,
    TextRenderSystem,
    DebugGizmo,
    DebugRenderSystem
)

from .entities import left_paddle, right_paddle, ball, game_manager

# Debug configuration - set to True to enable debug gizmos
DEBUG = False

def run():
    Screen.set_dimensions(800, 600)

    window = SDL2Pipeline.window("Pong", size=(Screen.width, Screen.height))
    renderer = Renderer(window, SDL2Pipeline)
    renderer.set_clear_color(0x000000)  # Black background

    world = World()

    world.add_system(PhysicsSystem())
    world.add_system(ScriptSystem())
    world.add_system(RenderSystem(renderer))
    world.add_system(TextRenderSystem(renderer))
    world.add_system(DebugRenderSystem(renderer, enabled=DEBUG))

    input_system = InputSystem(renderer)
    world.add_system(input_system)

    audio_system = AudioSystem()
    world.add_system(audio_system)

    world.add_entity(left_paddle)
    world.add_entity(right_paddle)
    world.add_entity(ball)
    world.add_entity(game_manager)

    world.initialize()

    if DEBUG:
        # Add debug gizmos for ball and paddles
        ball.add_component(DebugGizmo, enabled=True, color=(0, 255, 0, 255))  # Green for ball
        left_paddle.add_component(DebugGizmo, enabled=True, color=(255, 0, 0, 255))  # Red for left paddle
        right_paddle.add_component(DebugGizmo, enabled=True, color=(255, 0, 0, 255))  # Red for right paddle

    running = True

    def update_game(dt):
        world.update(dt)

    while running:
        if input_system.quit_requested:
            running = False
            break

        renderer.update(update_game)

    renderer.dispose()
    return 0


if __name__ == "__main__":
    sys.exit(run())
