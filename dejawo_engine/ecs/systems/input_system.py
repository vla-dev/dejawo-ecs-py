from ..system import System
from dejawo_engine.input import EventType


class InputSystem(System):
    def __init__(self, renderer):
        super().__init__()
        self.renderer = renderer
        self.keys_pressed = set()
        self.keys_just_pressed = set()
        self.keys_just_released = set()
        self.quit_requested = False

    def update(self, dt: float):
        self.keys_just_pressed.clear()
        self.keys_just_released.clear()

        for event in self.renderer.poll_events():
            if event.type == EventType.QUIT:
                self.quit_requested = True
            elif event.type == EventType.KEY_DOWN:
                if event.key and event.key not in self.keys_pressed:
                    self.keys_just_pressed.add(event.key)
                    self.keys_pressed.add(event.key)
            elif event.type == EventType.KEY_UP:
                if event.key and event.key in self.keys_pressed:
                    self.keys_just_released.add(event.key)
                    self.keys_pressed.discard(event.key)

    def is_key_pressed(self, key: str) -> bool:
        return key in self.keys_pressed

    def is_key_just_pressed(self, key: str) -> bool:
        return key in self.keys_just_pressed

    def is_key_just_released(self, key: str) -> bool:
        return key in self.keys_just_released
