# dejawo-ecs-py

**dejawo-ecs-py** is a lightweight and minimalistic Python game engine featuring a built-in **Entity Component System (ECS)**. It is designed as a simple and accessible foundation for learning ECS architecture or building compact 2D games in Python.

## 🚀 Features

* **Built-in rendering pipeline** powered by **py-sdl2** for windowing, input, and drawing.

* **Minimal ECS implementation** — clean, easy to understand, and extend.

* **Lightweight architecture** — no heavy dependencies.

* **Straightforward API** suitable for beginners and hobby projects.

* **Built-in game loop** with system updates and entity management.

* **3 included game examples** demonstrating real usage.

## 🎮 Included Game Examples

The project comes with three fully working sample games showcasing ECS patterns:

### 🐍 Snake

A classic grid-based snake game where both movement and collision are handled through ECS systems.

### 🏓 Pong

A simple two‑paddle pong game highlighting physics updates and input handling.


### 🐤 Flappy Bird

A side‑scrolling game demonstrating entity spawning, gravity simulation, and simple obstacle logic.


## 📦 Installation

From source:

```bash
git clone https://github.com/your/repo.git
cd dejawo-ecs-py
pip install -e .
```

## ▶️ Running the Examples

Each example is located in the `examples/` directory.

```bash
python3 -m games.snake.main
python3 -m games.pong.main
python3 -m games.flappy_bird.main
```

## 🧱 Project Structure

```
dejawo_ecs_py/
├── dejawo_engine/              # Core ECS implementation
└── games/                      # Snake, Pong, Flappy Bird
```

## 🔧 Creating Your Own Game

1. Create entities with components.
2. Implement systems to process your components.
3. Register systems in the engine.
4. Run the main loop.

A minimal example:

```python
import sys
from dejawo_engine.renderer import Renderer, SDL2Pipeline
from dejawo_engine.renderer.pipelines.SDL2Pipeline import EventType
from dejawo_engine.screen import Screen
from dejawo_engine.utils import Vec3
from dejawo_engine.ecs import (
    World,
    RenderSystem,
    ScriptSystem,
    Transform
)

def run():
    Screen.set_dimensions(800, 600)
    window = SDL2Pipeline.window("My Game", size=(Screen.width, Screen.height))
    
    renderer = Renderer(window, SDL2Pipeline)
    renderer.set_clear_color(0x333333)

    world = World()

    # Adding systems
    world.add_system(ScriptSystem())
    world.add_system(RenderSystem(renderer))

    # Adding entities
    player = Entity("Player")
    player.add_tag("player")

    player.add_component(
        Transform,
        position=Vec3(200, 300, 0) 
    )

    world.add_entity(player)

    def update_game(dt):
        world.update(dt)

    while running:
        for event in renderer.poll_events():
            if event.type == EventType.QUIT:
                running = False
                break

        renderer.update(update_game)

    renderer.dispose()
    return 0


if __name__ == "__main__":
    sys.exit(run())
```