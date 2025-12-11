from typing import TYPE_CHECKING
from dejawo_engine.utils import Vec3

if TYPE_CHECKING:
    from .entity import Entity


class Collision:
    def __init__(self, entity: 'Entity', magnitude: float, normal: Vec3 = None):
        self.entity = entity
        self.magnitude = magnitude
        self.normal = normal if normal is not None else Vec3(0, 0, 0)
