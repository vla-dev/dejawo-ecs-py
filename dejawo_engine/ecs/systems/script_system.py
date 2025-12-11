from ..system import System
from ..components import ScriptComponent
from dejawo_engine.time import Time


class ScriptSystem(System):
    def __init__(self):
        super().__init__()
        self.set_required_components(ScriptComponent)
        self._initialized_scripts = set()

    def update(self, dt: float):
        entities_with_scripts = []
        if self.world:
            for entity in self.world.entities:
                if entity.enabled and entity.has_component(ScriptComponent):
                    entities_with_scripts.append(entity)

        for entity in entities_with_scripts:
            scripts = entity.get_components(ScriptComponent)
        
            for script in scripts:
                if script.id not in self._initialized_scripts:
                    if script.on_start:
                        script.on_start()
                    self._initialized_scripts.add(script.id)

                if script.on_update:
                    script.on_update(dt * Time.time_scale)

    def on_entity_removed(self, entity):
        if entity.has_component(ScriptComponent):
            script = entity.get_component(ScriptComponent)
            if script.on_destroy:
                script.on_destroy()

            if script.id in self._initialized_scripts:
                self._initialized_scripts.remove(script.id)
