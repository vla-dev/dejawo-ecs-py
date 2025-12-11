import sys
from dejawo_engine.renderer import Renderer, SDL2Pipeline
from dejawo_engine.renderer.pipelines.SDL2Pipeline import EventType
from dejawo_engine.ecs import (
    World,
    RenderSystem,
    AnimationSystem,
    ScriptSystem,
)

def run():
    # Create window and renderer
    window = SDL2Pipeline.window("Flappy Bird", size=(800, 600))
    # Disable V-Sync for unlimited FPS (set vsync to True to cap at monitor refresh rate)
    renderer = Renderer(window, SDL2Pipeline)

    # Set a gray background color so we can see if rendering is working
    renderer.set_clear_color(0x333333)

    # Create ECS world
    world = World()

    # Add systems
    world.add_system(AnimationSystem())
    world.add_system(ScriptSystem())
    world.add_system(RenderSystem(renderer))

    # Game loop
    running = True
    frame_count = 0
    fps_timer = 0.0
    fps_counter = 0
    current_fps = 0

    def update_game(dt):
        nonlocal frame_count, fps_timer, fps_counter, current_fps
        frame_count += 1
        fps_counter += 1
        fps_timer += dt

        # Calculate FPS every second
        if fps_timer >= 1.0:
            current_fps = fps_counter
            print(f"FPS: {current_fps}")
            fps_counter = 0
            fps_timer = 0.0

        # Update world (runs all systems, including the bounce script)
        world.update(dt)

    while running:
        # Poll events
        for event in renderer.poll_events():
            if event.type == EventType.QUIT:
                running = False
                break

        # Update and render
        renderer.update(update_game)

    # Cleanup
    renderer.dispose()
    return 0


if __name__ == "__main__":
    sys.exit(run())