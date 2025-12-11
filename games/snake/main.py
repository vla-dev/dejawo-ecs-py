import sys
from dejawo_engine.renderer import Renderer, SDL2Pipeline
from dejawo_engine.screen import Screen
from dejawo_engine.ecs import (
    World,
    InputSystem,
    RenderSystem,
    ScriptSystem,
    TextRenderSystem,
    AudioSystem,
    DebugGizmo,
    DebugRenderSystem
)

from .entities import snake, food, game_manager

# Debug configuration - set to True to enable debug gizmos
DEBUG = False

def run():
    Screen.set_dimensions(600, 600)

    window = SDL2Pipeline.window("Snake", size=(Screen.width, Screen.height))
    renderer = Renderer(window, SDL2Pipeline)
    renderer.set_clear_color(0x1a1a1a)  # Dark gray background

    world = World()

    world.add_system(ScriptSystem())
    world.add_system(RenderSystem(renderer))
    world.add_system(TextRenderSystem(renderer))
    world.add_system(DebugRenderSystem(renderer, enabled=DEBUG))

    input_system = InputSystem(renderer)
    world.add_system(input_system)

    audio_system = AudioSystem()
    world.add_system(audio_system)

    world.add_entity(snake)
    world.add_entity(food)
    world.add_entity(game_manager)

    world.initialize()

    if DEBUG:
        # Add debug gizmos for snake head and food
        if snake.children:
            snake.children[0].add_component(DebugGizmo, enabled=True, color=(0, 255, 0, 255))
        food.add_component(DebugGizmo, enabled=True, color=(255, 0, 0, 255))

    running = True

    def update_game(dt):
        world.update(dt)

    while running:
        if input_system.quit_requested:
            running = False
            break

        renderer.update(update_game)

    audio_system.dispose()
    renderer.dispose()
    return 0


if __name__ == "__main__":
    sys.exit(run())
