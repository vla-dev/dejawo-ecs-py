from ..system import System
from ..components import Lifetime


class LifetimeSystem(System):
    def __init__(self):
        super().__init__()
        self.set_required_components(Lifetime)

    def update(self, dt: float):
        for entity in self.get_entities():
            lifetime = entity.get_component(Lifetime)

            lifetime.elapsed += dt

            if lifetime.is_expired():
                entity.destroy()
