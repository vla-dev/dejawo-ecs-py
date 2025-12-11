from typing import List, Type, Set, Optional, Any


_entity_id_counter = 0


def _generate_entity_id():
    global _entity_id_counter
    _entity_id_counter += 1
    return _entity_id_counter


class Entity:
    def __init__(self, name: str = None):
        self.id = _generate_entity_id()
        self.name = name or f"Entity_{self.id}"
        self.components: List[Any] = []
        self.tags: Set[str] = set()
        self.enabled = True
        self.world = None
        self._marked_for_destruction = False

        self.parent: Optional['Entity'] = None
        self.children: List['Entity'] = []

    def add_component(self, component_cls, *args, **kwargs):
        if self.get_component(component_cls):
            raise Exception(f"Duplicated component: {component_cls.__name__}")

        component = component_cls(*args, **kwargs)
        component.entity = self

        self.components.append(component)
        return component

    def get_component(self, component_cls: Type) -> Optional[Any]:
        for c in self.components:
            if isinstance(c, component_cls):
                return c
        return None
    
    def get_components(self, *component_cls: Type) -> Optional[Any]:
        return [c for c in self.components if isinstance(c, component_cls)]

    def has_component(self, component_cls: Type) -> bool:
        return self.get_component(component_cls) is not None

    def has_components(self, *component_classes: Type) -> bool:
        return all(self.has_component(cls) for cls in component_classes)

    def remove_component(self, component_cls: Type) -> Optional[Any]:
        for c in self.components:
            if isinstance(c, component_cls):
                self.components.remove(c)
                c.entity = None
                return c
        return None

    def add_tag(self, tag: str):
        self.tags.add(tag)

    def remove_tag(self, tag: str):
        self.tags.discard(tag)

    def has_tag(self, tag: str) -> bool:
        return tag in self.tags

    def enable(self):
        self.enabled = True

    def disable(self):
        self.enabled = False

    def destroy(self):
        self._marked_for_destruction = True
        if self.world:
            self.world.mark_entity_for_destruction(self)

    def is_destroyed(self) -> bool:
        return self._marked_for_destruction

    def add_child(self, child: 'Entity'):
        if child.parent is not None:
            child.parent.remove_child(child)

        child.parent = self
        self.children.append(child)

        if self.world and child.world != self.world:
            self.world.add_entity(child)

    def remove_child(self, child: 'Entity'):
        if child in self.children:
            self.children.remove(child)
            child.parent = None

    def set_parent(self, parent: Optional['Entity']):
        if parent is not None:
            parent.add_child(self)
        elif self.parent is not None:
            self.parent.remove_child(self)

    def get_children(self) -> List['Entity']:
        return self.children.copy()

    def get_parent(self) -> Optional['Entity']:
        return self.parent

    def __str__(self):
        return f"Entity(id={self.id}, name={self.name}, components={len(self.components)}, tags={self.tags})"

    def __repr__(self):
        return self.__str__()