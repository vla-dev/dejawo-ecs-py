from typing import List, Type, Set, Optional
from .entity import Entity
from .system import System


class World:
    def __init__(self):
        self.entities: List[Entity] = []
        self.systems: List[System] = []
        self._entities_to_destroy: Set[Entity] = set()
        self._entities_by_id = {}
        self._entities_by_tag = {}

    def create_entity(self, name: str = None) -> Entity:
        entity = Entity(name)
        self.add_entity(entity)
        return entity

    def add_entity(self, entity: Entity):
        if entity not in self.entities:
            entity.world = self
            self.entities.append(entity)
            self._entities_by_id[entity.id] = entity

            for tag in entity.tags:
                if tag not in self._entities_by_tag:
                    self._entities_by_tag[tag] = []
                self._entities_by_tag[tag].append(entity)

            for system in self.systems:
                system.on_entity_added(entity)

            for child in entity.get_children():
                self.add_entity(child)

    def remove_entity(self, entity: Entity):
        if entity in self.entities:
            for child in entity.get_children():
                self.remove_entity(child)

            self.entities.remove(entity)
            del self._entities_by_id[entity.id]

            for tag in entity.tags:
                if tag in self._entities_by_tag:
                    self._entities_by_tag[tag].remove(entity)

            for system in self.systems:
                system.on_entity_removed(entity)

            entity.world = None

    def mark_entity_for_destruction(self, entity: Entity):
        self._entities_to_destroy.add(entity)

    def destroy_marked_entities(self):
        for entity in self._entities_to_destroy:
            self.remove_entity(entity)
        self._entities_to_destroy.clear()

    def get_entity_by_id(self, entity_id: int) -> Optional[Entity]:
        return self._entities_by_id.get(entity_id)

    def get_entities_by_tag(self, tag: str) -> List[Entity]:
        return self._entities_by_tag.get(tag, [])

    def query_entities(self, *component_types: Type) -> List[Entity]:
        result = []
        for entity in self.entities:
            if entity.enabled and entity.has_components(*component_types):
                result.append(entity)
        return result

    def add_system(self, system: System):
        system.set_world(self)
        self.systems.append(system)

    def initialize(self):
        for system in self.systems:
            if hasattr(system, 'initialize') and callable(getattr(system, 'initialize')):
                system.initialize()

    def remove_system(self, system: System):
        if system in self.systems:
            self.systems.remove(system)
            system.set_world(None)

    def get_system(self, system_type: Type) -> Optional[System]:
        for system in self.systems:
            if isinstance(system, system_type):
                return system
        return None

    def update(self, dt: float = 0.0):
        for system in self.systems:
            if system.enabled:
                system.update(dt)

        self.destroy_marked_entities()

    def clear(self):
        self.entities.clear()
        self.systems.clear()
        self._entities_to_destroy.clear()
        self._entities_by_id.clear()
        self._entities_by_tag.clear()

    def __str__(self):
        return f"World(entities={len(self.entities)}, systems={len(self.systems)})"

    def __repr__(self):
        return self.__str__()