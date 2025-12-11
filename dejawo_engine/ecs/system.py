from typing import Type, Tuple
from abc import ABC, abstractmethod


class System(ABC):
    def __init__(self, world=None):
        self.world = world
        self.enabled = True
        self._required_components: Tuple[Type, ...] = ()

    def set_world(self, world):
        self.world = world

    def set_required_components(self, *component_types):
        self._required_components = component_types

    def get_entities(self):
        if not self.world:
            return []

        if not self._required_components:
            return self.world.entities

        return self.world.query_entities(*self._required_components)

    @abstractmethod
    def update(self, dt: float):
        pass

    def on_entity_added(self, entity):
        pass

    def on_entity_removed(self, entity):
        pass
