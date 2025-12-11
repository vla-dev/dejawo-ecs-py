from ..component import Component


class SpriteFrame:
    def __init__(self, x: int, y: int, width: int, height: int):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def __str__(self):
        return f"SpriteFrame(x={self.x}, y={self.y}, w={self.width}, h={self.height})"


class SpriteAtlas(Component):
    def __init__(self, texture_path: str, frames: list[SpriteFrame] = None):
        super().__init__()
        self.texture_path = texture_path
        self.frames = frames if frames is not None else []
        self.current_frame = 0

    def add_frame(self, x: int, y: int, width: int, height: int):
        self.frames.append(SpriteFrame(x, y, width, height))

    def get_current_frame(self) -> SpriteFrame:
        if not self.frames:
            return None
        return self.frames[self.current_frame]

    def get_frame(self, index: int) -> SpriteFrame:
        if 0 <= index < len(self.frames):
            return self.frames[index]
        return None

    def set_frame(self, index: int):
        if 0 <= index < len(self.frames):
            self.current_frame = index

    def __str__(self):
        return f"SpriteAtlas(texture={self.texture_path}, frames={len(self.frames)}, current={self.current_frame})"
