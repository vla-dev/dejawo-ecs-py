from ..system import System
from ..components.text import Text
from ..components.transform import Transform


class TextRenderSystem(System):
    def __init__(self, renderer):
        super().__init__()
        self.renderer = renderer
        self.set_required_components(Text, Transform)

    def update(self, dt):
        if not self.renderer or not hasattr(self.renderer, 'pipeline'):
            return

        pipeline = self.renderer.pipeline

        for entity in self.get_entities():
            text = entity.get_component(Text)
            transform = entity.get_component(Transform)

            if not text or not text.visible or not text.content:
                continue

            if not transform:
                continue

            pipeline.draw_text(
                text.content,
                int(transform.position.x),
                int(transform.position.y),
                text.font_path,
                text.font_size,
                text.color
            )
