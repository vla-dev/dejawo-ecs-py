from abc import ABC

_component_id_counter = 0


def _generate_component_id():
    global _component_id_counter
    _component_id_counter += 1
    return _component_id_counter


class Component(ABC):
    def __init__(self):
        self.id = _generate_component_id()
        self.entity = None

    @property
    def name(self):
        return self.__class__.__name__