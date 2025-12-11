from ..system import System
from ..components import Animation, SpriteAtlas
from dejawo_engine.time import Time


class AnimationSystem(System):
    def __init__(self):
        super().__init__()
        self.set_required_components(Animation, SpriteAtlas)

    def update(self, dt: float):
        entities_to_animate = []
        if self.world:
            for entity in self.world.entities:
                if entity.enabled and entity.has_components(Animation, SpriteAtlas):
                    entities_to_animate.append(entity)

        for entity in entities_to_animate:
            animation = entity.get_component(Animation)
            sprite_atlas = entity.get_component(SpriteAtlas)

            if not animation.playing or animation.finished:
                continue

            if not animation.frame_sequence:
                continue

            animation.time_accumulator += dt * Time.time_scale

            if animation.time_accumulator >= animation.frame_duration:
                animation.time_accumulator -= animation.frame_duration
                animation.current_sequence_index += 1

                if animation.current_sequence_index >= len(animation.frame_sequence):
                    if animation.loop:
                        animation.current_sequence_index = 0
                    else:
                        animation.current_sequence_index = len(animation.frame_sequence) - 1
                        animation.finished = True
                        animation.playing = False

                frame_index = animation.get_current_frame_index()
                sprite_atlas.set_frame(frame_index)
