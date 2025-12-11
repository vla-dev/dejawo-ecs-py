from typing import Optional
from ..component import Component


class DebugGizmo(Component):
    def __init__(self, enabled: bool = True, color: Optional[tuple] = None):
        super().__init__()
        self.enabled = enabled
        self.color = color if color is not None else (0, 255, 0, 255)

    def __str__(self):
        return f"DebugGizmo(enabled={self.enabled}, color={self.color})"
