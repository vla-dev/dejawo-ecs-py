from ..component import Component
from dejawo_engine.utils import Vec3


class Velocity(Component):
    def __init__(self, velocity: Vec3 = None):
        super().__init__()
        self.velocity = velocity if velocity is not None else Vec3(0, 0, 0)

    def __str__(self):
        return f"Velocity(velocity={self.velocity})"
