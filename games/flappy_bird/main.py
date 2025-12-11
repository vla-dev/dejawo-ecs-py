import sys
from dejawo_engine.renderer import Renderer, SDL2Pipeline
from dejawo_engine.screen import Screen
from dejawo_engine.ecs import (
    AudioSystem,
    World,
    InputSystem,
    PhysicsSystem,
    RenderSystem,
    AnimationSystem,
    ScriptSystem,
    DebugGizmo,
    DebugRenderSystem,
    TextRenderSystem
)

from .entities import bird, background, base, pipes, game_manager

# Debug configuration - set to True to enable debug gizmos
DEBUG = False

def run():
    Screen.set_dimensions(800, 600)

    window = SDL2Pipeline.window("Flappy Bird", size=(Screen.width, Screen.height))
    renderer = Renderer(window, SDL2Pipeline)
    renderer.set_clear_color(0x333333)

    world = World()

    world.add_system(PhysicsSystem())
    world.add_system(AnimationSystem())
    world.add_system(ScriptSystem())
    world.add_system(RenderSystem(renderer))
    world.add_system(TextRenderSystem(renderer))
    world.add_system(DebugRenderSystem(renderer, enabled=DEBUG))

    input_system = InputSystem(renderer)
    world.add_system(input_system)
    
    audio_system = AudioSystem()
    world.add_system(audio_system)

    world.add_entity(background)
    world.add_entity(base)
    world.add_entity(pipes)
    world.add_entity(bird)
    world.add_entity(game_manager)

    world.initialize()

    if DEBUG:
        bird.add_component(DebugGizmo, enabled=True, color=(0, 255, 0, 255)) 

        for child in base.children:
            child.add_component(DebugGizmo, enabled=True, color=(255, 0, 0, 255))

        for child in pipes.children:
            child.add_component(DebugGizmo, enabled=True, color=(0, 255, 255, 255))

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