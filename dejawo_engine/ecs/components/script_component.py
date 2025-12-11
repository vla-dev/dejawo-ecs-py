from ..component import Component
from ..entity import Entity;


class ScriptComponent(Component):
    def __init__(self):
        super().__init__()

    def on_start(self):
        pass

    def on_update(self, dt: float):
        pass

    def on_destroy(self):
        pass

    def on_collision_enter(self, other: Entity):
        pass

    def on_collision_stay(self, other: Entity):
        pass

    def on_trigger_enter(self, other: Entity):
        pass

    def on_trigger_stay(self, other: Entity):
        pass