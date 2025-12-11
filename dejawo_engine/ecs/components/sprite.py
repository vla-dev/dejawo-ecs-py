from ..component import Component
from enum import Enum


class SpriteRenderMode(Enum):
    FILLED_RECT = "filled_rect"
    OUTLINED_RECT = "outlined_rect"
    CIRCLE = "circle"
    FILLED_CIRCLE = "filled_circle"


class Sprite(Component):
    def __init__(
        self,
        texture_path: str = None,
        width: int = 32,
        height: int = 32,
        color: tuple = None,
        render_mode: SpriteRenderMode = SpriteRenderMode.FILLED_RECT,
        flip_x: bool = False,
        flip_y: bool = False,
        z_order: int = 0
    ):
        super().__init__()
        self.texture_path = texture_path
        self.width = width
        self.height = height
        self.color = color or (255, 255, 255, 255) 
        self.visible = True
        self.render_mode = render_mode
        self.flip_x = flip_x 
        self.flip_y = flip_y 
        self.z_order = z_order 

    def __str__(self):
        return f"Sprite(texture={self.texture_path}, size=({self.width}, {self.height}), mode={self.render_mode.value})"
