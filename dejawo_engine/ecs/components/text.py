from ..component import Component


class Text(Component):
    def __init__(
        self,
        content: str = "",
        font_path: str = "",
        font_size: int = 24,
        color: tuple = (255, 255, 255),
        visible: bool = True
    ):
        super().__init__()
        self.content = content
        self.font_path = font_path
        self.font_size = font_size
        self.color = color
        self.visible = visible
